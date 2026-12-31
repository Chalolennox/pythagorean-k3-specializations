"""Direct check of the correction code at 2P. Requires cypari2."""
from cypari2 import Pari
from itertools import product
from math import prod
pari = Pari()
def W(a, b, t):
    return int(pari.ellinit([a*t*t,b*t**3]).ellrootno())

def coords(q):
    z = []
    for p in (23,4241):
        v = 0
        r = q
        while r % p == 0:
            r //= p
            v += 1
        z += [v%2, int(pari(r).kronecker(p) == -1)]
    return tuple(z)

word = []
for z in product((0,1),repeat=4):
    q = prod(k**i for k,i in zip((2185,97,173881,73),z))
    assert coords(q)==z and q%24==1 and q%11!=0
    actual = W(pari(28)/25,-pari(192)/25,q)
    control = W(-9504,365904,97543*q)
    assert control == -1
    bit = int(actual!=control)
    a,b,c,d = z
    assert bit == (1 + (1+a)*b + (1+c)*(1+d))%2
    word.append(bit)
    print(''.join(map(str,z)),q,actual,control,bit)
print('word',''.join(map(str,word)))
# Span of all sixteen translates, in bit-mask notation.
span = {0}
for t in range(16):
    row = sum(word[x^t]<<x for x in range(16))
    span |= {s^row for s in span}
hist = {k:sum(s.bit_count()==k for s in span) for k in range(17)}
print('size',len(span),'weights',{k:v for k,v in hist.items() if v})
assert len(span)==64 and min(s.bit_count() for s in span if s)==6
# Nearest codeword is unique through two errors.
errors = [x for x in range(65536) if x.bit_count()<=2]
assert len({s^e for s in span for e in errors}) == len(span)*len(errors)
print('disjoint radius-two balls:',len(span)*len(errors),'received words')
