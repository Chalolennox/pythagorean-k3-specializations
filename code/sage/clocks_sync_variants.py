#!/usr/bin/env python3
"""Variants of the metronome what-if (see clocks_sync_experiment.py): does coupling only the eligible clocks, only the inert ones, or a period-dependent
coupling move the statistics of the truncated sign?  Clocks: notes/data/pr92_clock_hits_B30000.json (primes 23 < p <= 30000; 501 hits, (p, r, l, chi)).
The REAL system has K = 0.  Truncated sign W_t = (-1)^(number of eligible clocks ticking at step t) uses only primes <= 30000: it is NOT the root number.

Model: d theta_j/dn = 2 pi / r_j + k_j R_s sin(Psi_s - theta_j) with the mean field R_s e^{i Psi_s} over the SOURCE set s and the coupling strength k_j (0 = free).
The table also gives the parity of a Poisson number of eligible ticks with the observed rate, (1 + exp(-2 lambda))/2, as a null prediction for frac(W=+1).
Variants:  free | all (k = K) | eligible-only (source and targets eligible) | inert-only | fast-strong (k_j = K r_med/r_j, capped at 20K) | slow-strong (k_j = K r_j/r_med).
Start at n = N0 (free dephased state), run T steps; 8 start times N0; mean +- standard error over starts.
Usage: python3 code/sage/clocks_sync_variants.py [--out PREFIX]"""
import sys, os, json, math
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
rows = json.load(open(os.path.join(HERE, '..', '..', 'notes', 'data', 'pr92_clock_hits_B30000.json')))
R_ = np.array([x[1] for x in rows], dtype=np.int64); L_ = np.array([x[2] for x in rows], dtype=np.int64); E_ = np.array([x[3] for x in rows]) == 1
M = len(rows); rmed = float(np.median(R_))

def run(N0, T, kvec, src):
    c = (N0/R_.astype(float)) % 1.0; om = 1.0/R_
    t1 = (L_/R_) % 1.0; t2 = (-L_/R_) % 1.0; single = np.isclose(t1, t2)
    W = np.empty(T, dtype=int); nt = np.empty(T); Rall = np.empty(T)
    for t in range(T):
        zs = np.exp(2j*np.pi*c[src]).mean() if src.any() else 0j
        Rs_, Ps = abs(zs), np.angle(zs)
        cn = c + om + kvec*Rs_*np.sin(Ps - 2*np.pi*c)/(2*np.pi)
        cr = lambda tg: np.floor(cn - tg + 1e-9) > np.floor(c - tg + 1e-9)
        tk = cr(t1) | (cr(t2) & ~single)
        e = int((tk & E_).sum()); W[t] = -1 if e % 2 else 1; nt[t] = e
        Rall[t] = abs(np.exp(2j*np.pi*c).mean()); c = cn
    return W, nt, Rall

def metrics(W, nt, Rall):
    w = W.astype(float); ac = float(np.corrcoef(w[:-1], w[1:])[0, 1]) if w.std() > 0 else float('nan')
    runs = np.diff(np.flatnonzero(np.concatenate([[1], np.diff(W) != 0, [1]])))
    fano = float(nt.var()/nt.mean()) if nt.mean() > 0 else float('nan')
    lam = float(nt.mean())
    return dict(frac_plus=float((W == 1).mean()), lam=lam, pred=(1 + math.exp(-2*lam))/2, lag1=ac, mean_run=float(runs.mean()), fano=fano, R=float(Rall[len(Rall)//2:].mean()))

def variants(K):
    allm = np.ones(M, bool)
    capf = np.minimum(rmed/R_, 20.0)
    return {
        'free': (np.zeros(M), allm),
        'all': (np.full(M, K), allm),
        'eligible-only': (np.where(E_, K, 0.0), E_),
        'inert-only': (np.where(~E_, K, 0.0), ~E_),
        'fast-strong': (K*capf, allm),
        'slow-strong': (K*np.minimum(R_/rmed, 20.0), allm),
    }

def main(argv):
    prefix = 'clocks_sync_variants'
    if '--out' in argv: prefix = argv[argv.index('--out') + 1]
    starts = [3000, 5000, 7000, 9000, 11000, 13000, 15000, 17000]; T = 3000
    out = {}
    print('clocks: %d (%d eligible); r_med = %d; starts %s; T = %d' % (M, E_.sum(), rmed, starts, T))
    for K in (0.007, 0.05):
        print('\nK = %g' % K)
        print('%-14s %-14s %-12s %-14s %-14s %-14s %-14s %s' % ('variant', 'frac(W=+1)', 'Poisson pred', 'eligible ticks/step', 'lag-1 corr', 'mean run', 'Fano(ticks)', 'R (2nd half)'))
        for name, (kv, src) in variants(K).items():
            if name == 'free' and K != 0.007: continue
            res = [metrics(*run(N0, T, kv, src)) for N0 in starts]
            m = {k: (np.nanmean([r[k] for r in res]), np.nanstd([r[k] for r in res])/math.sqrt(len(res))) for k in res[0]}
            out[(K, name)] = m
            print('%-14s %-14s %-12s %-19s %-14s %-14s %-14s %s' % (name, '%.3f+-%.3f' % m['frac_plus'], '%.3f' % m['pred'][0], '%.3f' % m['lam'][0], *['%.3f+-%.3f' % m[k] for k in ('lag1', 'mean_run', 'fano', 'R')]))
    import matplotlib; matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    fig, axs = plt.subplots(2, 4, figsize=(17, 7.5))
    keys = [('frac_plus', 'fraction of steps with W = +1'), ('lag1', 'lag-1 autocorrelation of W'), ('fano', 'Fano factor of eligible ticks'), ('R', 'order parameter R (2nd half)')]
    for row, K in enumerate((0.007, 0.05)):
        names = [n for n in ('free', 'all', 'eligible-only', 'inert-only', 'fast-strong', 'slow-strong') if (K, n) in out]
        for col, (k, title) in enumerate(keys):
            ax = axs[row, col]; vals = [out[(K, n)][k][0] for n in names]; errs = [out[(K, n)][k][1] for n in names]
            ref = out[(0.007, 'free')][k]
            ax.bar(range(len(names)), vals, yerr=errs, color=['0.6' if n == 'free' else 'tab:blue' for n in names], capsize=3)
            if k == 'frac_plus': ax.plot(range(len(names)), [out[(K, n)]['pred'][0] for n in names], 'r_', ms=18, mew=2, label='Poisson-parity prediction from the tick rate'); ax.legend(fontsize=7)
            ax.axhspan(ref[0] - 2*ref[1], ref[0] + 2*ref[1], color='k', alpha=0.12); ax.set_xticks(range(len(names))); ax.set_xticklabels(names, rotation=35, ha='right', fontsize=8)
            ax.set_title('K = %g: %s' % (K, title), fontsize=9)
    fig.suptitle('Metronome what-if variants (grey band: free clocks +-2 s.e.).  Truncated sign (p <= 30000), NOT the root number.')
    fig.tight_layout(); fig.savefig(prefix + '.png', dpi=130); print('\nwrote', prefix + '.png')
    return 0
if __name__ == '__main__': sys.exit(main(sys.argv))
