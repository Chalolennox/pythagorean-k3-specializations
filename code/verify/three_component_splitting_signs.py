#!/usr/bin/env python3
"""Three canonical splitting-type signs from archived factorizations.
Run from repository root. Exact rational arithmetic; reuse archived primality certificates.
"""
import json
from fractions import Fraction as Q
from math import prod
from pathlib import Path
t={1:Q(0),2:Q(3,4)}
for n in range(2,12):
    t[n+1]=(2*t[n]-4)/t[n]**2-t[n-1]
def leg(a,p):
    x=pow(a%p,(p-1)//2,p)
    assert x in (0,1,p-1)
    return -1 if x==p-1 else x
expected={2:"-++",3:"++-",4:"-++",5:"++-",6:"--+",7:"--+",8:"-++",9:"+++",12:"++-"}
for e in json.loads(Path("data/factorizations.json").read_text())["entries"]:
    if e["orbit"]!="nP" or e["status"]!="complete":continue
    n=e["n"];u,v=t[n].numerator,t[n].denominator
    F=u**6-30*u**4*v**2-24*u*u*v**4-v**6
    N=abs(F)
    for q in (2,3):
        while N%q==0:N//=q
    ps=list(map(int,e["primes"]))
    assert prod(ps)==N
    groups=[[],[],[]]
    for p in set(ps):
        if p==23:continue
        a=u*pow(v,-1,p)%p
        assert (a**6-30*a**4-24*a*a-1)%p==0
        if leg(2*a*(1-a*a),p)!=1:continue
        d=leg(69,p)
        if d==-1:k=0
        else:
            assert d==1
            h=leg(30-a*a+2*pow(a,-1,p),p)
            assert h in (-1,1)
            k=1 if h==-1 else 2
        groups[k].append(p)
    signs=[(-1)**len(g) for g in groups]
    row="".join("+" if s==1 else "-" for s in signs)
    assert row==expected[n]
    print(n,row,prod(signs),groups)
print("PASS nine archived rows")
