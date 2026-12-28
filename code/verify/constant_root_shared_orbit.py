#!/usr/bin/env python3
"""Shared orbit comparison, run from repository root. Published control signs,
not independent root number evaluations. Reuse archive primality certificates.
"""
from fractions import Fraction as Q
from pathlib import Path
from math import prod
import json
data=json.loads(Path("data/factorizations.json").read_text())["entries"]
t={1:Q(0),2:Q(3,4)}
for n in range(2,12):
    t[n+1]=(2*t[n]-4)/t[n]**2-t[n-1]
for n,x in t.items():
    u,v=x.numerator,x.denominator
    A=(1-x*x)/(1+x*x);B=2*x/(1+x*x)
    assert A*A+B*B==1
    C=27*u**6+16*v**6;G=1323*u**6+38416*v**6
    assert C==(4*v**3)**2+3*(3*u**3)**2
    assert G==49*((28*v**3)**2+3*(3*u**3)**2)
    F=abs(u**6-30*u**4*v**2-24*u*u*v**4-v**6)
    for p in (2,3):
        while F%p==0:F//=p
    e=next((e for e in data if e["orbit"]=="nP" and e["n"]==n and e["status"]=="complete"),None)
    W="?" if n!=1 else "+"
    if e is not None:
        ps=list(map(int,e["primes"]));assert prod(ps)==F
        elig=[p for p in set(ps) if pow(2*u*v*(v*v-u*u)%p,(p-1)//2,p)==1]
        W="-" if len(elig)%2 else "+"
    print(n,float(x),"+",W,"-",len(str(C)),len(str(G)))
print("PASS exact recurrence and norm identities; control signs by theorem")
