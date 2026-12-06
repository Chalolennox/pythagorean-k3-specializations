#!/usr/bin/env python3
"""Replay exact cutoff toggle using a fresh TSV from parity_cutoff_scan.cpp, bounds 5 618049."""
import sys
from pathlib import Path
from functools import reduce
from operator import xor
from hashlib import sha256
from math import gcd,isqrt,lcm
from functools import lru_cache
from fractions import Fraction
ROWS=[(83,39,12,33,True,1679),(307,163,3,132,True,605),(757,356,72,458,True,124),(1187,611,571,776,True,1039),(1483,761,50,846,True,925),(1619,847,325,356,True,463),(1747,899,229,1383,True,1373),(2131,1031,388,1690,True,1437),(2267,383,59,287,False,557)]
UNITS=[(-1,0,0,0,0,0),(0,0,0,0,0,1),(0,0,0,0,1,-1),(0,0,0,0,1,0),(0,0,0,0,1,1),(0,0,0,1,0,0),(0,1,-1,-1,0,-1),(0,1,-1,-1,1,0),(0,1,0,-1,0,2),(0,1,0,2,0,1),(1,-2,1,0,0,0)]
GAMMA_ROWS=[1172,1027,2005,1031,768,0,0,69]
def add(A,B,p):
    if A is None:return B
    if B is None:return A
    x,y=A;u,v=B
    if x==u:
        if (y+v)%p==0:return None
        s=(3*x*x-4*x+2)*pow(2*y,-1,p)%p
    else:s=(v-y)*pow(u-x,-1,p)%p
    w=(s*s+2-x-u)%p
    return w,(s*(x-w)-y)%p
def mul(n,p):
    A=None;B=(1,1)
    while n:
        if n&1:A=add(A,B,p)
        B=add(B,B,p);n//=2
    return A
def tmod(n,p):
    mod=p*p
    @lru_cache(None)
    def psi(i):
        if i<=4:return (0,1,2,3,-20)[i]%mod
        j=i//2
        if i%2:return (psi(j+2)*psi(j)**3-psi(j-1)*psi(j+1)**3)%mod
        return psi(j)*(psi(j+2)*psi(j-1)**2-psi(j-2)*psi(j+1)**2)*pow(2,-1,mod)%mod
    assert gcd(psi(n),p)==1
    return psi(n-1)*psi(n+1)*pow(psi(n),-2,mod)%mod
