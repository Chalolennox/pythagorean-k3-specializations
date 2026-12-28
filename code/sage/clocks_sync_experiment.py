#!/usr/bin/env python3
"""Primes as metronomes: a Kuramoto-style experiment on the real clock data of the orbit nP on y^2 = x^3 - 2x^2 + 2x.

CLOCKS (real data).  For a prime p > 23 and a root theta of D(t) = t^6 - 30t^4 - 24t^2 - 1 mod p with delta = (1-theta)(1+theta^2) a square,
the target point Q = (1-theta, +-sqrt(delta)) may lie in <P> mod p.  Then p | F_n iff n = +-l (mod r), r = order of P mod p.  So each such
"hit" is a metronome of period r (phase n/r mod 1), ticking when its phase equals +-l/r.  It is ELIGIBLE iff chi_p = (2 theta (1-theta^2)/p) = +1;
the sign of the truncated orbit is W^(B)_n = (-1)^(number of eligible clocks ticking at n)  (primes <= B only: NOT the true root number).
All clocks start in phase at n = 0 (0*P = O mod every p), then dephase because the periods differ: that part is real, uncoupled (K = 0).

EXPERIMENT (what-if, not part of the arithmetic).  Couple the clocks through a common platform (mean field), as in the synchronising-metronome
demonstration:   d theta_j/dn = 2 pi / r_j + K R sin(Psi - theta_j),   R e^{i Psi} = mean_k e^{i theta_k}.
Start from the dephased state at n = N0, switch the coupling on, record the order parameter R and the tick/sign statistics.  The real system has K = 0.

Usage: python3 code/sage/clocks_sync_experiment.py [B=30000] [--out PREFIX]      (numpy + matplotlib; also under `sage -python`)
Writes PREFIX.png, PREFIX_clocks.json (the clock list) and prints a summary."""
import sys, os, math, json
import numpy as np

def primes(n):
    s = bytearray([1])*(n + 1); s[0] = s[1] = 0
    for i in range(2, int(n**.5) + 1):
        if s[i]: s[i*i::i] = bytearray(len(s[i*i::i]))
    return [i for i in range(n + 1) if s[i]]
