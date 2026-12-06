#!/usr/bin/env python3
"""Check hypothesis (M) of Addendum 48 on the active primes <= 1e7:
   #{p in (Y,2Y] : p active, d_p <= T}  <=  C * T^2 / (Y log Y)   for all Y >= 2, 1 <= T <= Y.
Prints, for each dyadic Y = 2^k, the maximal ratio  count * Y log Y / T^2  over T (and the T attaining it),
and the minimum of d_p^2/(p log p) over active primes."""
import math
rows = []
for l in open('notes/data/pr92_active_order_eligible_primes_1e7.tsv'):
    t = l.split()
    if len(t) >= 5 and t[0].isdigit():
        p, d, k, N, n = map(int, t[:5])
        if k >= 1: rows.append((p, d))
print("active primes", len(rows))
print("min d^2/p      :", min((d * d / p, p, d) for p, d in rows))
print("min d^2/(p ln p):", min((d * d / (p * math.log(p)), p, d) for p, d in rows))
print("max p/d^2 ratio check (p < d^2 for all?):", max((p / (d * d), p, d) for p, d in rows))
best = 0
for k in range(6, 24):
    Y = 2 ** k; Z = [(p, d) for p, d in rows if Y < p <= 2 * Y]
    if not Z: continue
    ds = sorted(d for p, d in Z); worst = (0, 0)
    for i, d in enumerate(ds):
        cnt = i + 1; r = cnt * Y * math.log(Y) / d ** 2
        if r > worst[0]: worst = (r, d)
    best = max(best, worst[0])
    print(f"Y=2^{k}: active {len(Z)}, max over T of count*Y*lnY/T^2 = {worst[0]:.3f} at T={worst[1]}")
print("overall max ratio (empirical C):", round(best, 3))
