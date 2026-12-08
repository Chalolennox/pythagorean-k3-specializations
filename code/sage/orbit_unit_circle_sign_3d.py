#!/usr/bin/env python3
"""3D picture of the orbit of S = P + T on the unit circle, with the root number as height.

Curve C: y^2 = x^3 - 2x^2 + 2x, P = (1,1), T = (0,0), S = P + T = (2,-2).  Point m (m = 1..N) is
    t_m = 1 - x(mS),   (A_m, B_m) = ((1 - t^2)/(1 + t^2), 2t/(1 + t^2))   on the unit circle,
and the third coordinate is the global root number W(E_{t_m}) = +-1 of E_t : y^2 = x^3 + 4A x - 8B,
from the closed formula of the paper (section 4, code/root_number_formula.py):
    W = -w2 * w3 * (2/c) * (-1)^omega(R_F) * (ab / R_F)         (R_F = product of the primes >= 5 dividing F_s(u,v)).
Since mS = mP + mT, odd m is the translated branch t(mP + T) and even m the branch t(mP).
Problem H of the repository asks for W = +1 for infinitely many members.

Only an exact factorisation of F_s(u,v) can give W.  Factorisations are read from data/factorizations.json
(only the part prime to 6 is stored; it is checked against F_s(u,v) before use).  For a member that is
not completely factored there (here m = 10: 113 digits, partial) W is UNKNOWN: it is drawn grey at height 0,
never guessed.  With --factor-missing and Sage available, the missing factorisations are attempted with Sage's factor().

Usage
   sage -python code/sage/orbit_unit_circle_sign_3d.py [N] [--factor-missing] [--check] [--out PREFIX]
   (inside a Sage session: load("code/sage/orbit_unit_circle_sign_3d.py"); or plain python3 with matplotlib: same command)
   N defaults to 12.  --check: exact computation, self-test against the independent Magma values, no plot.
Output: table on stdout; PREFIX.html (Sage, interactive three.js) or PREFIX.png (matplotlib fallback).  Needs only the standard library for --check."""
import sys, os, json, math
from fractions import Fraction as Fr
from math import gcd

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))

# ---------------- exact orbit on C ----------------
A2, A4 = -2, 2
def add(P, Q):
    if P is None: return Q
    if Q is None: return P
    (x1, y1), (x2, y2) = P, Q
    if x1 == x2 and y1 == -y2: return None
    lam = (3*x1*x1 + 2*A2*x1 + A4)/(2*y1) if P == Q else (y2 - y1)/(x2 - x1)
    x3 = lam*lam - A2 - x1 - x2
    return (x3, lam*(x1 - x3) - y1)
P0, T0 = (Fr(1), Fr(1)), (Fr(0), Fr(0))
S0 = add(P0, T0)
assert S0 == (2, -2)

def orbit(N):
    """list of (m, branch, n, t) with t = 1 - x(mS); branch 'nP' (m even) or 'nP+T' (m odd); checked against nP, nP+T directly."""
    out, Q, R = [], None, None
    for m in range(1, N + 1):
        Q = add(Q, S0); R = add(R, P0)            # R = mP
        t = 1 - Q[0]
        direct = R if m % 2 == 0 else add(R, T0)   # mS = mP + mT
        assert direct == Q
        out.append((m, 'nP' if m % 2 == 0 else 'nP+T', m, t))
    return out

# ---------------- root number (closed formula of the paper, section 4) ----------------
S2 = {(0, 1), (1, 0), (4, 9), (8, 1), (9, 4), (12, 9), (15, 0), (15, 8)}
def jacobi(a, n):
    assert n > 0 and n % 2 == 1
    a %= n; r = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5): r = -r
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3: r = -r
        a %= n
    return r if n == 1 else 0

_CACHE = None
def cache():
    global _CACHE
    if _CACHE is None:
        _CACHE = {}
        p = os.path.join(ROOT, 'data', 'factorizations.json')
        if os.path.exists(p):
            for e in json.load(open(p))['entries']:
                if e['status'] == 'complete': _CACHE[(e['orbit'], e['n'])] = (int(e['N']), [int(q) for q in e['primes']])
    return _CACHE

