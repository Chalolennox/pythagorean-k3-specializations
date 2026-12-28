#!/usr/bin/env python3
"""Toy picture: the orbit of S = P + T as a walk on a cylinder (stdlib + matplotlib; also runs under `sage -python`).

Angle coordinate  = real elliptic angle  phi_n = n*alpha mod 1  (a Kronecker rotation; alpha = u(S)/omega, computed by numerical
                    integration and CHECKED against the exact orbit x(nS), n = 1..12).
Height coordinate = cumulative sum  H_n = W_1 + ... + W_n  of the root numbers W_n = W(E_{t_n}).

REAL data: n = 1..12 from code/sage/orbit_unit_circle_sign_3d.py (paper formula; n = 10 unknown, shown as two branches W_10 = +1 / -1).
TOY model (NOT a theorem, NOT data): W_n = (-1)^{Poisson(mu_n)}, mu_n = (1/2)*omega_n, omega_n = a + b*log n fitted by least squares to the
numbers omega(R_F) of the 11 known members; the 1/2 is the density of eligible (= split) primes.  Then E[W_n] = exp(-2 mu_n) = exp(-omega_n).
The model has independent signs, i.e. it encodes the random-sign heuristic; it does not test it.
Usage: python3 code/sage/walk_on_cylinder_toy.py [N=150] [--out PREFIX]  -> PREFIX.png and a text summary."""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import orbit_unit_circle_sign_3d as O

def integrate(f, a, b, n=20000):               # Simpson
    h = (b - a)/n; s = f(a) + f(b)
    for i in range(1, n): s += (4 if i % 2 else 2)*f(a + i*h)
    return s*h/3
g = lambda th: 1.0/math.sqrt(math.sin(th)**4 - 2*math.sin(th)**2*math.cos(th)**2 + 2*math.cos(th)**4)
OMEGA = 4*integrate(g, 0, math.pi/2)                      # real period of y^2 = x^3 - 2x^2 + 2x  (x = s^2 = tan^2 th)
US = 2*integrate(g, math.atan(math.sqrt(2)), math.pi/2)    # elliptic log of S = (2,-2): from x = 2 to infinity
ALPHA = (US/OMEGA) % 1.0
def x_from_u(u):                                           # x(u) for u in [0, omega): bisection on the half period
    u = u % OMEGA
    if u > OMEGA/2: u = OMEGA - u
    lo, hi = 0.0, math.pi/2                                # theta in (0, pi/2): u(theta) = 2*int_theta^{pi/2} g, decreasing
    f = lambda th: 2*integrate(g, th, math.pi/2, 400) - u
    for _ in range(60):
        mid = (lo + hi)/2
        if f(mid) > 0: lo = mid
        else: hi = mid
    return math.tan((lo + hi)/2)**2

def check():
    err = 0.0
    for m, br, n, t in O.orbit(12):
        x_exact = float(1 - t)
        x_num = x_from_u(m*US)
        err = max(err, abs(x_num - x_exact)/max(1.0, abs(x_exact)))
    return err

def real_data():
    rows = O.data(12)
    return [r['W'] for r in rows], [r['info'].get('omega') for r in rows]

def fit(omegas):
    pts = [(math.log(n), w) for n, w in enumerate(omegas, 1) if w is not None and n >= 2]
    k = len(pts); sx = sum(p[0] for p in pts); sy = sum(p[1] for p in pts)
    sxx = sum(p[0]**2 for p in pts); sxy = sum(p[0]*p[1] for p in pts)
    b = (k*sxy - sx*sy)/(k*sxx - sx*sx); a = (sy - b*sx)/k
    return a, b
def poisson(mu, rnd):
    L = math.exp(-mu); k = 0; p = 1.0
    while True:
        p *= rnd.random()
        if p <= L: return k
        k += 1

def main(argv):
    N = 150; prefix = 'walk_on_cylinder_toy'
    args = [a for a in argv[1:] if not a.startswith('--')]
    if '--out' in argv: prefix = argv[argv.index('--out') + 1]; args = [a for a in args if a != prefix]
    if args: N = int(args[0])
    err = check()
    print('omega = %.10f  u(S) = %.10f  alpha = %.10f   max rel. error of x(nS) from the elliptic angle, n<=12: %.2e' % (OMEGA, US, ALPHA, err))
    assert err < 1e-6, 'rotation number check failed'
    Wr, om = real_data()
    a, b = fit(om)
    print('real signs n=1..12:', ['?' if w is None else '%+d' % w for w in Wr])
    print('omega(R_F) of the known members:', om)
    print('fit omega_n = %.3f + %.3f log n ;  toy bias E[W_n] = exp(-omega_n): n=12: %.4f, n=100: %.5f, n=1000: %.2e' % (a, b, math.exp(-(a + b*math.log(12))), math.exp(-(a + b*math.log(100))), math.exp(-(a + b*math.log(1000)))))
    rnd = random.Random(20261206)
    import matplotlib; matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    fig = plt.figure(figsize=(13, 7))
    ax = fig.add_subplot(121, projection='3d'); ax2 = fig.add_subplot(122)
    def curve(Ws, start=0):
        H = []; s = start
        for w in Ws: s += w; H.append(s)
        return H
    def xyz(H, n0=1):
        return ([math.cos(2*math.pi*((n0 + i)*ALPHA % 1)) for i in range(len(H))], [math.sin(2*math.pi*((n0 + i)*ALPHA % 1)) for i in range(len(H))], H)
    finals = []
    for k in range(6):
        Ws = [(-1)**poisson(0.5*max(0.0, a + b*math.log(n)), rnd) if n >= 2 else -1 for n in range(1, N + 1)]
        H = curve(Ws); finals.append(H[-1])
        x, y, z = xyz(H); ax.plot(x, y, z, lw=0.6, alpha=0.55, color='tab:blue' if k else 'tab:blue')
        ax2.plot(range(1, N + 1), H, lw=0.8, alpha=0.6, color='tab:blue', label='toy runs' if k == 0 else None)
    # real
    for w10, st in ((1, '-'), (-1, ':')):
        Wk = [w10 if w is None else w for w in Wr]; H = curve(Wk); x, y, z = xyz(H)
        ax.plot(x, y, z, lw=2.2, color='crimson', ls=st); ax2.plot(range(1, 13), H, lw=2.2, color='crimson', ls=st, label='real, W_10 = %+d' % w10)
        ax.scatter(x, y, z, color='crimson', s=14)
    ax.set_xlabel('cos(2 pi n alpha)'); ax.set_ylabel('sin(2 pi n alpha)'); ax.set_zlabel('H_n = sum of W_k')
    ax.set_title('walk on the cylinder: angle = n*alpha (rotation), height = cumulative sign')
    ax2.axhline(0, color='0.6', lw=0.6); ax2.set_xlabel('n'); ax2.set_ylabel('H_n'); ax2.legend(loc='upper left', fontsize=8)
    ax2.set_title('same walks unrolled (toy = independent signs, fitted rate)')
    fig.tight_layout(); fig.savefig(prefix + '.png', dpi=150); print('wrote', prefix + '.png')
    print('toy final heights H_%d over 6 runs:' % N, finals, ' (sqrt(N) = %.1f)' % math.sqrt(N))
    return 0
if __name__ == '__main__': sys.exit(main(sys.argv))
