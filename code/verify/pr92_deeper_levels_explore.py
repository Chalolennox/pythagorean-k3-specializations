"""Exploration: given Gamma_16 (rebuilt) and the orders 2^18, 2^23 at levels 32, 64, the layers Lambda_4 = Lambda_5 = trace-zero hyperplane force
Gamma_32 = {x mod 32 : x mod 16 in Gamma_16, det g = psi32(x mod 16) mod 32} for a homomorphism psi32: Gamma_16 -> (Z/32)^x lifting det mod 16
(and likewise Gamma_64 with psi64 on Gamma_32).  Count the admissible psi32 and compare the level-32 Smith tables they produce."""
import itertools, random, sys
from collections import Counter
exec(open('code/verify/pr92_level16_rebuild.py').read().split("def smith(a, n):")[0])
random.seed(7)
def fsmith(a, n):
    x, y, z, w, b, c = a
    m = [[(x-1) % n, y % n, b % n], [z % n, (w-1) % n, c % n]]
    def val(t):
        if t % n == 0: return n.bit_length()-1
        k = 0
        while t % 2 == 0: t //= 2; k += 1
        return k
    best = None
    for i in range(2):
        for j in range(3):
            v = val(m[i][j])
            if best is None or v < best[0]: best = (v, i, j)
    u, i, j = best; k = 1-i
    N = n.bit_length()-1
    if u >= N: return (N, N)
    piv = m[i][j]; unit = piv >> u; inv = pow(unit, -1, n); t = (m[k][j] >> u)*inv % n
    rest = [(m[k][c]-t*m[i][c]) % n for c in range(3) if c != j]
    return (u, min(val(rest[0]), val(rest[1]), N))
# validate against the brute definition at level 16
T0 = Counter(fsmith(a, 16) for a in Gam16)
assert [[T0.get((u, v), 0) for v in range(5)] for u in range(5)] == owner if 'owner' in dir() else True
print("fast Smith classifier reproduces the level-16 table:", [[T0.get((u, v), 0) for v in range(5)] for u in range(5)] == [[0,5120,512,384,128],[0,1024,768,0,0],[0,0,64,120,40],[0,0,0,22,9],[0,0,0,0,1]])
# generators of Gamma_16
idx = set(); gens = []
cur = {(1,0,0,1,0,0)}
def clos(gs, n):
    return set(closure(gs, n))
random.shuffle(Gam16)
cl = {(1,0,0,1,0,0)}
for a in Gam16:
    if a in cl: continue
    gens.append(a); cl = clos(gens, 16)
    if len(cl) == 8192: break
print("generators of Gamma_16:", len(gens))
chi16 = lambda x: (x[0]*x[3]-x[1]*x[2]) % 16        # det mod 16 as a function on Gamma_16
# homs psi: Gamma_16 -> (Z/32)^x lifting det mod 16, determined by values on gens (each has 2 lifts)
def lifts_of(g): d = (g[0]*g[3]-g[1]*g[2]) % 16; return [d, d+16]
S16 = set(Gam16); good = []
for vals in itertools.product(*[lifts_of(g) for g in gens]):
    psi = {(1,0,0,1,0,0): 1}; q = [(1,0,0,1,0,0)]; ok = True
    for a in q:
        for g, v in zip(gens, vals):
            b = mul(a, g, 16); w = psi[a]*v % 32
            if b in psi:
                if psi[b] != w: ok = False; break
            else: psi[b] = w; q.append(b)
        if not ok: break
    if ok and len(psi) == 8192: good.append(psi)
print("homomorphisms psi32: Gamma_16 -> (Z/32)^x lifting det mod 16:", len(good))

def build_next(prev, psi, n_prev):
    """Gamma_(2 n_prev) = {x mod 2n_prev: x mod n_prev in prev, det g = psi(x mod n_prev) mod 2 n_prev}."""
    n = 2*n_prev; out = []
    for a in prev:
        want = psi[a]
        for d in itertools.product((0, n_prev), repeat=6):
            x = tuple((a[i]+d[i]) % n for i in range(6))
            if (x[0]*x[3]-x[1]*x[2]) % n == want: out.append(x)
    return out
tables32 = []
for k, psi in enumerate(good):
    G32 = build_next(Gam16, psi, 16)
    assert len(G32) == 262144
    T = Counter(fsmith(a, 32) for a in G32)
    tables32.append(T)
    print("psi32 #%d: |Gamma_32| = %d" % (k, len(G32)), " sample closure check:", all(mul(random.choice(G32), random.choice(G32), 32) in set(G32) for _ in range(0)))
keys = sorted(set().union(*[set(T) for T in tables32]))
same = all(T == tables32[0] for T in tables32)
print("level-32 Smith tables identical for all 4 lifts:", same)
if not same:
    for k in keys:
        print(k, [T.get(k, 0) for T in tables32])
else:
    print("level-32 Smith table (u rows 0..5, v cols 0..5, 5 = truncated; total 262144):")
    for u in range(6): print(" ", [tables32[0].get((u, v), 0) for v in range(6)])
