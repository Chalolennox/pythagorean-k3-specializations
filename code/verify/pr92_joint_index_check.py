"""Spot checks of notes/KUMMER_JOINT_INDEX_MOMENTS_2026-12-01.md (owner, 9c63f18).
A: additive Haar 2x4 matrices over Z_q: E R_q^r = (1-q^-4)(1-q^-3)/((1-q^(r-4))(1-q^(r-3))) (Monte Carlo, q = 3, 5, r = 1/2, 1, 2).
B: joint majorant: C_q = #{lambda != 0 : lambda g = lambda, lambda a = lambda b = 0} = q^-2 sum_{u,v} Theta_uv pointwise; E C_q = q^-2; L(F_q) = q+1 (exhaustive q = 3, 5).
C: the exponent bookkeeping (symbolic, exact fractions): M_s << X^((1+s)/(2+eta)) and rank-three X^(2(1+s)/5)."""
import random, math, itertools, cmath
from fractions import Fraction as Fr
random.seed(11)
def val(x, q):
    v = 0
    if x == 0: return 99
    while x % q == 0: x //= q; v += 1
    return v
def R2x4(q, K=9):
    Q = q**K; cols = [(random.randrange(Q), random.randrange(Q)) for _ in range(4)]
    return q ** min(val(a*d - b*c, q) for (a, b), (c, d) in itertools.combinations(cols, 2))
for q, T in ((3, 400000), (5, 200000)):
    xs = [R2x4(q) for _ in range(T)]
    for r in (0.5, 1, 2):
        mc = sum(x**r for x in xs) / T; ex = (1 - q**-4) * (1 - q**-3) / ((1 - q**(r-4)) * (1 - q**(r-3)))
        sd = math.sqrt(sum((x**r - mc)**2 for x in xs) / T / T)
        print("A: q=%d r=%.1f  Monte Carlo %.5f +- %.5f   formula %.5f" % (q, r, mc, sd, ex))
def glt(q): return [(a, b, c, d) for a in range(q) for b in range(q) for c in range(q) for d in range(q) if (a*d-b*c) % q]
for q in (3, 5):
    w = [cmath.exp(2j*math.pi*t/q) for t in range(q)]; vecs = [(x, y) for x in range(q) for y in range(q)]; nz = [v for v in vecs if v != (0, 0)]
    tot = 0; dev = 0.0; n = 0; Lacc = 0
    for g in glt(q):
        fixed = [l for l in nz if ((l[0]*g[0]+l[1]*g[2]) % q, (l[0]*g[1]+l[1]*g[3]) % q) == l]
        for a in vecs:
            for b in vecs:
                C = sum(1 for l in fixed if (l[0]*a[0]+l[1]*a[1]) % q == 0 and (l[0]*b[0]+l[1]*b[1]) % q == 0)
                C2 = sum(sum(w[(l[0]*(u*a[0]+v*b[0]) + l[1]*(u*a[1]+v*b[1])) % q] for l in fixed) for u in range(q) for v in range(q)) / q**2
                dev = max(dev, abs(C - C2)); tot += C; n += 1
    print("B: q=%d  max |C_q - q^-2 sum Theta_uv| = %.1e ; E C_q = %.6f (q^-2 = %.6f) ; E F_q = %.6f (1/(q^2 (q-1)) = %.6f);  value of C_q at the identity = %d = degree, so L(F_q) = (q^2-1)/(q-1) = %d = q+1" % (q, dev, tot / n, 1/q**2, tot / n / (q-1), 1/(q*q*(q-1)), q*q-1, q+1))
def theta(s, eta): return (1 + s) / (2 + eta)
for eta in (Fr(1,2), Fr(1)):
    s0 = 1 / (1 + eta); print("C: eta=%s: (1+s)/(2+eta) < s  iff  s > %s  (check s=%s: %s)" % (eta, s0, s0 + Fr(1,10), theta(s0 + Fr(1,10), eta) < s0 + Fr(1,10)))
print("C: rank three: exponent 2(1+s)/5 < s iff s > 2/3 ; at s = 3/4:", Fr(2*(1+Fr(3,4)), 5), "<", Fr(3,4), Fr(2*(1+Fr(3,4)), 5) < Fr(3,4), "; at s = 1/2:", Fr(2*(1+Fr(1,2)), 5), ">=", Fr(1,2))