def sqrt_mod(a, p):
    a %= p
    if a == 0: return 0
    if pow(a, (p - 1)//2, p) != 1: return None
    if p % 4 == 3: return pow(a, (p + 1)//4, p)
    q = p - 1; s = 0
    while q % 2 == 0: q //= 2; s += 1
    z = 2
    while pow(z, (p - 1)//2, p) != p - 1: z += 1
    m = s; c = pow(z, q, p); t = pow(a, q, p); r = pow(a, (q + 1)//2, p)
    while t != 1:
        i = 0; tt = t
        while tt != 1: tt = tt*tt % p; i += 1
        b = pow(c, 1 << (m - i - 1), p); m = i; c = b*b % p; t = t*c % p; r = r*b % p
    return r
def clocks(B):
    rows = []
    for p in primes(B):
        if p <= 23: continue
        roots = [t for t in range(p) if (pow(t, 6, p) - 30*pow(t, 4, p) - 24*t*t - 1) % p == 0]
        want = {}
        for th in roots:
            d = (1 - th)*(1 + th*th) % p
            yy = sqrt_mod(d, p)
            if yy is None or d == 0: continue
            want[((1 - th) % p, yy)] = th; want[((1 - th) % p, (-yy) % p)] = th
        if not want: continue
        def add(A, Bq):
            x1, y1 = A; x2, y2 = Bq
            if x1 == x2:
                if (y1 + y2) % p == 0: return None
                s = (3*x1*x1 - 4*x1 + 2)*pow(2*y1, -1, p) % p
            else: s = (y2 - y1)*pow(x2 - x1, -1, p) % p
            x3 = (s*s + 2 - x1 - x2) % p; return x3, (s*(x1 - x3) - y1) % p
        cur = (1, 1); n = 1; found = {}; nroots = len(set(want.values()))
        while cur is not None:
            if cur in want and want[cur] not in found: found[want[cur]] = n
            cur = add(cur, (1, 1)); n += 1
        r = n          # nP = O first at n = r  (walk stops when cur is None)
        for th, l in found.items():
            gam = 2*th*(1 - th*th) % p
            chi = 0 if gam == 0 else (1 if pow(gam, (p - 1)//2, p) == 1 else -1)
            rows.append((p, r, l, chi))
    return rows

def tick_counts(r, l, chi, T, phase_fn=None):
    pass

def simulate(R_, L_, E_, N0, T, K, seed=0):
    """r,l arrays; start at n = N0 from the free state theta = 2 pi N0/r (cycles: N0/r), couple with strength K for T steps.
    Returns R(t), and the sign series W_t (eligible ticks only, targets +-l/r in cycles)."""
    c = (N0 % R_)/R_.astype(float)                # phase in cycles
    c = (N0/R_.astype(float)) % 1.0
    om = 1.0/R_
    tgt1 = (L_/R_) % 1.0; tgt2 = (-L_/R_) % 1.0
    single = np.isclose(tgt1, tgt2)
    Rs = np.empty(T); Ws = np.empty(T, dtype=int); nt = np.empty(T, dtype=int)
    base = np.zeros(len(R_))
    for t in range(T):
        z = np.exp(2j*np.pi*c).mean(); Rr, Psi = abs(z), np.angle(z)
        cn = c + om + K*Rr*np.sin(Psi - 2*np.pi*c)/(2*np.pi)
        def crossed(tg): return np.floor(cn - tg + 1e-9) > np.floor(c - tg + 1e-9)
        tk = crossed(tgt1) | (crossed(tgt2) & ~single)
        e = int((tk & E_).sum())
        Ws[t] = -1 if e % 2 else 1; nt[t] = int(tk.sum()); Rs[t] = Rr
        c = cn
    return Rs, Ws, nt, c

def main(argv):
    B = 30000; prefix = 'clocks_sync_experiment'
    args = [a for a in argv[1:] if not a.startswith('--')]
    if '--out' in argv: prefix = argv[argv.index('--out') + 1]; args = [a for a in args if a != prefix]
    if args: B = int(args[0])
    rows = clocks(B)
    json.dump(rows, open(prefix + '_clocks.json', 'w'))
    p_ = np.array([x[0] for x in rows]); R_ = np.array([x[1] for x in rows], dtype=np.int64)
    L_ = np.array([x[2] for x in rows], dtype=np.int64); chi = np.array([x[3] for x in rows])
    E_ = chi == 1; M = len(rows)
    print('primes 23 < p <= %d: %d clocks (hits), %d eligible; median period %d, min %d, max %d' % (B, M, E_.sum(), int(np.median(R_)), R_.min(), R_.max()))
    # --- free (real) dynamics: order parameter
    ns = np.unique(np.concatenate([np.arange(0, 60), np.logspace(0, 5, 400).astype(int)]))
    Rfree = np.array([abs(np.exp(2j*np.pi*(n % R_)/R_).mean()) for n in ns])
    print('free order parameter: R(0)=%.3f R(10)=%.3f R(100)=%.3f R(1e4)=%.3f ; 1/sqrt(M)=%.3f' % (Rfree[0], Rfree[np.searchsorted(ns, 10)], Rfree[np.searchsorted(ns, 100)], Rfree[np.searchsorted(ns, 10000)], 1/math.sqrt(M)))
    # --- raster of real ticks (first NR steps)
    NR = 400
    order = np.argsort(R_)
    # --- coupled experiment
    N0 = 5000; T = 4000
    Ks = np.concatenate([[0.0], np.logspace(-3.5, 0.0, 14)])
    Rinf = []; stats = {}
    for K in Ks:
        Rs, Ws, nt, c = simulate(R_, L_, E_, N0, T, K)
        Rinf.append(Rs[T//2:].mean()); stats[K] = (Ws.mean(), nt.mean(), (Ws == 1).mean())
    print('K          R_inf    mean sign  ticks/step   frac(W=+1)')
    for K, ri in zip(Ks, Rinf): print('%-9.4g  %.3f    %+.3f     %.3f        %.3f' % (K, ri, stats[K][0], stats[K][1], stats[K][2]))
    Kmax = float(Ks[np.argmin(abs(Ks - 0.007))]); Rs_hi, Ws_hi, nt_hi, c_hi = simulate(R_, L_, E_, N0, T, Kmax)
    Rs_0, Ws_0, nt_0, c_0 = simulate(R_, L_, E_, N0, T, 0.0)
    import matplotlib; matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    fig = plt.figure(figsize=(16, 9))
    ax = fig.add_subplot(2, 3, 1)
    for k, j in enumerate(order):
        rr, ll = int(R_[j]), int(L_[j])
        hits = [n for n in range(1, NR + 1) if (n - ll) % rr == 0 or (n + ll) % rr == 0]
        ax.plot(hits, [k]*len(hits), '|', color='crimson' if E_[j] else '0.65', ms=2.5, mew=0.6)
    ax.set_xlabel('n'); ax.set_ylabel('clock (sorted by period)'); ax.set_title('raster of the real ticks (red: eligible)')
    ax = fig.add_subplot(2, 3, 2)
    ax.semilogx(np.maximum(ns, 1), Rfree, color='k', lw=1.2, label='real, K = 0 (all in phase at n = 0)')
    ax.plot(np.arange(1, T + 1) + N0, Rs_hi, color='tab:blue', lw=1.0, label='what-if, K = %.2g (from n = %d)' % (Kmax, N0))
    ax.axhline(1/math.sqrt(M), color='0.5', ls=':', label='1/sqrt(M)'); ax.set_xlabel('n'); ax.set_ylabel('order parameter R')
    ax.legend(fontsize=7); ax.set_title('dephasing of aligned metronomes, and re-locking')
    ax = fig.add_subplot(2, 3, 3)
    ax.semilogx(np.maximum(Ks, 1e-4), Rinf, 'o-', color='tab:blue'); ax.set_xlabel('coupling K'); ax.set_ylabel('R after relaxation'); ax.set_title('synchronisation vs coupling (what-if)')
    def polar(ax, cph, title):
        ang = 2*np.pi*cph
        ax.scatter(ang[~E_], np.ones((~E_).sum()), s=5, color='0.6'); ax.scatter(ang[E_], np.ones(E_.sum()), s=7, color='crimson')
        z = np.exp(1j*ang).mean(); ax.plot([0, np.angle(z)], [0, abs(z)], color='k', lw=2); ax.set_ylim(0, 1.05); ax.set_yticks([]); ax.set_title(title, fontsize=9)
    polar(fig.add_subplot(2, 3, 4, projection='polar'), np.zeros(M), 'n = 0: all clocks in phase (real)')
    polar(fig.add_subplot(2, 3, 5, projection='polar'), (N0/R_.astype(float)) % 1.0, 'n = %d: free, dephased (real)' % N0)
    polar(fig.add_subplot(2, 3, 6, projection='polar'), c_hi % 1.0, 'n = %d, K = %.2g (what-if)' % (N0 + T, Kmax))
    fig.suptitle('Primes as metronomes on the orbit nP (clocks from %d hits, p <= %d). Real system: K = 0; coupling is a what-if.' % (M, B))
    fig.tight_layout(); fig.savefig(prefix + '.png', dpi=140); print('wrote', prefix + '.png', prefix + '_clocks.json')
    return 0
if __name__ == '__main__': sys.exit(main(sys.argv))
