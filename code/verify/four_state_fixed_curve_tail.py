#!/usr/bin/env python3
"""Exact fixed-curve scan beyond 149. Run from repository root.
Requires SymPy and archived four_state_qrt.py in same directory.
"""
import contextlib,io,runpy
from pathlib import Path
from fractions import Fraction as Q
from math import isqrt
from sympy import primerange
with contextlib.redirect_stdout(io.StringIO()):
    g=runpy.run_path(str(Path(__file__).with_name("four_state_qrt.py")))
mod,chan=g["modq"],g["channel"]
a,b=g["a"],g["b"]
A2,A4,A6=[g[k] for k in ("a2","a4","a6")]
seq=g["seq"];R2=g["pt"](*seq[:2]);P=(Q(0),b*b/2)
def add(U,V,p,a2,a4):
    if U is None:return V
    if V is None:return U
    x,y=U;u,v=V
    if x==u and (y+v)%p==0:return None
    m=((3*x*x+2*a2*x+a4)*pow(2*y,-1,p) if x==u else (v-y)*pow(u-x,-1,p))%p
    w=(m*m-a2-x-u)%p
    return w,(m*(x-w)-y)%p
active=[];skips=[]
for p in map(int,primerange(150,10001)):
    elig={t:j+1 for t in range(p) if (t**6-30*t**4-24*t*t-1)%p==0 and (j:=chan(t,p)) is not None}
    if not elig:continue
    if any(x.denominator%p==0 for x in [a,b,A2,A4,A6,*R2]):
        skips.append(p);continue
    aa,bb,cc=map(lambda x:mod(x,p),[A2,A4,A6]);bp=mod(b,p)
    disc=(aa*aa*bb*bb-4*bb**3-4*aa**3*cc-27*cc*cc+18*aa*bb*cc)%p
    if not disc or not bp:skips.append(p);continue
    pp=(0,mod(P[1],p));rr=tuple(mod(x,p) for x in R2)
    assert (rr[1]**2-rr[0]**3-aa*rr[0]**2-bb*rr[0]-cc)%p==0
    first=add(rr,(0,-pp[1]%p),p,aa,bb);cur=first;hits=[]
    for n in range(1,p+2+2*isqrt(p)+4):
        if cur is not None:
            t=cur[0]*pow(bp,-1,p)%p
            if t in elig:hits.append((n,t,elig[t]))
        cur=add(cur,pp,p,aa,bb)
        if cur==first:break
    else:raise AssertionError(p)
    U=None
    for i in range(1,n+1):
        U=add(U,pp,p,aa,bb)
        assert (U is None)==(i==n)
    for i,t in enumerate(seq,1):
        actual=t.denominator%p!=0 and chan(mod(t,p),p) is not None
        assert actual==any((i-h)%n==0 for h,_,_ in hits)
    if p<=197:print(p,n,elig,hits)
    if hits:active.append((p,n,hits))
assert not skips and len(active)==151
assert active[0]==(197,211,[(24,34,1),(207,34,1)])
print("active first ten",active[:10])
for B,Nwant,firstwant in [(151,0,None),(157,0,None),(163,0,None),(173,0,None),(200,947,24),(300,2581,24),(500,5460,11),(1000,10602,11),(3000,15543,1),(10000,19658,1)]:
    bits=bytearray(100001);A=[(p,r,hs) for p,r,hs in active if p<=B]
    for p,r,hs in A:
        for h,_,_ in hs:
            for k in range(h,100001,r):bits[k]^=1
    first=next((i for i in range(1,100001) if bits[i]),None)
    assert sum(bits)==Nwant and first==firstwant
    print(B,len(A),sum(bits),first)
print("PASS fixed curve, finite cutoff only")