def strip6(x):
    x = abs(x)
    while x % 2 == 0: x //= 2
    while x % 3 == 0: x //= 3
    return x

def primes_ge5(Fs, branch, n, use_sage=False):
    """distinct primes >= 5 dividing Fs, or None if the factorisation is not available."""
    N = strip6(Fs)
    c = cache().get((branch, n))
    if c is not None:
        assert c[0] == N, 'cached N does not match F_s(u,v) for %s n=%d' % (branch, n)
        m = N
        for q in c[1]:
            while m % q == 0: m //= q
        assert m == 1, 'cached primes do not exhaust N'
        return sorted(q for q in c[1] if q >= 5)
    if N == 1: return []
    if use_sage:
        from sage.all import factor
        return sorted(int(q) for q, e in factor(N) if q >= 5)
    return None

def W_of(t, branch, n, use_sage=False):
    u, v = t.numerator, t.denominator
    if v < 0: u, v = -u, -v
    d = gcd(gcd(v*v - u*u, 2*u*v), v*v + u*u)
    a, b, c = (v*v - u*u)//d, (2*u*v)//d, (v*v + u*u)//d
    Fs = u**6 - 30*u**4*v**2 - 24*u**2*v**4 - v**6
    assert 4*a**3 + 27*b*b*c == -4*Fs//d**3 and (4*Fs) % d**3 == 0
    ps = primes_ge5(Fs, branch, n, use_sage)
    A9, B9 = (a*pow(c, -1, 9)) % 9, (b*pow(c, -1, 9)) % 9
    A16, B16 = (a*pow(c, -1, 16)) % 16, (b*pow(c, -1, 16)) % 16
    w3 = -1 if (A9, B9) == (3, 8) else 1
    w2 = -1 if (A16, B16) in S2 else 1
    if ps is None: return None, dict(u=u, v=v, Fs=Fs, w2=w2, w3=w3)
    R = 1
    for q in ps: R *= q
    J = jacobi((a*b) % R, R) if R > 1 else 1
    return -w2*w3*jacobi(2, c)*(-1)**len(ps)*J, dict(u=u, v=v, Fs=Fs, w2=w2, w3=w3, omega=len(ps), J=J)

def selftest():
    """the independent Magma V2.30-1 values quoted in code/root_number_formula.py (t_n = t(nP), t'_n = t(nP+T), n = 1..6)"""
    tn = [Fr(0), Fr(3, 4), Fr(-40, 9), Fr(-561, 400), Fr(34440, 34969), Fr(-2047837, 2965284)]; Wn = [1, -1, -1, -1, -1, 1]
    tp = [Fr(-1), Fr(-7), Fr(31, 49), Fr(161, 961), Fr(-69409, 529), Fr(-917447, 5013121)]; Wp = [-1, 1, -1, -1, -1, -1]
    bad = 0
    for n, (t, w) in enumerate(zip(tn, Wn), 1):
        g = W_of(t, 'nP', n)[0]; bad += (g != w)
    for n, (t, w) in enumerate(zip(tp, Wp), 1):
        g = W_of(t, 'nP+T', n)[0]; bad += (g != w)
    return bad

def data(N, use_sage=False):
    rows = []
    for m, br, n, t in orbit(N):
        A = (1 - t*t)/(1 + t*t); B = 2*t/(1 + t*t)
        assert A*A + B*B == 1
        w, info = W_of(t, br, n, use_sage)
        rows.append(dict(m=m, branch=br, t=t, A=A, B=B, W=w, info=info))
    return rows

