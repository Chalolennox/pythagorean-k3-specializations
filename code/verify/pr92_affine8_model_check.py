"""Independent derivation of the level-8 comparison model G*(z) (owner note KUMMER_AFFINE8_LIFTING_MODEL_REPLAY).
Model: Gamma contains the full principal affine kernel at level 8 (UNPROVED at level 8; proved only at 64/1024),
so given the level-8 class the lift is additive Haar on Mat_{2x3}(Z_2).  Resolved strata (v<3) have r = u+v exactly;
unresolved strata are lifted by Smith reduction:
  (0,3): r = 3 + k,  Pr(k) = 3/4^(k+1)
  (2,3): r = 5 + k,  same k law
  (3,3): M = 8N, r = 6 + r_N, r_N ~ additive Haar 2x3 law  (1-1/8)(1-1/4)/((1-z/8)(1-z/4)).
Uses the level-8 Smith counts of code/verify/kummer_affine8_replay.py (recomputed here from its generators)."""
import sys
from fractions import Fraction as Fr
from collections import Counter
sys.path.insert(0, 'code/verify')
import importlib.util
spec = importlib.util.spec_from_file_location('replay', 'code/verify/kummer_affine8_replay.py')
src = open('code/verify/kummer_affine8_replay.py').read().split('for j in range(1,9)')[0]
ns = {}; exec(src, ns)
G, closure, smith = ns['G'], ns['closure'], ns['smith']
H = closure(G, 8)
C = Counter(smith(a, 8)[:2] for a in H)
assert sum(C.values()) == 256
NMAX = 40
def series_geom(shift, w):   # w * z^shift * (3/4) sum_k z^k/4^k
    s = [Fr(0)]*(NMAX+1)
    for k in range(NMAX+1-shift): s[shift+k] += w*Fr(3, 4)/Fr(4)**k
    return s
def series_add(w, shift):    # w * z^shift * (7/8)(3/4)/((1-z/8)(1-z/4))
    s = [Fr(0)]*(NMAX+1)
    for k in range(NMAX+1-shift):
        c = sum(Fr(1, 8)**i*Fr(1, 4)**(k-i) for i in range(k+1))*Fr(21, 32)
        s[shift+k] += w*c
    return s
p = [Fr(0)]*(NMAX+1)
for (u, v), n in C.items():
    w = Fr(n, 256)
    if v < 3: p[u+v] += w
    elif (u, v) == (0, 3): p = [a+b for a, b in zip(p, series_geom(3, w))]
    elif (u, v) == (2, 3): p = [a+b for a, b in zip(p, series_geom(5, w))]
    elif (u, v) == (3, 3): p = [a+b for a, b in zip(p, series_add(w, 6))]
    else: raise SystemExit("unexpected stratum %s" % ((u, v),))
assert sum(p) <= 1 and 1 - sum(p) < Fr(1, 4)**30
# owner's closed form
def series_of_rational(num, den, n):   # num, den polynomials (coeff lists, low->high)
    out = []; rem = num[:] + [Fr(0)]*(n+1)
    for i in range(n+1):
        c = rem[i]/den[0]; out.append(c)
        for j, d in enumerate(den):
            if i+j <= n: rem[i+j] -= c*d
    return out
num = [Fr(x) for x in (0, 640, -48, 92, -28, 15, 1)]
den_poly = [Fr(x) for x in (32, -12, 1)]          # 32(4-z)(8-z) = 32(32-12z+z^2)=1024-384z+32z^2 ; use scaled
den = [Fr(1024), Fr(-384), Fr(32)]
ser = series_of_rational(num, den, NMAX)
assert ser == p, [(i, ser[i], p[i]) for i in range(NMAX+1) if ser[i] != p[i]][:3]
print("closed form G*(z) = (z^6+15z^5-28z^4+92z^3-48z^2+640z)/(32(4-z)(8-z)) matches the model series to z^%d" % NMAX)
print("coefficients r=0..8:", [str(x) for x in p[:9]])
for r in range(7, NMAX+1): assert 32*p[r] - 12*p[r-1] + p[r-2] == 0
print("recurrence 32p_r-12p_(r-1)+p_(r-2)=0 holds for 7<=r<=%d (fails at r=6: %s)" % (NMAX, 32*p[6]-12*p[5]+p[4]))
for r in range(5, NMAX+1): assert p[r] == Fr(39, 4**r) - Fr(672, 8**r), r
print("p_r = 39/4^r - 672/8^r for r>=5: ok;  (39/4^(r+1) - 21/8^(r-1)) at r=5 is", Fr(39, 4**6)-Fr(21, 8**4), "vs p5 =", p[5])
G1 = sum(ser); print("G*(1) =", float(G1), " sum_r p_r =", float(sum(p)))
print("model mean E[2^r] = G*(2) =", float(sum(x*2**i for i, x in enumerate(p[:NMAX+1]))))
print("PASS")
