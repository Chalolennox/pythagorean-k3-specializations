"""Merge the .sums/.tsv files of pr92_active_order_bins.c and print the tables of the owner's diagnostic (order bins, cumulative H_act(T)/T^2,
prime-decade x order-ratio bins, small-order diagonal fractions) plus the owner's historical 10^7 assertions.
usage: python3 pr92_active_order_bins_assemble.py full0 full1 [out_tsv_prefix]"""
import sys, math, collections
files = sys.argv[1:3]
tot = [0, 0, 0, 0, 0.0, 0, 0]
bins = collections.defaultdict(lambda: [0, 0.0, 0.0, 0.0, 0.0, 0.0])
dec = {}
for f in files:
    for line in open(f + ".sums"):
        t = line.split()
        if t[0] == "totals":
            for i in range(4): tot[i] += int(t[1+i])
            tot[4] += float(t[5]); tot[5] += int(t[6]); tot[6] += int(t[7])
        elif t[0] == "bin":
            k, c = int(t[1]), int(t[2]); b = bins[(k, c)]; b[0] += int(t[3])
            for i in range(5): b[1+i] += float(t[4+i])
        elif t[0] == "dec":
            j, q = int(t[1]), int(t[2]); d = dec.setdefault((j, q), [0] + [0.0]*7); d[0] += int(t[3])
            for i in range(7): d[1+i] += float(t[4+i])
print("examined %d  eligible %d  active %d  accessible coordinates %d  sum 2c/d = %.12f  (small-p brute checks %d, brute-force group counts %d)" % tuple(tot))
print("owner's 10^7 assertions: examined 664576, eligible 131581, active 43693, coords 51070, mean 0.635668155629 :",
      (tot[0], tot[1], tot[2], tot[3]) == (664576, 131581, 43693, 51070) and abs(tot[4] - 0.63566815562898333391) < 1e-12)
print("\nORDER BINS (multiplicity-summed): d in [2^k, 2^(k+1)), count, H_trunc = sum log p, S1, S2, S3, weighted S2 = sum log p / d^2")
K = max(k for k, c in bins) + 1; cum = 0.0; rows = []
for k in range(K):
    cnt = sum(bins[(k, c)][0] for c in range(1, 7) if (k, c) in bins); H = sum(bins[(k, c)][1] for c in range(1, 7) if (k, c) in bins)
    S1 = sum(bins[(k, c)][2] for c in range(1, 7) if (k, c) in bins); S2 = sum(bins[(k, c)][3] for c in range(1, 7) if (k, c) in bins)
    S3 = sum(bins[(k, c)][4] for c in range(1, 7) if (k, c) in bins); W = sum(bins[(k, c)][5] for c in range(1, 7) if (k, c) in bins)
    cum += H; rows.append((k, cnt, H, S1, S2, S3, W, cum))
    print("k=%2d  [%8d,%8d)  n=%6d  H=%12.3f  S1=%.6e  S2=%.6e  S3=%.3e  W=%.6e  cumH=%12.3f  cumH/T^2=%.5f (T=2^%d)" % (k, 2**k, 2**(k+1), cnt, H, S1, S2, S3, W, cum, cum/4.0**(k+1), k+1))
print("\ntotal S1 = %.6f, S2 = %.8f, weighted S2 = %.6f, S3 = %.3e" % tuple(sum(r[i] for r in rows) for i in (3, 4, 6, 5)))
print("\nPRIME DECADE x ORDER RATIO: ratio bins q1: d^4<p, q2: d^3<p, q3: d^2<p, q4: d^4<p^3, q5: rest")
bounds = [1000, 10000, 100000, 1000000, 10000000]; Ms = [2, 3, 17, 39, 51]
for j in range(5):
    print("p <= %8d: " % bounds[j] + "  ".join("q%d n=%5d S2=%.3e" % (q+1, dec[(j, q)][0], dec[(j, q)][1]) for q in range(5)) + "   decade S2 = %.4e" % sum(dec[(j, q)][1] for q in range(5)))
print("\nDIAGONAL D_m by prime decade (sum over ratio bins) and fraction from d < p^(1/2)... bins q1..q3 (d^2<p):")
for a, m in enumerate(Ms):
    cols = []
    for j in range(5):
        z = sum(dec[(j, q)][3+a] for q in range(5)); sm = sum(dec[(j, q)][3+a] for q in range(3))
        cols.append("%.3e (%s)" % (z, "%.3f" % (sm/z) if z > 0 else "undef"))
    print("m=%2d  total %.11e   by decade (fraction small-order): %s" % (m, sum(dec[(j, q)][3+a] for j in range(5) for q in range(5)), "  ".join(cols)))
print("owner's expected totals: .00142932066146 .00250009481260 .0117562110698 .0670723441112 .0256371724357")
if len(sys.argv) > 3:
    with open(sys.argv[3] + ".tsv", "w") as o:
        for f in files:
            o.write(open(f + ".tsv").read())
