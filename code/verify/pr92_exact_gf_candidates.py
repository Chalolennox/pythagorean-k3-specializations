"""EXACT generating function candidates.  Conditional on the owner's certified orders (|Gamma_4|=2^13 [now certified], |Gamma_5|=2^18, |Gamma_6|=2^23,
stabilisation: Gamma contains the full principal affine kernel at level 64) the layers Lambda_3 = Lambda_4 = Lambda_5 = trace-zero hyperplane are forced, hence
Gamma_32 = {x mod 32 : x mod 16 in Gamma_16, det g = psi32(x mod 16) mod 32},  Gamma_64 = {x mod 64 : x mod 32 in Gamma_32, det g = psi64(x mod 32) mod 64}
for homomorphisms psi32, psi64 lifting det (the cyclotomic characters).  Enumerate ALL such pairs, build the level-64 Smith table (only classes unresolved at level 32 need
to be lifted), and compute G(z) exactly by the master formula with n = 6."""
import itertools, random, sys
from collections import Counter
from fractions import Fraction as Fr
exec(open('code/verify/pr92_deeper_levels_explore.py').read().split("def build_next")[0])
def build_next(prev, psi, n_prev):
    n = 2*n_prev; out = []
    for a in prev:
        want = psi[a]
        for d in itertools.product((0, n_prev), repeat=6):
            x = tuple((a[i]+d[i]) % n for i in range(6))
            if (x[0]*x[3]-x[1]*x[2]) % n == want: out.append(x)
    return out
def find_gens(G, n):
    gens = []; cl = {(1,0,0,1,0,0)}; L = G[:]; random.shuffle(L)
    for a in L:
        if a in cl: continue
        gens.append(a); cl = set(closure(gens, n))
        if len(cl) == len(G): break
    return gens
def hom_lifts(G, n):
    """all homomorphisms psi: G -> (Z/2n)^x with psi = det mod n, G a group mod n."""
    gens = find_gens(G, n); results = []
    lift = lambda g: [(g[0]*g[3]-g[1]*g[2]) % n, (g[0]*g[3]-g[1]*g[2]) % n + n]
    for vals in itertools.product(*[lift(g) for g in gens]):
        psi = {(1,0,0,1,0,0): 1}; q = [(1,0,0,1,0,0)]; ok = True; qi = 0
        while qi < len(q) and ok:
            a = q[qi]; qi += 1
            for g, v in zip(gens, vals):
                b = mul(a, g, n); w = psi[a]*v % (2*n)
                if b in psi:
                    if psi[b] != w: ok = False; break
                else: psi[b] = w; q.append(b)
        if ok and len(psi) == len(G): results.append(psi)
    return results, len(gens)
def master(table6, n=6, NMAX=60):
    """G(z) coefficients from a level-n Smith table {(u,v): count} (v truncated at n) via the master formula."""
    tot = sum(table6.values()); p = [Fr(0)]*(NMAX+1)
    for (u, v), c in table6.items():
        w = Fr(c, tot)
        if v < n: p[u+v] += w
        elif u < n:
            for k in range(NMAX+1-(n+u)): p[n+u+k] += w*Fr(3, 4**(k+1))
        else:
            for k in range(NMAX+1-2*n):
                p[2*n+k] += w*Fr(21, 32)*sum(Fr(1, 8)**i*Fr(1, 4)**(k-i) for i in range(k+1))
    return p
results = {}
for i32, psi32 in enumerate(good):
    G32 = build_next(Gam16, psi32, 16); assert len(G32) == 262144
    T5 = {}; unresolved = []
    for a in G32:
        t = fsmith(a, 32); T5[t] = T5.get(t, 0)+1
        if t[1] >= 5: unresolved.append(a)
    psis64, ng = hom_lifts(G32, 32)
    print("psi32 #%d: |Gamma_32| = %d, %d generators, %d unresolved classes, %d lifts psi64" % (i32, len(G32), ng, len(unresolved), len(psis64)), flush=True)
    for i64, psi64 in enumerate(psis64):
        T6 = Counter()
        for t, c in T5.items():
            if t[1] < 5: T6[t] += 32*c
        for a in unresolved:
            want = psi64[a]
            for d in itertools.product((0, 32), repeat=6):
                x = tuple((a[i]+d[i]) % 64 for i in range(6))
                if (x[0]*x[3]-x[1]*x[2]) % 64 == want: T6[fsmith(x, 64)] += 1
        assert sum(T6.values()) == 2**23
        key = tuple(sorted(T6.items()))
        results.setdefault(key, []).append((i32, i64))
print("distinct level-64 Smith tables over all (psi32, psi64):", len(results))
for key, who in results.items():
    T6 = dict(key); print("table realised by %d pairs; rows u=0..6, cols v=0..6 (6 = truncated):" % len(who))
    for u in range(7): print("  ", [T6.get((u, v), 0) for v in range(7)])
    p = master(T6)
    print("  G(z) series r=0..12:", [str(x) for x in p[:13]])
    # rational form with denominator (4-z)(8-z)
    den = [Fr(32), Fr(-12), Fr(1)]
    num = [sum(den[j]*p[k-j] for j in range(3) if k-j >= 0) for k in range(16)]
    print("  numerator coefficients of G(z) (4-z)(8-z):", [str(x) for x in num if True][:14])
    print("  G(1) check:", float(sum(p)))
import pickle; pickle.dump(results, open('/tmp/claude-0/-home-claude/f951875f-4eab-5327-af5c-738cdba664d4/scratchpad/exact_gf_results.pkl', 'wb'))
