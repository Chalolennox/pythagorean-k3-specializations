"""G** = G* with the (3,3)-stratum (mass 1/256) corrected to the digit-0 hyperplane tr(A) = 0 mod 2 (Lambda_3 = {A11 + A22 = 0}); deeper digits
of that stratum and all other strata as in G*.  Hyperplane rank profile of N mod 2: rank 2: 22/32, rank 1: 9/32, rank 0: 1/32.
rank 2 -> r_N = 0;  rank 1 -> r_N = 1 + m, Pr(m) = 3/4^(m+1);  rank 0 -> N = 2N', r_N = 2 + r_N', N' additive Haar.
DESCRIPTIVE: compares with the 5,761,427-prime tally (all odd primes 101 <= p <= 1e8)."""
import sys, math
from fractions import Fraction as Fr
NM = 40
def geom(sh, w):  return [w*Fr(3, 4**(k-sh+1)) if k >= sh else Fr(0) for k in range(NM+1)]
def addh(sh, w):
    out = [Fr(0)]*(NM+1)
    for k in range(sh, NM+1): out[k] = w*Fr(21, 32)*sum(Fr(1, 8)**i*Fr(1, 4)**(k-sh-i) for i in range(k-sh+1))
    return out
def star():
    p = [Fr(0)]*(NM+1)
    def add(v):
        for i in range(NM+1): p[i] += v[i]
    for (u, v, n) in ((0,1,160),(0,2,16),(1,1,32),(1,2,24),(2,2,2)):
        p[u+v] += Fr(n, 256)
    add(geom(3, Fr(16, 256))); add(geom(5, Fr(5, 256))); add(addh(6, Fr(1, 256)))
    return p
def starstar():
    p = star(); w = Fr(1, 256)
    for v, s in ((addh(6, w), -1),):
        for i in range(NM+1): p[i] += s*v[i]          # remove uniform (3,3) stratum
    def add(v):
        for i in range(NM+1): p[i] += v[i]
    r2 = [Fr(0)]*(NM+1); r2[6] = w*Fr(22, 32); add(r2)
    add(geom(7, w*Fr(9, 32)))
    add(addh(8, w*Fr(1, 32)))
    return p
a, b = star(), starstar()
assert abs(float(sum(b))-1) < 1e-12
hist = {}; tot = 0
for fn in sys.argv[1:]:
    for line in open(fn):
        t = line.split()
        if t[0] == 'total': tot += int(t[1])
        elif t[0] == 'r': hist[int(t[1])] = hist.get(int(t[1]), 0)+int(t[2])
print("G** coefficients r=0..9:", [str(x) for x in b[:10]])
num = [Fr(0)]*(NM+1)
print(" r   empirical    G*          z(G*)    G**         z(G**)")
chi_a = chi_b = 0.0
for r in range(1, 15):
    o = hist.get(r, 0)/tot
    za = (o-float(a[r]))/math.sqrt(float(a[r])*(1-float(a[r]))/tot); zb = (o-float(b[r]))/math.sqrt(float(b[r])*(1-float(b[r]))/tot)
    if r >= 3 and float(b[r])*tot > 5: chi_a += za*za; chi_b += zb*zb
    print("%2d  %.8f  %.8f  %+6.2f   %.8f  %+6.2f" % (r, o, float(a[r]), za, float(b[r]), zb))
print("sum of z^2 over 3<=r<=14 (expected counts > 5):  G*: %.1f   G**: %.1f" % (chi_a, chi_b))
