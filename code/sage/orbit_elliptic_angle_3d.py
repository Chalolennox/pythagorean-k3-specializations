#!/usr/bin/env python3
"""Elliptic-angle version of the 3D picture (companion of orbit_unit_circle_sign_3d.py).
Curve C: y^2 = f(x) = x^3 - 2x^2 + 2x (one real component: f > 0 iff x > 0), P = (1,1), T = (0,0), S = P + T.  E(R) is a circle R/omega Z; the elliptic logarithm
    u(Q) = -int_{x(Q)}^infty dx/sqrt(f)  (y > 0),  +int_{x(Q)}^infty dx/sqrt(f)  (y < 0),   u(T) = omega/2,  u(S) = 1.6494607113,  omega = 8.0729233078
is additive, so the orbit point mS has angle theta_m = m*alpha mod 1, alpha = u(S)/omega = 0.2043201265 -- a rigid rotation.  The member E_{t_m}, t_m = 1 - x(mS),
depends only on x(mS), hence only on the folded angle |theta_m| = min(theta_m, 1 - theta_m) in [0, 1/2]; the unit-circle point (A,B) = ((1-t^2)/(1+t^2), 2t/(1+t^2))
is a 1-to-1 function of the folded angle (it runs once along the arc t in (-inf, 1], three quarters of the circle).
Third coordinate: root number W(E_{t_m}) from orbit_unit_circle_sign_3d.py (closed formula + stored factorisations; unknown = grey, never guessed).
The script checks numerically (scipy.integrate.quad, double precision) that u(mS) = m u(S) mod omega for all plotted m.  Only 11 of the first 12 signs are known (m = 10 is not factored);
nothing here is a statement about W for larger m.  Usage: python3 orbit_elliptic_angle_3d.py [N] [--out PREFIX]   (N <= 12 shows only known/unknown signs, default 12; larger N draws the rotation with unknown signs in grey)"""
import sys, os, math
import numpy as np
from scipy.integrate import quad
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import orbit_unit_circle_sign_3d as O
f = lambda x: x**3 - 2*x*x + 2*x
def tail(x0):
    # int_{x0}^inf dx/sqrt(f), substitution x = x0 + w^2 (removes the endpoint singularity at x0 = 0), then w = tan(phi)
    g = lambda ph: (lambda w: 2*w/math.sqrt(f(x0 + w*w))*(1 + math.tan(ph)**2))(math.tan(ph)) if ph > 0 else (math.sqrt(2.0) if x0 == 0 else 0.0)
    return quad(g, 0, math.pi/2 - 1e-12, epsabs=1e-13, epsrel=1e-13, limit=400)[0]
omega = 2*tail(0.0)
def u_of(x, y):
    t = tail(float(x)); return t if y < 0 else -t
