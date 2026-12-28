"""The owner's proposed next diagnostic (notes/KUMMER_ACTIVE_ORDER_NUMERICS_2026-12-01.md): list the active primes with sqrt(p) <= d_p < p^(3/4), with multiplicity, index N/d and index factors, d/sqrt(p).
Input: notes/data/pr92_active_order_eligible_primes_1e7.tsv (p d c N n).  Also compares the active population with the eligible one."""
import math, collections
rows = [tuple(map(int, l.split())) for l in open("notes/data/pr92_active_order_eligible_primes_1e7.tsv")]
def fac(n):
    f = {}; q = 2
    while q * q <= n:
        while n % q == 0: f[q] = f.get(q, 0) + 1; n //= q
        q += 1
    if n > 1: f[n] = f.get(n, 0) + 1
    return f
act = [r for r in rows if r[2] > 0]
mid = [r for r in act if r[1] < r[0] ** 0.75 and r[1] >= math.sqrt(r[0])]
low = [r for r in act if r[1] < math.sqrt(r[0])]
print("active %d: d < sqrt p: %d; sqrt p <= d < p^(3/4): %d; d >= p^(3/4): %d" % (len(act), len(low), len(mid), len(act) - len(low) - len(mid)))
dec = collections.Counter(int(math.ceil(math.log10(r[0]))) for r in mid); print("intermediate by prime decade:", dict(sorted(dec.items())))
print("multiplicity c among intermediate:", dict(sorted(collections.Counter(r[2] for r in mid).items())), " among all active:", dict(sorted(collections.Counter(r[2] for r in act).items())))
ind = lambda r: r[3] // r[1]
print("index N/d among intermediate: min %d, median %d, max %d;  among all active: median %d, fraction with index 1: %.3f, index 2: %.3f" % (min(map(ind, mid)), sorted(map(ind, mid))[len(mid)//2], max(map(ind, mid)), sorted(map(ind, act))[len(act)//2], sum(1 for r in act if ind(r) == 1)/len(act), sum(1 for r in act if ind(r) == 2)/len(act)))
print("fraction of intermediate primes whose index has a prime factor > 100: %.3f; largest prime factor of the index, quantiles (10/50/90%%): " % (sum(1 for r in mid if max(fac(ind(r))) > 100)/len(mid)), end="")
lp = sorted(max(fac(ind(r))) if ind(r) > 1 else 1 for r in mid); print(lp[len(lp)//10], lp[len(lp)//2], lp[9*len(lp)//10])
# eligibility vs activity by size of index: P(active | d) heuristic check: among eligible primes, activity probability vs ratio d/N
bins = collections.defaultdict(lambda: [0, 0])
for p, d, c, N, nn in rows:
    k = min(int(-math.log2(d / N)), 12) if d < N else 0
    bins[k][0] += 1; bins[k][1] += (c > 0)
print("eligible primes grouped by log2(N/d) (cap 12): fraction active (heuristic: ~ proportional to number of candidates * d/N):")
for k in sorted(bins): print("  log2(N/d) = %2d: %6d primes, active %.4f" % (k, bins[k][0], bins[k][1] / bins[k][0]))
print("\nfirst 40 and last 10 intermediate-order primes: p d c N index d/sqrt(p) rho  index factorisation")
for r in mid[:40] + mid[-10:]:
    p, d, c, N, nn = r; print("%8d %7d %d %8d %5d %6.2f %.3f  %s" % (p, d, c, N, ind(r), d / math.sqrt(p), math.log(d) / math.log(p), fac(ind(r))))
