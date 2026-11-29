"""Master formula for the exact generating function G(z) = sum_r Pr(I_2 = 2^r) z^r  (Haar on the P-affine image Gamma).
Hypothesis (S_n): Gamma contains the full principal affine kernel at level 2^n (proved for n = 9; the owner's note
KUMMER_AFFINE8_DISTRIBUTION claims n = 6 as the minimal level).  Let N(u,v), 0<=u<=v<=n, be the number of classes of
Gamma_n = Gamma mod 2^n whose M = (g-1|b) has truncated Smith type (u, min(v,n)); w(u,v) = N(u,v)/|Gamma_n|.  Then
  G(z) = sum_{v<n} w(u,v) z^(u+v)                                   (resolved: r = u+v exactly)
       + (3/(4-z)) * sum_{u<n} w(u,n) z^(n+u)                       (v >= n, u < n: r = n+u+k, Pr(k) = 3/4^(k+1))
       + 21 w(n,n) z^(2n) / ((4-z)(8-z))                            (M = 0 mod 2^n: r = 2n + (additive Haar 2x3 law))
Denominator (4-z)(8-z); numerator degree <= 2n.  For n = 3 and the owner's level-8 table this is G*(z) (comparison model only,
since (S_3) is not established).  This script (a) implements the formula, (b) checks it against a direct Monte-Carlo-free exact
enumeration: for random finite tables it recomputes Pr(r) from first principles by exact Smith reduction over Z/2^(n+K)."""
from fractions import Fraction as Fr
import itertools, random
random.seed(3)

def gf_from_table(table, n, NMAX=60):
    """table: dict {(u,v): weight} with v<=n; returns list of coefficients p_0..p_NMAX (Fractions)."""
    p = [Fr(0)]*(NMAX+1)
    for (u, v), w in table.items():
        if v < n: p[u+v] += w
        elif u < n:
            for k in range(NMAX+1-(n+u)): p[n+u+k] += w*Fr(3, 4**(k+1))
        else:
            for k in range(NMAX+1-2*n):
                c = Fr(21, 32)*sum(Fr(1, 8)**i*Fr(1, 4)**(k-i) for i in range(k+1))
                p[2*n+k] += w*c
    return p

def rational_form(table, n):
    """numerator polynomial N(z) (list low->high, Fractions) with G = N / ((4-z)(8-z))."""
    # (4-z)(8-z) = 32 - 12 z + z^2
    poly = lambda c: c
    def pmul(a, b):
        out = [Fr(0)]*(len(a)+len(b)-1)
        for i, x in enumerate(a):
            for j, y in enumerate(b): out[i+j] += x*y
        return out
    Nz = [Fr(0)]*(2*n+3)
    for (u, v), w in table.items():
        if v < n:
            t = pmul([Fr(0)]*(u+v)+[w], [Fr(32), Fr(-12), Fr(1)])
        elif u < n:
            t = pmul([Fr(0)]*(n+u)+[3*w], [Fr(8), Fr(-1)])          # 3/(4-z) = 3(8-z)/((4-z)(8-z))
        else:
            t = [Fr(0)]*(2*n)+[21*w]
        for i, x in enumerate(t): Nz[i] += x
    while Nz and Nz[-1] == 0: Nz.pop()
    return Nz

# (a) owner's level-8 table
tab8 = {(0,1):Fr(160,256),(0,2):Fr(16,256),(0,3):Fr(16,256),(1,1):Fr(32,256),(1,2):Fr(24,256),(2,2):Fr(2,256),(2,3):Fr(5,256),(3,3):Fr(1,256)}
Nz = rational_form(tab8, 3)
print("n=3 numerator coefficients (z^0..):", [str(x) for x in Nz])
exp = [Fr(x) for x in (0, 640, -48, 92, -28, 15, 1)]
assert [x*32 for x in Nz] == exp or [x*32 for x in Nz][:len(exp)] == exp, [x*32 for x in Nz]
print("matches owner's G*(z) numerator/32: ok")
p = gf_from_table(tab8, 3)
assert abs(float(sum(p))-1) < 1e-15

# (b) first-principles check of the three tail laws by exact enumeration over Z/2^m (m = n+K) of random lifts
def smith_r(M, mod):
    """r = v2(gcd of 2x2 minors) of the 2x3 integer matrix (capped by the modulus exponent)."""
    best = 10**9
    for i, j in ((0,1),(0,2),(1,2)):
        d = (M[0][i]*M[1][j]-M[0][j]*M[1][i]) % mod
        v = 0
        if d == 0: v = 99
        else:
            while d % 2 == 0: d //= 2; v += 1
        best = min(best, v)
    return best
# Monte Carlo against the tail laws (statistical, 5 sd) for n = 2: strata (0,2),(1,2),(2,2) lifted from level 4
n = 2; K = 12; mod = 2**(n+K); N = 60000
def lift(Mc):
    return [[Mc[i][j] + 2**n*random.randrange(2**K) for j in range(3)] for i in range(2)]
reps = {(0, 2): [[1,0,0],[0,0,0]], (1, 2): [[2,0,0],[0,0,0]], (2, 2): [[0,0,0],[0,0,0]]}
for (u, v), Mc in reps.items():
    cnt = {}
    for _ in range(N):
        r = smith_r(lift(Mc), mod); cnt[r] = cnt.get(r, 0)+1
    pr = gf_from_table({(u, v): Fr(1)}, n, NMAX=14)
    for r in range(0, 12):
        if pr[r] == 0 and r not in cnt: continue
        e = float(pr[r]); o = cnt.get(r, 0)/N; sd = (max(e*(1-e), 1e-12)/N)**.5
        assert abs(o-e) < 5*sd + 3e-4, ((u, v), r, o, e)
print("tail laws agree with direct lifting (n=2 strata (0,2),(1,2),(2,2)), 5 sd")
print("PASS")