S = O.S0; uS = u_of(S[0], S[1]); alpha = uS/omega
def main(argv):
    N = 12; prefix = 'orbit_elliptic_angle_3d'
    args = [a for a in argv[1:] if not a.startswith('--')]
    if '--out' in argv: prefix = argv[argv.index('--out') + 1]; args = [a for a in args if a != prefix]
    if args: N = int(args[0])
    print('omega = %.10f  u(S) = %.10f  alpha = u(S)/omega = %.10f' % (omega, uS, alpha))
    assert abs(omega - 8.0729233078) < 1e-8 and abs(uS - 1.6494607113) < 1e-8
    uP = u_of(O.P0[0], O.P0[1]); print('u(P) = %.10f ; u(P) + u(T) - u(S) mod omega = %.2e (u(T) = omega/2)' % (uP, ((uP + omega/2 - uS + omega/2) % omega) - omega/2))
    Q = None; rows = []; worst = 0.0
    for m in range(1, N + 1):
        Q = O.add(Q, S)
        th = (m*alpha) % 1.0; tf = min(th, 1 - th)
        um = u_of(Q[0], Q[1]); d = ((um - m*uS + omega/2) % omega) - omega/2; worst = max(worst, abs(d))
        t = 1 - Q[0]; w = None
        if m <= 12:
            w, _ = O.W_of(t, 'nP' if m % 2 == 0 else 'nP+T', m)
        A = float((1 - t*t)/(1 + t*t)); B = float(2*t/(1 + t*t))
        rows.append(dict(m=m, th=th, tf=tf, W=w, A=A, B=B, ang=math.atan2(B, A)/(2*math.pi) % 1.0))
    print('max |u(mS) - m u(S)| mod omega over m <= %d: %.2e' % (N, worst)); assert worst < 1e-6
    print(' m  theta=m*alpha mod 1  folded   unit-circle angle (turns)   W')
    for r in rows: print('%2d  %.6f            %.6f %.6f                    %s' % (r['m'], r['th'], r['tf'], r['ang'], {1: '+1', -1: '-1', None: '?'}[r['W']]))
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    col = lambda w: '0.5' if w is None else ('tab:green' if w > 0 else 'tab:red')
    z = lambda w: 0.0 if w is None else float(w)
    fig = plt.figure(figsize=(16, 5.6))
    ax = fig.add_subplot(131, projection='3d'); ph = np.linspace(0, 2*np.pi, 361)
    for h, c in ((1, 'g'), (-1, 'r'), (0, '0.75')): ax.plot(np.cos(ph), np.sin(ph), h, color=c, lw=0.7)
    xs = [math.cos(2*math.pi*r['th']) for r in rows]; ys = [math.sin(2*math.pi*r['th']) for r in rows]
    for r, x, y in zip(rows, xs, ys):
        ax.plot([x, x], [y, y], [0, z(r['W'])], color='0.8', lw=0.8); ax.scatter([x], [y], [z(r['W'])], color=col(r['W']), s=36, marker='o' if r['W'] is not None else 'x')
        ax.text(x*1.1, y*1.1, z(r['W']) + 0.12, str(r['m']), fontsize=8)
    ax.plot(xs, ys, [z(r['W']) for r in rows], color='0.3', lw=0.6); ax.set_zticks([-1, 0, 1]); ax.set_xlabel('cos 2π θ'); ax.set_ylabel('sin 2π θ'); ax.set_zlabel('W')
    ax.set_title('E(R) = R/ωZ: rotation by α = %.4f, height = W' % alpha, fontsize=9)
    ax2 = fig.add_subplot(132)
    for r in rows:
        ax2.scatter([r['tf']], [z(r['W'])], color=col(r['W']), s=50, marker='o' if r['W'] is not None else 'x'); ax2.annotate(str(r['m']), (r['tf'], z(r['W'])), textcoords='offset points', xytext=(3, 6), fontsize=8)
    ax2.set_yticks([-1, 0, 1]); ax2.set_ylim(-1.5, 1.5); ax2.set_xlim(0, 0.5); ax2.set_xlabel('folded elliptic angle min(θ, 1−θ)  (W depends on x(mS) only)'); ax2.set_ylabel('W (grey: unknown)'); ax2.grid(alpha=.3)
    ax2.set_title('sign vs folded elliptic angle, m = 1..%d' % N, fontsize=9)
    ax3 = fig.add_subplot(133); g = np.linspace(1e-4, 0.5, 600)
    # unit-circle angle as a function of the folded elliptic angle: x = x(u) is the inverse of the elliptic log; get it by sampling x and integrating
    xs_ = np.logspace(-6, 6, 1200); us = np.array([tail(x)/omega for x in xs_]); ang = []
    for x in xs_:
        t = 1 - x; ang.append((math.atan2(2*t/(1 + t*t), (1 - t*t)/(1 + t*t))/(2*math.pi)) % 1.0)
    ax3.plot(us, ang, color='0.2'); 
    for r in rows: ax3.scatter([r['tf']], [r['ang']], color=col(r['W']), s=36)
    ax3.set_xlabel('folded elliptic angle'); ax3.set_ylabel('angle on the unit circle (turns)'); ax3.set_title('fold map: elliptic circle -> arc of the unit circle', fontsize=9); ax3.grid(alpha=.3)
    fig.suptitle('Orbit of S=P+T as a rotation on E(R) (companion of the unit-circle picture).  Signs known only for m ≤ 12, m = 10 unknown.  Illustration, not a result.', fontsize=9)
    fig.tight_layout(); fig.savefig(prefix + '.png', dpi=140); print('wrote', prefix + '.png')
if __name__ == '__main__': main(sys.argv)
