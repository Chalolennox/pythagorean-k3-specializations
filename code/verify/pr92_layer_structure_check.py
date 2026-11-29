"""Layer structure of the P-affine image Gamma forced by the certified orders (owner notes), plus level-8 data.
Inputs (all owner certificates, human review pending):  |Gamma_3| = 256 (code/verify/kummer_affine8_replay.py),
|G_n| = 6*2^(4(n-1))/{24,48,96} for n = 3,4,5 and 2^(4n-8) for n >= 5, Gamma contains the full principal affine kernel at 64
(note KUMMER_AFFINE8_DISTRIBUTION), kernel H of Gamma -> G has index 32 in T = Z_2^2  (H = 4Z_2 e1 + 8Z_2 e2).
Layer subspace Lambda_k = {((g-1)/2^k | b/2^k) mod 2 : (g,b) in Gamma, g = 1 mod 2^k, b = 0 mod 2^k} in M_{2x3}(F_2) = F_2^6.
Facts used: (i) |Gamma_(k+1)|/|Gamma_k| = 2^dim Lambda_k; (ii) Lambda_k is contained in Lambda_(k+1) for k >= 2 (squaring);
(iii) the A-projection of Lambda_k is CONTAINED in the layer LG_k of G (dim = log2(|G_(k+1)|/|G_k|)); it can be smaller,
because an element g = 1 mod 2^k of G lifts to (g, b) with b only determined mod H, so b = 0 mod 2^k need not be attainable."""
import itertools, sys
from math import log2
src = open('code/verify/kummer_affine8_replay.py').read().split('for j in range(1,9)')[0]
ns = {}; exec(src, ns); G8, closure = ns['G'], ns['closure']
Gam3 = closure(G8, 8)
assert len(Gam3) == 256
# ---- orders
GL = lambda n: 6*2**(4*(n-1))
G_ord = {3: GL(3)//24, 4: GL(4)//48, 5: GL(5)//96, 6: GL(6)//96}
Hn = lambda n: (2**n//4)*(2**n//8)
Gam_ord = {3: 256, 6: G_ord[6]*Hn(6)}
print("|G_n|:", G_ord, " |Gamma_6| = 2^%d" % log2(Gam_ord[6]))
gdim = {k: int(log2(G_ord[k+1]//G_ord[k])) for k in (3, 4, 5)}
print("G-layer dims k=3,4,5:", gdim)
total = int(log2(Gam_ord[6]//Gam_ord[3])); print("sum of Gamma layer dims k=3,4,5 =", total)
sols = []
for d3, d4, d5 in itertools.product(range(7), repeat=3):
    if d3+d4+d5 != total or not d3 <= d4 <= d5: continue
    if any(d > gdim[k]+2 for d, k in ((d3, 3), (d4, 4), (d5, 5))): continue
    sols.append((d3, d4, d5))
print("admissible (dim L3, dim L4, dim L5):", sols)
assert sols == [(4, 5, 6), (5, 5, 5)], sols
# ---- Lambda_2 from level-8 data
mul = ns['mul']
def M_of(a): x, y, z, w, u, v = a; return ((x-1, y, u), (z, w-1, v))
L2 = set()
for a in Gam3:
    x, y, z, w, u, v = a
    if (x-1) % 4 == 0 and y % 4 == 0 and z % 4 == 0 and (w-1) % 4 == 0 and u % 4 == 0 and v % 4 == 0:
        M = M_of(a); L2.add(tuple((e//4) % 2 for row in M for e in row))   # integer division after reducing mod 8 into [0,8)
# careful: entries are reduced mod 8 so (x-1) may be negative; redo with normalized residues
L2 = set()
for a in Gam3:
    x, y, z, w, u, v = a
    ent = ((x-1) % 8, y % 8, u % 8, z % 8, (w-1) % 8, v % 8)
    if all(e % 4 == 0 for e in ent): L2.add(tuple((e//4) % 2 for e in ent))
print("Lambda_2 has", len(L2), "elements (dim %d)" % log2(len(L2)))
assert len(L2) == 8
span = lambda vs: {tuple(sum(c*v[i] for c, v in zip(cs, vs)) % 2 for i in range(6)) for cs in itertools.product((0, 1), repeat=len(vs))}
def rank2(e):  # e = (A11,A12,b1, A21,A22,b2) as rows [e0 e1 e2],[e3 e4 e5]
    r0, r1 = e[:3], e[3:]
    if not any(r0) and not any(r1): return 0
    if (r0 == r1) or not any(r0) or not any(r1): return 1
    return 2
from collections import Counter
print("rank profile of Lambda_2:", Counter(rank2(e) for e in L2))
# ---- invariance of layers under conjugation by Gamma_1 (elements of Gam3 reduced mod 2):  (A|beta) -> (g A g^-1 | g beta - g A g^-1 b)
def act(a, e):
    x, y, z, w, u, v = [t % 2 for t in a]
    g = ((x, y), (z, w)); det = (x*w-y*z) % 2; assert det == 1
    ginv = ((w, y), (z, x))      # inverse mod 2 (adjugate)
    A = ((e[0], e[1]), (e[3], e[4])); be = (e[2], e[5])
    mm = lambda P, Q: tuple(tuple(sum(P[i][k]*Q[k][j] for k in range(2)) % 2 for j in range(2)) for i in range(2))
    gAg = mm(mm(g, A), ginv)
    gb = tuple(sum(g[i][k]*be[k] for k in range(2)) % 2 for i in range(2))
    gAgb = tuple(sum(gAg[i][k]*(u, v)[k] for k in range(2)) % 2 for i in range(2))
    nb = tuple((gb[i]+gAgb[i]) % 2 for i in range(2))
    return (gAg[0][0], gAg[0][1], nb[0], gAg[1][0], gAg[1][1], nb[1])
acts = {tuple(t % 2 for t in a) for a in Gam3}
print("distinct elements of Gamma_1:", len(acts))
assert all(set(act(a, e) for e in L2) == L2 for a in Gam3), "Lambda_2 should be invariant"
print("Lambda_2 invariant under Gamma: ok")
# ---- invariant superspaces of Lambda_2 of dimension 4 and 5, and their rank-2 fractions
full = list(itertools.product((0, 1), repeat=6))
def add_vec(S, extra): return frozenset(tuple((s_[i]+c*extra[i]) % 2 for i in range(6)) for s_ in S for c in (0, 1))
inv = lambda S: all(frozenset(act(a, e) for e in S) == S for a in acts)
level = {frozenset(L2)}
cands = {4: [], 5: []}
for d in (4, 5):
    nxt = set()
    for S in level:
        for extra in full:
            if extra in S: continue
            T = add_vec(S, extra)
            if T not in nxt: nxt.add(T)
    level = nxt
    cands[d] = [S for S in nxt if inv(S)]
    # keep only invariant ones as seeds for the next dimension? (an invariant 5-space need not contain an invariant 4-space step by step)
    if d == 4: level4_all = nxt
# dimension 5 directly from all 4-dim superspaces (not only invariant ones)
nxt5 = set()
for S in level4_all:
    for extra in full:
        if extra not in S: nxt5.add(add_vec(S, extra))
cands[5] = [S for S in nxt5 if inv(S)]
for d in (4, 5):
    print("invariant %d-dim superspaces of Lambda_2: %d" % (d, len(cands[d])))
    for S in sorted(cands[d], key=lambda S: sorted(S)):
        c = Counter(rank2(e) for e in S); Aproj = {(e[0], e[1], e[3], e[4]) for e in S}
        n = len(S)
        print("  dim %d rank profile %s  Pr(rank2)=%.4f  A-proj dim %d  predicted shift of p6 (3,3)-stratum = %+.6f" % (d, dict(c), c[2]/n, int(log2(len(Aproj))), (c[2]/n-21/32)/256))
print("observed shift in p6 (5.76e6 primes, all strata) = +0.000126 +- 0.000035; observed shift in p7 = -0.000123 +- 0.000019")
print("PASS")
