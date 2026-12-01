"""Follow-up statistics from notes/data/pr92_active_order_eligible_primes_1e7.tsv (columns p d c N n; eligible primes, c = accessible x-coordinates).
Prints: smallest rho = log d / log p among active primes, rho quantiles per prime decade, log-log slope of cumulative H_act(T) (lower bound, prime cutoff 1e7),
cumH/T, and S2 per prime decade times the decade top."""
import math, sys, collections
rows = [tuple(map(int, l.split())) for l in open("notes/data/pr92_active_order_eligible_primes_1e7.tsv")]
act = [(p, d, c) for p, d, c, N, nn in rows if c > 0]
print("eligible %d, active %d" % (len(rows), len(act)))
rho = lambda p, d: math.log(d) / math.log(p)
print("min rho over active primes: %.4f (p=%d, d=%d);  min d/sqrt(p): %.4f" % (min((rho(p, d), p, d) for p, d, c in act)[0], *min((rho(p, d), p, d) for p, d, c in act)[1:], min(d / math.sqrt(p) for p, d, c in act)))
dec = collections.defaultdict(list)
for p, d, c in act: dec[int(math.ceil(math.log10(p)))].append(rho(p, d))
for j in sorted(dec):
    v = sorted(dec[j]); n = len(v)
    print("p in (10^%d, 10^%d]: n=%6d  rho quantiles 0 / 1%% / 10%% / 50%% / 90%%: %.3f %.3f %.3f %.3f %.3f" % (j-1, j, n, v[0], v[n//100], v[n//10], v[n//2], v[9*n//10]))
# order-bin cumulative H
Hk = collections.defaultdict(float)
for p, d, c in act: Hk[int(math.log2(d))] += math.log(p)
cum = 0; pts = []
for k in range(0, 24):
    cum += Hk[k]; pts.append((k+1, cum))
print("cumulative H_act(T) (T=2^k):", " ".join("%d:%.0f" % (k, h) for k, h in pts if k >= 8))
sl = [(math.log2(pts[i][1]) - math.log2(pts[i-1][1])) for i in range(9, 20) if pts[i-1][1] > 0]
print("per-doubling log2 slope of cumH, k=10..20:", " ".join("%.2f" % s for s in sl))
print("cumH/T:", " ".join("%d:%.3f" % (k, h / 2**k) for k, h in pts if 8 <= k <= 22))
# least-squares slope
xs = [k for k, h in pts if 10 <= k <= 18]; ys = [math.log2(h) for k, h in pts if 10 <= k <= 18]
mx = sum(xs)/len(xs); my = sum(ys)/len(ys); b = sum((x-mx)*(y-my) for x, y in zip(xs, ys)) / sum((x-mx)**2 for x in xs)
print("least-squares exponent of cumH vs T on 2^10..2^18: %.3f" % b)
S2 = collections.defaultdict(float)
for p, d, c in act: S2[int(math.ceil(math.log10(p)))] += 1.0 / d**2
print("S2 per prime decade, and S2 * 10^j:", " ".join("%d:%.3e (%.2f)" % (j, S2[j], S2[j] * 10**j) for j in sorted(S2)))
