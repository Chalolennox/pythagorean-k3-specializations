"""Compare the empirical law of r = v2(#J(F_p)) - v2(ord_p(P)) (output of pr92_index_two_adic_law.c, parts merged)
with (i) the certified level-8 coefficients p_1 = 5/8, p_2 = 3/16 and (ii) the unrestricted-lifting comparison model G*(z).
Usage: python3 -I pr92_index_law_compare.py run0.txt run1.txt   (descriptive statistics only, not a proof)."""
import sys, math
from fractions import Fraction as Fr
tot = 0; skipped = 0; hist = {}
for fn in sys.argv[1:]:
    for line in open(fn):
        t = line.split()
        if t[0] == 'total': tot += int(t[1]); skipped += int(t[3])
        elif t[0] == 'r': hist[int(t[1])] = hist.get(int(t[1]), 0) + int(t[2])
model = {0:Fr(0),1:Fr(5,8),2:Fr(3,16),3:Fr(9,64),4:Fr(5,256),5:Fr(9,512),6:Fr(57,8192),7:Fr(135,65536),8:Fr(291,524288)}
for r in range(9, 20): model[r] = Fr(39, 4**r) - Fr(672, 8**r)
print("primes tallied", tot, "skipped", skipped)
print(" r   count      empirical    model        z-score   (certified: r=1,2)")
chi = 0.0
for r in range(0, 16):
    c = hist.get(r, 0); e = float(model[r]); o = c/tot; sd = math.sqrt(max(e*(1-e), 1e-18)/tot)
    z = (o-e)/sd if sd > 0 else float('nan')
    print("%2d %9d  %.8f  %.8f  %+7.2f%s" % (r, c, o, e, z, "  *" if r in (1, 2) else ""))
tail = sum(c for r, c in hist.items() if r >= 16)
print("r>=16:", tail, " model tail:", float(sum(model[r] for r in range(16, 60) if r in model)*tot))
print("empirical mean of 2^r (truncated r<=30):", sum(c*2**r for r, c in hist.items() if r <= 30)/tot, "(model G*(2)=5)")
