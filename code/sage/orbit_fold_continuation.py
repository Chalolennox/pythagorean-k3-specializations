#!/usr/bin/env python3
"""How does the fold continue?  Positions only (no signs).  The orbit point mS of y^2 = x^3 - 2x^2 + 2x sits at elliptic angle theta_m = m*alpha mod 1 (alpha = 0.2043201265) and, through
t = 1 - x(mS), at the unit-circle angle phi_m = 2 arctan(t_m) (A = cos phi, B = sin phi); phi is taken UNWRAPPED in (-pi, pi/2] (the arc t in (-inf, 1]).  Folded angle f = min(theta, 1-theta) in [0, 1/2]; f -> phi is monotone on the arc t in (-inf, 1], i.e. phi in (-pi, pi/2]
(x = infinity <-> f = 0 <-> (A,B) = (-1,0);  x = 0, the 2-torsion point T, <-> f = 1/2 <-> (A,B) = (0,1)).
Closed form: with du = dx/sqrt(f(x)), d phi = -2 dx/(x^2 - 2x + 2), the fold map has df/d phi = sqrt((x^2 - 2x + 2)/x)/(2 omega), so the orbit (equidistributed in theta since alpha is irrational)
has asymptotic density on the unit circle, in phi,   rho(phi) = (1/omega) sqrt((x^2 - 2x + 2)/x),  x = 1 - tan(phi/2),
which blows up like (distance)^(-1/2) at BOTH ends of the arc (both are branch points of x: u -> -u).  Checks: exact orbit (Fractions) m <= 40 against the angle formula; histogram of m <= 200000 against rho.
Usage: python3 orbit_fold_continuation.py [--out PREFIX]   (numpy/scipy/matplotlib)"""
import sys, os, math
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import orbit_elliptic_angle_3d as E
import orbit_unit_circle_sign_3d as O
omega, alpha = E.omega, E.alpha
# grid inverse: f(x) = tail(x)/omega, x from 1e-9 .. 1e9
gx = np.logspace(-9, 9, 6000); gf = np.array([E.tail(x)/omega for x in gx]); order = np.argsort(gf); GF, GX = gf[order], np.log(gx[order])
def phi_of_f(f):
    x = np.exp(np.interp(f, GF, GX)); t = 1 - x; return 2*np.arctan(t), x   # unwrapped: phi in (-pi, pi/2]
def phi_of_m(m):
    th = (m*alpha) % 1.0; f = np.minimum(th, 1 - th); return phi_of_f(f)[0]
def rho(phi):
    t = np.tan(phi/2); x = 1 - t; return np.sqrt((x*x - 2*x + 2)/x)/omega
