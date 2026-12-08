"""Analyze output of pr92_f2_collisions: direction labels xi_p in P^1(F_q) of the cyclic stratum, per (p, q, eligible U).
Usage: python3 pr92_f2_collisions_analyze.py X file1 [file2 ...]
Definitions (owner's `PROJECTIVE_OCCUPANCY_AND_CYCLIC_OBSTRUCTION`): a_{p,xi} = (number of eligible points U at p with kernel direction xi) * log p;
S_xi = sum_p a_{p,xi}; S = sum_xi S_xi; Z = weight of zero functional; F2 = sum_xi (S_xi^2 - sum_p a_{p,xi}^2) (distinct-prime ordered pairs, same xi).
Expected F2 for independent uniform directions: (S^2 - sum_p a_p^2)/(q+1), a_p = sum_xi a_{p,xi}.
Reported per dyadic band of q from X^(1/4): sum F2 / sum expected; and the owner's scaled maxima K = q^2 max S_xi/X, V = q^3 sum S_xi^2/X^2, VF = q^3 F2/X^2."""
import sys, math, collections
X = int(sys.argv[1]); files = sys.argv[2:]
ev = collections.defaultdict(list); Z = collections.defaultdict(float); stat = collections.Counter()
for fn in files:
    for line in open(fn):
        f = line.split()
        if not f: continue
        if f[0] == 'E':
            q, xi, c, pm, lg = int(f[1]), int(f[2]), int(f[3]), int(f[4]), float(f[5]); ev[q].append((xi, c * lg, pm))
        elif f[0] == 'Z': Z[int(f[1])] += int(f[3]) * float(f[4])
        elif f[0] in 'ND': stat[f[0]] += 1
        elif f[0] == 'P': stat['P'] += 1
rows = []
for q, L in ev.items():
    Sxi = collections.defaultdict(float); D = collections.defaultdict(float); Pp = collections.defaultdict(float)
    for xi, a, pm in L: Sxi[xi] += a; D[xi] += a * a; Pp[pm] += a
    S = sum(Sxi.values()); sumsq = sum(v * v for v in Sxi.values()); F2 = sum(Sxi[x] ** 2 - D[x] for x in Sxi)
    off = S * S - sum(v * v for v in Pp.values()); exp2 = off / (q + 1)
    rows.append((q, S, sumsq, F2, exp2, max(Sxi.values()), len(L)))
print(f"X={X} stats {dict(stat)}  (N = noncyclic q-part skipped, D = dlog failure)")
print("band(q)       #q   S/(X*dens)  sumF2/sumExp  K=q^2 maxS/X  V=q^3 sumSxi^2/X^2  VF=q^3 F2/X^2 | max over q in band")
lo = X ** 0.25
edges = [lo * 2 ** k for k in range(0, 12)]
for k in range(len(edges) - 1):
    a, b = edges[k], edges[k + 1]
    rs = [r for r in rows if a < r[0] <= b]
    if not rs: continue
    sF = sum(r[3] for r in rs); sE = sum(r[4] for r in rs)
    K = max(r[0] ** 2 * r[5] / X for r in rs); V = max(r[0] ** 3 * r[2] / X ** 2 for r in rs); VF = max(r[0] ** 3 * r[3] / X ** 2 for r in rs)
    Ssum = sum(r[1] for r in rs)
    print(f"({a:8.0f},{b:8.0f}] {len(rs):5d}  S={Ssum:12.1f}  {sF/sE if sE>0 else float('nan'):8.3f} (F2={sF:.1f}, exp={sE:.1f})  K={K:6.3f}  V={V:7.3f}  VF={VF:7.3f}")
print("zero-functional weight Z per band:")
for k in range(len(edges) - 1):
    a, b = edges[k], edges[k + 1]
    z = sum(v for q, v in Z.items() if a < q <= b); print(f"  ({a:8.0f},{b:8.0f}] Z={z:10.2f}")
