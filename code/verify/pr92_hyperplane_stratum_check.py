"""Prediction of the (3,3)-stratum (g = 1 mod 8, b = 0 mod 8; mass 1/256) under the layer hypothesis
Lambda_3 = Lambda_4 = Lambda_5 = hyperplane {lambda . e = 0}, Lambda_k = F_2^6 for k >= 6  (dims (5,5,5); the other admissible
option (4,5,6) is excluded by the data, see pr92_layer_structure_check.py).  Then N = (g-1|b)/8 is Haar on {N in Z_2^(2x3) : phi(N) = 0 mod 8}
with phi a Z/8-linear functional reducing to lambda mod 2.  Pr(r_N = 0, 1) depend only on phi mod 4 (exact enumeration over N mod 4).
Compared with the model G* (N uniform on all of Z_2^(2x3)) and with the observed shifts of p_6, p_7 (primes <= 1e8)."""
import itertools
from fractions import Fraction as Fr
src = open('code/verify/pr92_layer_structure_check.py').read().split("# ---- invariant superspaces")[0]
import io, contextlib
ns = {}
with contextlib.redirect_stdout(io.StringIO()): exec(src, ns)
L2, act, acts, rank2 = ns['L2'], ns['act'], ns['acts'], ns['rank2']
full = list(itertools.product((0, 1), repeat=6))
def span_add(S, e): return frozenset(tuple((s[i]+c*e[i]) % 2 for i in range(6)) for s in S for c in (0, 1))
# all invariant hyperplanes containing Lambda_2 (dim-5 invariant superspaces)
hyp = set()
for lam in full:
    if not any(lam): continue
    S = frozenset(e for e in full if sum(a*b for a, b in zip(lam, e)) % 2 == 0)
    if L2 <= S and all(frozenset(act(a, e) for e in S) == S for a in acts): hyp.add((lam, S))
print("invariant hyperplanes containing Lambda_2:", len(hyp))
def rN_probs(lam_mod4):
    """Pr(r_N = 0), Pr(r_N = 1) for N uniform on {N mod 4 : phi(N) = 0 mod 4}; entries ordered (n11,n12,n13,n21,n22,n23)."""
    tot = c0 = c1 = 0
    for N in itertools.product(range(4), repeat=6):
        if sum(l*n for l, n in zip(lam_mod4, N)) % 4: continue
        tot += 1
        a = (N[0], N[1], N[2]); b = (N[3], N[4], N[5])
        minors = [(a[i]*b[j]-a[j]*b[i]) % 4 for i, j in ((0, 1), (0, 2), (1, 2))]
        v = min((0 if m % 2 else (1 if m == 2 else 2)) for m in minors)
        if v == 0: c0 += 1
        elif v == 1: c1 += 1
    return Fr(c0, tot), Fr(c1, tot)
uni0, uni1 = Fr(21, 32), Fr(21, 32)*(Fr(1, 8)+Fr(1, 4))
# uniform check
u0 = u1 = 0
for N in itertools.product(range(4), repeat=6):
    a = (N[0], N[1], N[2]); b = (N[3], N[4], N[5])
    minors = [(a[i]*b[j]-a[j]*b[i]) % 4 for i, j in ((0, 1), (0, 2), (1, 2))]
    v = min((0 if m % 2 else (1 if m == 2 else 2)) for m in minors)
    u0 += v == 0; u1 += v == 1
assert Fr(u0, 4096) == uni0 and Fr(u1, 4096) == uni1, (Fr(u0, 4096), Fr(u1, 4096))
print("uniform model: Pr(r_N=0) = %s, Pr(r_N=1) = %s" % (uni0, uni1))
print("observed (primes <= 1e8, 5761427): dp6 = %+.6f +- 0.000035, dp7 = %+.6f +- 0.000019" % (0.00708436-57/8192, 0.00193719-135/65536))
results = {}
for lam, S in sorted(hyp):
    for mu in itertools.product((0, 1), repeat=6):
        l4 = tuple((lam[i]+2*mu[i]) % 4 for i in range(6))
        p0, p1 = rN_probs(l4)
        results.setdefault((lam, (p0, p1)), []).append(mu)
    print("hyperplane lambda =", lam)
for (lam, (p0, p1)), mus in sorted(results.items()):
    print(" lam=%s: Pr(r_N=0)=%s Pr(r_N=1)=%s -> dp6 = %+.6f, dp7 = %+.6f   (mod-4 lifts: %d of 64)" % (lam, p0, p1, float((p0-uni0)/256), float((p1-uni1)/256), len(mus)))
print("PASS")
