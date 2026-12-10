"""Exact finite-field sign concentration checks for the fixed Galois-orbit theorem."""
from itertools import product
from collections import Counter
from math import comb
from fractions import Fraction
for q,k in [(7,4),(11,4),(7,6)]:
    signs=list(product((-1,1),repeat=k))
    maximum=cases=0
    for a in product(range(1,q),repeat=k):
        hist=Counter(sum(x*y for x,y in zip(a,s))%q for s in signs)
        z=max(hist.values())
        assert z<=comb(k,k//2)
        maximum=max(maximum,z)
        cases+=1
    print(q,k,cases,maximum,comb(k,k//2),'PASS')
for k in [10,20,50,100,200,1000]:
    print(k,float(Fraction(comb(k,k//2),2**k)))
