"""Analyze output of pr92_prime_side_moments (S(q), S_P(q) per prime q > X^0.2, p in (X,2X]).
Usage: python3 pr92_prime_side_moments_analyze.py X file1 [file2 ...]
Expected first moment (full Haar, g in GL2(F_q), linear part only):
  delta(q)  = (q^3-2q)/|GL2(F_q)|         density of 'Frobenius has eigenvalue 1' (q | N_p)
  deltaP(q) = (q^3-2q-1)/(|GL2| q) + 1/(|GL2| q^2)   density of 'q | N_p and P in qJ(F_p)'
Weights are log p, total weight over p in (X,2X] taken as the actual sum of log p over the primes processed."""
import sys, math
X = int(sys.argv[1]); files = sys.argv[2:]
S = {}; SP = {}; C = {}; CP = {}; total = 0; skipped = 0; above = [0, 0, 0, 0]
for fn in files:
    for line in open(fn):
        if line.startswith('#'):
            f = line.split(); total += int(f[1]); skipped += int(f[3])
            above[0] += float(f[5]); above[1] += int(f[6]); above[2] += float(f[7]); above[3] += int(f[8]); continue
        q, c, s, cp, sp = line.split(); q = int(q)
        S[q] = S.get(q, 0) + float(s); C[q] = C.get(q, 0) + int(c); SP[q] = SP.get(q, 0) + float(sp); CP[q] = CP.get(q, 0) + int(cp)
# total weight sum log p over primes in (X,2X]  (sieve)
def primes_in(a, b):
    n = b; sv = bytearray([1]) * (n + 1); sv[0:2] = b'\x00\x00'
    for i in range(2, int(n ** .5) + 1):
        if sv[i]: sv[i*i::i] = bytearray(len(sv[i*i::i]))
    return [i for i in range(a + 1, b + 1) if sv[i]]
import numpy as np
n = 2 * X; sv = np.ones(n + 1, dtype=bool); sv[:2] = False
for i in range(2, int(n ** .5) + 1):
    if sv[i]: sv[i*i::i] = False
ps = np.nonzero(sv[X + 1:])[0] + X + 1
W = float(np.log(ps.astype(float)).sum()); npr = len(ps)
print(f"X={X} primes={npr} processed={total} skipped={skipped} total log-weight W={W:.1f} (W/X={W/X:.4f})")
def gl2(q): return q * (q - 1) ** 2 * (q + 1)
rows = []
for q in sorted(S):
    d = (q**3 - 2*q) / gl2(q); dp = (q**3 - 2*q - 1) / (gl2(q) * q) + 1 / (gl2(q) * q * q)
    rows.append((q, S[q], W * d, SP[q], W * dp, C[q]))
# dyadic bands in q
lo = X ** 0.25
print("band(q)  #q  sumS/sumE  maxS/E(q)  maxz  | sumS_P/sumE_P  maxS_P/E_P(q)  (z = (S-E)/sqrt(E log X))")
Y = lo
band = []
b = 0
edges = [lo * 2 ** k for k in range(0, 12)]
for k in range(len(edges) - 1):
    a, bb = edges[k], edges[k + 1]
    rs = [r for r in rows if a < r[0] <= bb]
    if not rs: continue
    sS = sum(r[1] for r in rs); sE = sum(r[2] for r in rs); sP = sum(r[3] for r in rs); sEP = sum(r[4] for r in rs)
    mx = max(r[1] / r[2] for r in rs if r[2] > 0); mz = max((r[1] - r[2]) / math.sqrt(r[2] * math.log(X)) for r in rs if r[2] > 0)
    mxP = max(r[3] / r[4] for r in rs if r[4] > 0)
    print(f"({a:9.0f},{bb:9.0f}] {len(rs):6d}  {sS/sE:8.4f}  {mx:8.3f}  {mz:7.2f}  | {sP/sEP:9.4f}  {mxP:9.3f}")
q0 = [r for r in rows if r[0] > lo]
print("above-QMAX weight:", above)
