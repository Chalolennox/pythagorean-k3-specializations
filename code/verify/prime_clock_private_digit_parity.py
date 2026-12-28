#!/usr/bin/env python3
"""Private highest prime-power digits, rigorous finite parity bounds.
Run from repository root. Uses archived hit list (completeness assumed).
Integer outward rounding at scale 10**15; no Monte Carlo.
"""
import json
from pathlib import Path
from math import gcd
from collections import defaultdict
clocks={}
for p,r,h,c in json.loads(Path("notes/data/pr92_clock_hits_B1000000.json").read_text()):
    if c!=1:continue
    rr,hs=clocks.setdefault(p,(r,set()))
    assert rr==r
    hs.update((h%r,(-h)%r))
def factor(n):
    q=2
    while q*q<=n:
        if n%q==0:
            e=0
            while n%q==0:n//=q;e+=1
            yield q,e
        q+=1
    if n>1:yield n,1
SCALE=10**15
expected=[
(3000,24,17,103733164848835,4645290883818,94442583081199,18,38,42),
(10000,74,39,99152067429522,4541364947044,90069337535434,40,103,125),
(30000,218,94,64191898079632,2002330221208,60187237637216,94,283,365),
(100000,642,225,44052038728028,943422835757,42165193056514,226,803,1090),
(300000,1699,570,36699588584260,667141334767,35365305914726,572,2294,2978),
(1000000,5123,1562,30950584568794,477579406123,29995425756548,1562,7086,9150)]
def digits(n):
    # Avoid Python 3.11 decimal conversion limit.
    d=len(str(n//10**(max(0,n.bit_length()*30103//100000-10))))+max(0,n.bit_length()*30103//100000-10)
    assert 10**(d-1)<=n<10**d
    return d
print("B clocks private mu_floor pair_ceil bound_floor forced_prime_powers min_period_digits full_period_digits")
for exp in expected:
    B=exp[0]
    C={p:(r,hs) for p,(r,hs) in clocks.items() if p<=B}
    mx={}
    for p,(r,hs) in C.items():
        for q,e in factor(r):
            if q not in mx or e>mx[q][0]:mx[q]=(e,[p])
            elif e==mx[q][0]:mx[q][1].append(p)
    D={};forced=full=1;nforced=0
    for q,(e,owners) in mx.items():
        full*=q**e
        if len(owners)!=1:continue
        p=owners[0];r,hs=C[p]
        if q>len(hs):forced*=q**e;nforced+=1
        if q>2*len(hs):D[p]=max(q,D.get(p,0))
    selected=sorted(D)
    lo=sum(SCALE*len(C[p][1])//C[p][0] for p in selected)
    hi=0
    for i,p in enumerate(selected):
        r,hs=C[p]
        for p2 in selected[:i]:
            s,ks=C[p2];g=gcd(r,s)
            v=sum((h-k)%g==0 for h in hs for k in ks)
            den=r//g*s
            hi+=(SCALE*v+den-1)//den
    result=(B,len(C),len(D),lo,hi,lo-2*hi,nforced,digits(forced),digits(full))
    assert result==exp,(result,exp)
    print(*result)
print("PASS all six finite phase-space certificates")
