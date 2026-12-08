#!/usr/bin/env python3
"""Does the Poisson-parity relation survive enlarging the clock set?  (continuation of clocks_sync_variants.py; real system: K = 0, free clocks.)
Input: JSON of clocks (p, r, l, chi) from clocks_fast.py (nested in B: clocks with p <= B are a prefix after sorting by p).
For each bound B and each window of steps n in [N0, N0+T): the truncated sign W_n = (-1)^(# eligible clocks (chi = +1) with n = +-l mod r), counted
EXACTLY by integer arithmetic (no phase model needed: clock (p,r,l) ticks at n iff n = l or r-l mod r).
Compared quantities:  lam = mean number of eligible ticks per step in the window;
  pred_P  = (1 + exp(-2 lam))/2                      (Poisson number of ticks, uniform rate)
  pred_B  = (1 + prod_j (1 - 2 q_j))/2               (independent clocks, q_j = fraction of window steps at which clock j ticks)
  frac    = observed fraction of steps with W = +1.
The truncated sign (primes <= B only) is NOT the root number.   Usage: python3 clocks_scaling.py clocks.json [--out prefix]"""
import sys, json, math
import numpy as np
def window_stats(rows, N0, T):
    n = np.arange(N0, N0 + T, dtype=np.int64)
    cnt = np.zeros(T, dtype=np.int64); logprod = 0.0; neg = False; nclk = 0; zero = False; prod_sign = 1.0
    for p, r, l, chi in rows:
        if chi != 1: continue
        nclk += 1
        res = {l % r, (-l) % r}
        hit = np.zeros(T, dtype=bool)
        for a in res:
            # n = a mod r  <=>  n - a divisible by r
            first = N0 + ((a - N0) % r)
            if first < N0 + T: hit[first - N0::r] = True
        c = int(hit.sum()); cnt += hit
        q = c / T
        f = 1 - 2*q
        if f == 0: zero = True
        else:
            if f < 0: prod_sign = -prod_sign
            logprod += math.log(abs(f))
    lam = cnt.mean()
    prodv = 0.0 if zero else prod_sign*math.exp(logprod)
    W = np.where(cnt % 2 == 0, 1, -1)
    return dict(lam=float(lam), frac=float((W == 1).mean()), predP=(1 + math.exp(-2*lam))/2, predB=(1 + prodv)/2, nclk=nclk,
                lag1=float(np.corrcoef(W[:-1], W[1:])[0, 1]) if W.std() > 0 else float('nan'), fano=float(cnt.var()/lam) if lam > 0 else float('nan'))
def main(argv):
    rows = sorted(map(tuple, json.load(open(argv[1]))))
    Bmax = max(x[0] for x in rows)
    Bs = [b for b in (3000, 10000, 30000, 100000, 300000, 1000000, 3000000) if b <= Bmax]
    if Bmax not in Bs: Bs.append(Bmax)
    starts = [3000, 20000, 40000, 60000, 80000, 100000]; T = 20000
    print('clocks file: %d clocks, max p = %d; windows N0 in %s, T = %d' % (len(rows), Bmax, starts, T))
    hdr = '%-9s %-7s %-9s %-14s %-12s %-12s %-10s %-10s %-10s' % ('B', 'clocks', 'elig', 'lam (mean+-se)', 'frac(W=+1)', 'Poisson', 'indep.', 'lag-1', 'Fano')
    print(hdr); res_all = {}
    for B in Bs:
        sub = [x for x in rows if x[0] <= B]
        rs = [window_stats(sub, N0, T) for N0 in starts]
        def ms(k): v = np.array([r[k] for r in rs]); return v.mean(), v.std()/math.sqrt(len(v))
        res_all[B] = {k: ms(k) for k in rs[0]}; res_all[B]['elig'] = sum(1 for x in sub if x[3] == 1); res_all[B]['n'] = len(sub)
        m = res_all[B]
        print('%-9d %-7d %-9d %-14s %-12s %-12s %-10s %-10s %-10s' % (B, len(sub), m['elig'], '%.3f+-%.3f' % m['lam'], '%.4f+-%.4f' % m['frac'], '%.4f' % m['predP'][0], '%.4f' % m['predB'][0], '%.3f' % m['lag1'][0], '%.3f' % m['fano'][0]))
    # long-run rate sum 2/r over eligible clocks, vs finite-window rate
    print('\nlong-run tick rate  sum_{eligible} 2/r  (r > window means only l in window matters; the window rate is smaller):')
    for B in Bs:
        sub = [x for x in rows if x[0] <= B and x[3] == 1]
        print('  B=%-8d  sum 2/r = %.3f' % (B, sum((1 if 2*l == r else 2)/r for p, r, l, c in sub)))
    if '--out' in argv:
        import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
        pre = argv[argv.index('--out') + 1]
        fig, ax = plt.subplots(1, 2, figsize=(11, 4.2)); x = Bs
        ax[0].errorbar(x, [res_all[B]['frac'][0] for B in x], [res_all[B]['frac'][1] for B in x], fmt='ko-', label='observed frac(W=+1)')
        ax[0].plot(x, [res_all[B]['predP'][0] for B in x], 'r_', ms=16, mew=2, label='Poisson parity (1+e^{-2 lam})/2')
        ax[0].plot(x, [res_all[B]['predB'][0] for B in x], 'b+', ms=12, mew=2, label='independent clocks')
        ax[0].axhline(.5, color='0.6', ls=':'); ax[0].set_xscale('log'); ax[0].set_xlabel('prime bound B'); ax[0].legend(fontsize=8); ax[0].set_title('truncated sign: fraction of steps with W = +1')
        ax[1].errorbar(x, [res_all[B]['lam'][0] for B in x], [res_all[B]['lam'][1] for B in x], fmt='ko-'); ax[1].set_xscale('log'); ax[1].set_xlabel('prime bound B'); ax[1].set_title('eligible ticks per step (window mean)')
        fig.suptitle('Free (K = 0) clocks, exact tick counts; truncated sign is NOT the root number', fontsize=9); fig.tight_layout(); fig.savefig(pre + '.png', dpi=130); print('wrote', pre + '.png')
if __name__ == '__main__': main(sys.argv)
