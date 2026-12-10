"""Exact Fourier and CRT checks for growing constant-positive twists."""
from itertools import product
from fractions import Fraction
from math import prod
from sympy import primerange, totient

qs=[int(q) for q in primerange(5,100) if q%12==5]
assert qs[:6]==[5,17,29,41,53,89]
cases=0
for r in range(1,9):
    subs=list(product((0,1),repeat=r))
    coeff={S:Fraction(int(not any(S)))-Fraction(1,2**r) for S in subs}
    assert sum(coeff.values())==0
    assert sum(map(abs,coeff.values()))==2-Fraction(2,2**r)
    for signs in product((-1,1),repeat=r):
        allplus=prod((1+s)//2 for s in signs)
        val=sum(c*prod(signs[i]**S[i] for i in range(r)) for S,c in coeff.items())
        assert val==1-allplus
        cases+=1
print('Fourier assignments',cases,'PASS')
for r in range(1,5):
    Q=prod(qs[:r])
    sq={q:{a*a%q for a in range(1,q)} for q in qs[:r]}
    n=sum(all(a%q in sq[q] for q in qs[:r]) for a in range(Q))
    assert n*2**r==int(totient(Q))
    print('CRT r,Q,classes',r,Q,n,'PASS')
for S in product((0,1),repeat=6):
    d=prod(q**a for q,a in zip(qs,S))
    assert d%4==1 and d%3==(-1)**sum(S)%3
print('64 twist product residue checks PASS')
