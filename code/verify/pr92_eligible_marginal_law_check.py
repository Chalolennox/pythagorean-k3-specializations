#!/usr/bin/env python3
"""Compare the distribution of r = v2(#J(F_p)) - v2(ord_p P) over primes p with an eligible coordinate (n_p >= 1)
with the exact 2-adic law G(z) of Addendum 35 (owner's closure over eligibility fields, c3bfdc5).
Input: notes/data/pr92_active_order_eligible_primes_1e7.tsv with columns p d k N n (header-less)."""
from fractions import Fraction as Fr
import math, sys
num = [0, 20, Fr(-3,2), Fr(23,8), Fr(-7,8), Fr(15,32), Fr(9,256), Fr(-3,512), Fr(17,8192), Fr(-3,16384), Fr(17,262144), Fr(-3,524288), Fr(1,524288)]
# G(z) = N(z)/((4-z)(8-z)) = N(z)/(32 - 12 z + z^2): series coefficients g_r = (num_r + 12 g_{r-1} - g_{r-2}) / 32
R = 40; g = [Fr(0)] * (R + 1)
for r in range(R + 1):
    t = (num[r] if r < len(num) else 0) + (12 * g[r-1] if r >= 1 else 0) - (g[r-2] if r >= 2 else 0)
    g[r] = Fr(t) / 32
print("exact p_r:", [(r, float(g[r])) for r in range(0, 9)], " sum", float(sum(g)), " E[2^r]", float(sum(g[r] * 2**r for r in range(R + 1))))
rows = []
for l in open('notes/data/pr92_active_order_eligible_primes_1e7.tsv'):
    t = l.split()
    if len(t) >= 5 and t[0].isdigit():
        p, d, k, N, n = map(int, t[:5]); rows.append((p, d, k, N, n))
v2 = lambda m: (m & -m).bit_length() - 1
for label, wt in (("unweighted", lambda r: 1), ("weighted by n_p", lambda r: r[4])):
    cnt = {}; tot = 0
    for r in rows:
        rr = v2(r[3]) - v2(r[1]); w = wt(r); cnt[rr] = cnt.get(rr, 0) + w; tot += w
    chi = 0; cells = 0; print(label, "total", tot, "mean 2^r", sum(c * 2**r for r, c in cnt.items()) / tot)
    for r in range(1, 12):
        e = float(g[r]) * tot; o = cnt.get(r, 0); z = (o - e) / math.sqrt(e) if e > 0 else 0
        print(f"  r={r}: observed {o} expected {e:.1f} z={z:+.2f}")
        if e >= 5: chi += z * z; cells += 1
    print("  sum z^2 =", round(chi, 1), "over", cells, "cells")
