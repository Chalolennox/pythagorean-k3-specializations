"""Compare the exact conditional generating function G(z)=N(z)/((4-z)(8-z)) (level-64 Smith table, owner-certified orders |Gamma_5|=2^18,|Gamma_6|=2^23)
with the 5,761,427-prime empirical 2-adic index tally.  Also checks the closed form: p_r = A/4^r + B/8^r for r >= 12 and G(1)=1.
usage: python3 pr92_exact_gf_compare.py part0.txt part1.txt"""
import sys, math
from fractions import Fraction as Fr
N = [Fr(0), Fr(20), Fr(-3,2), Fr(23,8), Fr(-7,8), Fr(15,32), Fr(9,256), Fr(-3,512), Fr(17,8192), Fr(-3,16384), Fr(17,262144), Fr(-3,524288), Fr(1,524288)]
NM = 40
# 1/((4-z)(8-z)) = sum c_k z^k, c_k = (1/4)(1/32)... use partial fractions: 1/((4-z)(8-z)) = (1/4)(1/(4-z) - 1/(8-z))
c = [Fr(1,4)*(Fr(1,4**(k+1)) - Fr(1,8**(k+1))) for k in range(NM+1)]
p = [sum(N[j]*c[k-j] for j in range(len(N)) if 0 <= k-j) for k in range(NM+1)]
print("G coefficients r=0..12:", [str(x) for x in p[:13]])
print("G(1) =", sum(N)/ (3*7))
assert sum(N) == 21
# tail: p_r = A/4^r + B/8^r for r>=12 ?
# solve from r=12,13
A_ = None
r0 = 12
# p_r*4^r = A + B/2^r
x0, x1 = p[r0]*4**r0, p[r0+1]*4**(r0+1)
B = (x0-x1)/(Fr(1,2**r0)-Fr(1,2**(r0+1))); A = x0 - B/2**r0
print("tail A, B:", A, B, " check r=14..20:", all(p[r]*4**r == A + B/2**r for r in range(r0, 25)))
print("tail p_r*4^r -> A =", float(A), " B =", float(B))
hist = {}; tot = 0
for fn in sys.argv[1:]:
    for line in open(fn):
        t = line.split()
        if t[0] == 'total': tot += int(t[1])
        elif t[0] == 'r': hist[int(t[1])] = hist.get(int(t[1]), 0) + int(t[2])
print("primes tallied:", tot)
print(" r   empirical     exact G       z")
chi = 0.0; df = 0
for r in range(1, 16):
    o = hist.get(r, 0)/tot; m = float(p[r])
    z = (o-m)/math.sqrt(m*(1-m)/tot)
    ok = m*tot > 5
    if r >= 1 and ok: chi += z*z; df += 1
    print("%2d  %.8f  %.8f  %+6.2f   (count %d, expected %.1f)" % (r, o, m, z, hist.get(r, 0), m*tot))
print("sum z^2 over r=1..15 with expected>5: %.1f on %d cells" % (chi, df))
# tail >=16
ot = sum(v for r, v in hist.items() if r >= 16)/tot; mt = float(sum(p[16:]))
print("tail r>=16: empirical %.3e  exact %.3e" % (ot, mt))
