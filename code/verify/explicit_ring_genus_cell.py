#!/usr/bin/env python3
"""Exact finite witness for a saturated ring-genus cell (Python stdlib).
Uses the previously certified K integral basis, S-unit basis and fixed gamma
Hilbert rows of ring_norm_lifting.py. No orbit integer factorization.
"""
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
# n divisible by 60 ensures nP is in the formal kernel at 3 and 23,
# and x(nP) has v_2 <= -4 since x(4P)=961/400.
assert mul(3,3) is None and mul(10,23) is None
P=(Fraction(1),Fraction(1))
def addQ(A,B):
    if A is None:return B
    if B is None:return A
    x,y=A;u,v=B
    if x==u and y==-v:return None
    s=(3*x*x-4*x+2)/(2*y) if A==B else (v-y)/(u-x)
    w=s*s+2-x-u;return w,s*(x-w)-y
Q=None
for _ in range(4):Q=addQ(Q,P)
assert Q[0]==Fraction(961,400)
A,L=0,60
for p,r,h,t,s,rr in ROWS:
    assert p>23 and all(p%d for d in range(2,isqrt(p)+1))
    assert mul(r,p) is None
    pt=mul(h,p);assert pt is not None and pt[1]!=0 and (1-pt[0])%p==t
    tt=tmod(h,p)
    assert tt%p==t and D(tt)%p==0 and D(tt)%(p*p)!=0
    assert pow(2*t*(1-t*t)%p,(p-1)//2,p)==(1 if s else p-1)
    assert residue_row(t,p)==rr
    g=gcd(L,p*r);assert (h-A)%g==0
    q=p*r//g;A=(A+L*((h-A)//g*pow(L//g,-1,q)%q))%(L*q);L*=q
    print('PASS',p,r,h,t,'split',s,'row',rr)
assert A==40567166395435353024916440067215921597105471583920
assert L==56459133772635660688351390673519289995511328689660
assert A%60==L%60==0
assert all((A-h)%(p*r)==0 and L%(p*r)==0 for p,r,h,*_ in ROWS)
sp=[rr for p,r,h,t,s,rr in ROWS if s];allrows=[r[-1] for r in ROWS]
assert len(sp)==8 and len(allrows)==9 and len(set(r[0] for r in ROWS))==9
assert rank(sp)==8 and rank(allrows)==9 and rank(allrows+GAMMA_ROWS)==11
print('CRT residue',A);print('CRT modulus',L)
print('Ranks split, all, all+gamma',rank(sp),rank(allrows),rank(allrows+GAMMA_ROWS))
print('PASS explicit saturated ring-genus cell certificate')
