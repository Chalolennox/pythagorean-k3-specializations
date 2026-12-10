"""Finite exact checks for shifted-trace and randomized rough-value sieve.
Run: python code/verify/neutrality_semiprime_trace_rough_sieve.py
No arithmetic prime scan or numerical zero computation.
"""
from fractions import Fraction as F
from itertools import product, combinations
from math import prod
for q in (3,5,7,11,13,17):
    count=total=0
    for a,b,c,d in product(range(q),repeat=4):
        if (a*d-b*c)%q:
            total+=1
            count+=(a+d)%q==2
    delta=F(count,total)
    assert delta==F(q*q-q-1,(q-1)**2*(q+1))
    assert delta/(1-delta)>=F(1,q)
    print(q,count,total,delta,'PASS')
qs=(3,5,7,11,13,17)
for theta in (F(1,5),F(1,2),F(3,4)):
    expected=F(0)
    for bits in product((0,1),repeat=len(qs)):
        S=[q for q,b in zip(qs,bits) if b]
        probability=theta**len(S)*(1-theta)**(len(qs)-len(S))
        expected+=probability*prod(F(q,q+1) for q in S)
    assert expected==prod(1-theta/F(q+1) for q in qs)
    for k in range(len(qs)+1):
        forbidden=set(qs[:k]); mass=F(0)
        for bits in product((0,1),repeat=len(qs)):
            S={q for q,b in zip(qs,bits) if b}
            if not S&forbidden:
                mass+=theta**len(S)*(1-theta)**(len(qs)-len(S))
        assert mass==(1-theta)**k
    print('thinning',theta,expected,'PASS')
for S in [qs,qs[::2],qs[1::2]]:
    mass=prod(1+F(1,q) for q in S)
    moment=sum(F(1,q+1) for q in S)
    k=max(1,(2*moment).__ceil__())
    trunc=sum(prod(F(1,q) for q in U) for j in range(min(k,len(S))+1)
              for U in combinations(S,j))
    assert trunc>=mass/2
    print('truncation',S,k,mass,trunc,'PASS')