def D(t):return t**6-30*t**4-24*t*t-1
def residue_row(t,p):
    z=[1,t,(t*t+2)*pow(3,-1,p)%p,(t**3+2*t)*pow(3,-1,p)%p,(t**4+t*t+7)*pow(9,-1,p)%p,(t**5+t**3+7*t)*pow(9,-1,p)%p]
    v=[sum(a*b for a,b in zip(u,z))%p for u in UNITS];assert all(v)
    return sum((pow(x,(p-1)//2,p)==p-1)<<j for j,x in enumerate(v))
def rank(rows):
    d={}
    for r in rows:
        while r and r.bit_length() in d:r^=d[r.bit_length()]
        if r:d[r.bit_length()]=r
    return len(d)

baseA=40567166395435353024916440067215921597105471583920
baseL=56459133772635660688351390673519289995511328689660
extra=[(467,227,94,217,False,1325),(2063,265,125,464,False,785),(2339,1171,567,1753,False,237),(3083,1549,665,2316,False,1133),(5953,1505,45,4211,False,674)]
qrow=(618049,154201,33320,94057,True,0)
assert reduce(xor,(r[-1] for r in ROWS+extra),0)==0
A,L=baseA,baseL
for p,r,h,t,s,rr in extra+[qrow]:
 assert all(p%d for d in range(2,isqrt(p)+1)) and mul(r,p) is None
 assert (1-mul(h,p)[0])%p==t
 assert D(tmod(h,p))%p==0 and D(tmod(h,p))%(p*p)!=0
 assert residue_row(t,p)==rr and pow(2*t*(1-t*t)%p,(p-1)//2,p)==(1 if s else p-1)
 g=gcd(L,p*r);assert (h-A)%g==0
 m=p*r//g;A=(A+L*((h-A)//g*pow(L//g,-1,m)%m))%(L*m);L*=m
print('on seed',A,'modulus',L)
records=[]
raw=Path(sys.argv[1]).read_bytes()
assert sha256(raw).hexdigest()=="307e13bfd44ad7e4c43564947754e9224e283dbc3178d2333b3cee63a86ad999"
for line in raw.splitlines():
 v=list(map(int,line.split()));p,r,e=v[:3];es=set(v[3:3+e]);js=set(v[4+e:]);assert len(js)==v[3+e];records.append((p,r,es,js))
assert len(records)==5512
q=618049;ell=3761
def hits(n):
 return [(p,r,n%r,n%r in es) for p,r,es,js in records if n%r in es|js]
def valuation(n,p,r):
 for e in range(1,10):
  mod=p**(e+1); k=n%(r*p**e)
  @lru_cache(None)
  def psi(i):
   if i<=4:return (0,1,2,3,-20)[i]%mod
   j=i//2
   if i%2:return (psi(j+2)*psi(j)**3-psi(j-1)*psi(j+1)**3)%mod
   return psi(j)*(psi(j+2)*psi(j-1)**2-psi(j-2)*psi(j+1)**2)*pow(2,-1,mod)%mod
  assert gcd(psi(k),p)==1
  t=psi(k-1)*psi(k+1)*pow(psi(k),-2,mod)%mod
  if D(t)%mod:return e,t%p
 raise ValueError('large valuation')
def profile(n):
 out=[]
 for p,r,h,s in hits(n):
  e,t=valuation(n,p,r)
  assert D(t)%p==0
  out.append((p,t,s,e,residue_row(t,p)))
 return out
on=profile(A);print('ON',on)
assert any(x[0]==q for x in on)
assert not any(x[0]==ell for x in on)
B=baseL
for p,r,es,js in records:
 while r%ell==0:r//=ell
 B=lcm(B,r)
for p,t,s,e,row in on:B=lcm(B,p**e)
assert B%ell!=0
for j in range(1,ell):
 offn=A+B*j
 hh=hits(offn)
 if [(p,s) for p,r,h,s in hh]!=[(p,s) for p,r,h,s in hits(A) if p!=q]:continue
 off=profile(offn)
 if off==[x for x in on if x[0]!=q]:break
else:raise ValueError('no toggle')
print('digit',j,'B bits',B.bit_length(),'B sha256',sha256(B.to_bytes((B.bit_length()+7)//8,'big')).hexdigest())
print('off',off)
print('syndromes',reduce(xor,(r[-1] for r in on if r[3]%2),0),reduce(xor,(r[-1] for r in off if r[3]%2),0))
print('split count',sum(x[2] for x in on),sum(x[2] for x in off))
print('PASS toggle')
C=baseL
for p,r,es,js in records:C=lcm(C,r)
byprime={p:r for p,r,es,js in records}
for p,t,s,e,row in on:C=lcm(C,byprime[p]*p**e)
assert A%baseL==offn%baseL==baseA
assert C%baseL==0 and all(C%r==0 for p,r,es,js in records)
assert all(C%(byprime[p]*p**e)==0 for p,t,s,e,row in on)
assert C==B*ell and j==1
assert all(x[3]==1 for x in on+off)
assert sum(x[2] for x in on)==9 and sum(x[2] for x in off)==8
assert len(on)==15 and len(off)==14
assert reduce(xor,(x[-1] for x in on),0)==reduce(xor,(x[-1] for x in off),0)==0
assert off==[x for x in on if x[0]!=q]
print('common period bits',C.bit_length(),'sha256',sha256(C.to_bytes((C.bit_length()+7)//8,'big')).hexdigest())
print('PASS both infinite cutoff profiles; real arc imposed separately')