# ---------------- plotting ----------------
def plot_sage(rows, prefix):
    from sage.all import point3d, line3d, text3d, parametric_plot3d, cos, sin, pi
    G = None
    def acc(g):
        nonlocal G
        G = g if G is None else G + g
    for z, col in ((1, (0.1, 0.5, 0.1)), (-1, (0.7, 0.1, 0.1)), (0, (0.6, 0.6, 0.6))):
        acc(parametric_plot3d((lambda s, z=z: (cos(s), sin(s), z)), (0, 2*pi), color=col, thickness=1 if z else 1, plot_points=120))
    pts = [(float(r['A']), float(r['B']), 0.0 if r['W'] is None else float(r['W'])) for r in rows]
    acc(line3d(pts, color=(0.25, 0.25, 0.25), thickness=1))
    for r, p in zip(rows, pts):
        col = (0.5, 0.5, 0.5) if r['W'] is None else ((0.1, 0.5, 0.1) if r['W'] > 0 else (0.7, 0.1, 0.1))
        acc(point3d([p], size=14, color=col))
        acc(line3d([(p[0], p[1], 0.0), p], color=(0.8, 0.8, 0.8), thickness=1))
        acc(text3d(str(r['m']), (p[0]*1.08, p[1]*1.08, p[2] + 0.12), color='black', fontsize=10))
    try:
        G.save(prefix + '.html'); print('wrote', prefix + '.html')
    except Exception as e:
        print('html export failed:', e)
    try:
        G.show(frame=False, viewer='threejs')
    except Exception as e:
        try: G.show(frame=False)
        except Exception as e2: print('show failed:', e2)

def plot_mpl(rows, prefix):
    import matplotlib; matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    fig = plt.figure(figsize=(8, 8)); ax = fig.add_subplot(111, projection='3d')
    th = [i*math.pi/180 for i in range(361)]
    for z, c in ((1, 'g'), (-1, 'r'), (0, '0.7')):
        ax.plot([math.cos(x) for x in th], [math.sin(x) for x in th], [z]*361, color=c, lw=0.8)
    xs = [float(r['A']) for r in rows]; ys = [float(r['B']) for r in rows]; zs = [0.0 if r['W'] is None else float(r['W']) for r in rows]
    ax.plot(xs, ys, zs, color='0.3', lw=0.8)
    for r, x, y, z in zip(rows, xs, ys, zs):
        c = '0.5' if r['W'] is None else ('g' if r['W'] > 0 else 'r')
        ax.plot([x, x], [y, y], [0, z], color='0.8', lw=0.8)
        ax.scatter([x], [y], [z], color=c, s=40, marker='o' if r['W'] is not None else 'x')
        ax.text(x*1.08, y*1.08, z + 0.1, str(r['m']))
    ax.set_xlabel('A'); ax.set_ylabel('B'); ax.set_zlabel('W(E_t)'); ax.set_zticks([-1, 0, 1])
    ax.set_title('orbit of S = P + T on the unit circle; height = root number (grey x: unknown)')
    fig.savefig(prefix + '.png', dpi=160); print('wrote', prefix + '.png')

def main(argv):
    N = 12; prefix = 'orbit_unit_circle_sign_3d'; check = '--check' in argv; usage = '--factor-missing' in argv
    args = [a for a in argv[1:] if not a.startswith('--')]
    if '--out' in argv: prefix = argv[argv.index('--out') + 1]; args = [a for a in args if a != prefix]
    if args: N = int(args[0])
    bad = selftest(); print('self-test against independent Magma values (n = 1..6, both branches): %s' % ('PASS' if bad == 0 else '%d MISMATCHES' % bad))
    if bad: return 1
    rows = data(N, usage)
    print(' m  branch   t = u/v (digits)    (A,B) on the circle                     W      omega  JacobiR')
    for r in rows:
        i = r['info']
        print('%2d  %-5s  %-22s (%+.5f, %+.5f)   %s  %s  %s' % (r['m'], r['branch'], ('%d/%d' % (i['u'], i['v'])) if len('%d/%d' % (i['u'], i['v'])) < 22 else '<%d+%d digits>' % (len(str(abs(i['u']))), len(str(i['v']))),
              float(r['A']), float(r['B']), {1: '+1', -1: '-1', None: '? '}[r['W']], i.get('omega', '?'), i.get('J', '?')))
    print('known signs: %d of %d;  W = +1 at m = %s' % (sum(r['W'] is not None for r in rows), len(rows), [r['m'] for r in rows if r['W'] == 1]))
    if check: return 0
    try:
        import sage.all
        plot_sage(rows, prefix)
    except ImportError:
        plot_mpl(rows, prefix)
    return 0

if __name__ == '__main__':
    sys.exit(main(sys.argv))
