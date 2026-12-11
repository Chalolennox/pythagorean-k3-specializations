"""Exact rational replay of the critical-scale comparison and rough factorization.
These tests verify finite algebra only, not prime distribution or GRH.
"""
from fractions import Fraction as F
checks=0
for a in range(4):
    for b in range(a,6):
        for h in range(b+1):
            w=[2**(j+min(j,a)) if j<=h else 0 for j in range(b+1)]
            for t in [F(1,2),F(2,3),F(9,10),F(99,100)]:
                def f(v):
                    return sum(w[j]*(1-v)*v**j for j in range(b))+w[b]*v**b
                assert f(t)<=t**(-b)*f(t*t)
                assert w[b]<=t**(-2*b)*f(t*t)
                for j in range(b):
                    assert (1-t)*t**j <= t**(-b)*(1-t*t)*t**(2*j)
                checks+=1
assert checks==296
print('finite local real comparison:',checks,'PASS')
checks=0
for s in [1,2,4,6,12,18]:
    for b in [s*5,s*25,s*5*7]:
        ds=[d for d in range(1,b+1) if b%d==0]
        for q in range(b):
            ts={2:F(1,2),3:F(2,3),5:F(3,4),7:F(4,5)}
            def prime_factors(n):
                return [l for l in ts if n%l==0]
            def term(e):
                x=F(e if q%e==0 else 0); n=e
                for l,t in ts.items():
                    while n%l==0: x*=t;n//=l
                for l in prime_factors(b//e): x*=1-ts[l]
                return x
            x=sum(term(e) for e in ds if s%e==0)
            y=F(1)
            for l in prime_factors(b//s):y*=1-ts[l]
            fs=F(0)
            for e in ds:
                if s%e:continue
                v=F(e if q%e==0 else 0); n=e
                for l,t in ts.items():
                    while n%l==0:v*=t;n//=l
                for l in prime_factors(s//e):v*=1-ts[l]
                fs+=v
            assert x==fs*y
            checks+=1
assert checks==2795
print('rough small-support factorization:',checks,'PASS')