def main(argv):
    pre = argv[argv.index('--out') + 1] if '--out' in argv else 'orbit_fold_continuation'
    # exact check m <= 40: (a) grid-interpolated angle (used for the big histogram) agrees to the interpolation error, (b) after two Newton steps on tail(x)/omega = f it agrees to ~1e-9
    Q = None; w1 = w2 = 0.0
    for m in range(1, 41):
        Q = O.add(Q, O.S0); t = float(1 - Q[0]); ex = math.atan2(2*t/(1 + t*t), (1 - t*t)/(1 + t*t)) % (2*math.pi)
        th = (m*alpha) % 1.0; fm = min(th, 1 - th); x = float(phi_of_f(np.array([fm]))[1][0]); d1 = abs(((ex - 2*math.atan(1 - x) % (2*math.pi) + math.pi) % (2*math.pi)) - math.pi)
        for _ in range(3): x -= (E.tail(x)/omega - fm)/(-1/(omega*math.sqrt(E.f(x))))
        d2 = abs(((ex - 2*math.atan(1 - x) % (2*math.pi) + math.pi) % (2*math.pi)) - math.pi); w1 = max(w1, d1); w2 = max(w2, d2)
    print('exact orbit m<=40 vs angle formula: interpolated max |dphi| = %.1e rad, Newton-refined max |dphi| = %.1e rad' % (w1, w2)); assert w2 < 1e-8 and w1 < 1e-4
    fs = np.linspace(0, 0.5, 200001)[1:-1]; phis, xs = phi_of_f(fs)
    jac = np.abs(np.gradient(phis, fs)); print('check: rho(phi)*|dphi/df| = 2 on the f-grid (max deviation %.1e); hence integral of rho dphi over the arc = 1' % np.max(np.abs(rho(phis)*jac - 2)[50:-50]))
    # records of closeness to the two ends
    N = 200000; ms = np.arange(1, N + 1); th = (ms*alpha) % 1.0; f = np.minimum(th, 1 - th)
    recO = []; best = 1.0
    for m, v in zip(ms, f):
        if v < best: best = v; recO.append((int(m), v))
    recT = []; best = 1.0
    for m, v in zip(ms, 0.5 - f):
        if v < best: best = v; recT.append((int(m), v))
    print('closest returns to O (x -> infinity, point (-1,0)): m, folded angle f, unit-circle distance to (-1,0) ~ f^2 scale')
    for m, v in recO[:14]: print('   m=%-6d f=%.3e' % (m, v))
    print('closest returns to T (x -> 0, point (0,1)): m, 1/2 - f')
    for m, v in recT[:14]: print('   m=%-6d 1/2-f=%.3e' % (m, v))
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    fig, ax = plt.subplots(1, 3, figsize=(17, 5))
    mm = np.arange(1, 401); pm = phi_of_m(mm)/(2*np.pi)
    ax[0].scatter(pm, mm, s=7, c=(mm % 2), cmap='coolwarm'); ax[0].set_yscale('log'); ax[0].set_xlabel('unit-circle angle of mS (turns, unwrapped): -1/2 = (-1,0) [x=inf]  ...  0 = (1,0)  ...  1/4 = (0,1) [T]'); ax[0].set_ylabel('m')
    ax[0].axvline(.25, color='0.7'); ax[0].axvline(-.5, color='0.7'); ax[0].set_title('orbit positions m = 1..400 (blue: nP+T branch, odd m; red: nP, even m)', fontsize=9); ax[0].set_xlim(-0.53, 0.28)
    allphi = phi_of_m(ms)  # in [pi/2, 2pi)
    ax[1].hist(allphi/(2*np.pi), bins=150, density=True, color='0.75'); px = np.linspace(-math.pi + 0.002, math.pi/2 - 0.002, 4000)
    ax[1].plot(px/(2*np.pi), rho(px)*2*np.pi, 'r', lw=1.2, label='rho(phi) = (1/omega) sqrt((x^2-2x+2)/x), x = 1 - tan(phi/2)'); ax[1].set_ylim(0, 6); ax[1].legend(fontsize=7)
    ax[1].set_xlabel('unit-circle angle (turns)'); ax[1].set_title('density of the orbit on the arc, m <= %d' % N, fontsize=9)
    ax[2].loglog([m for m, v in recO], [v for m, v in recO], 'o-', label='O: f = ||m alpha||'); ax[2].loglog([m for m, v in recT], [v for m, v in recT], 's-', label='T: 1/2 - f')
    mm2 = np.logspace(0, 5.3, 50); ax[2].loglog(mm2, 1/mm2, 'k:', label='1/m'); ax[2].legend(fontsize=8); ax[2].set_xlabel('m (record returns)'); ax[2].set_ylabel('elliptic-angle distance'); ax[2].set_title('closest approaches to the two branch points', fontsize=9)
    fig.suptitle('How the fold continues: positions only (no signs).  Both ends of the arc are branch points of x; the orbit piles up there like (distance)^(-1/2).', fontsize=9)
    fig.tight_layout(); fig.savefig(pre + '.png', dpi=140); print('wrote', pre + '.png')
if __name__ == '__main__': main(sys.argv)
