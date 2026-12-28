#!/usr/bin/env python3
"""Replay exact 32 inert odd-valuation CRT certificate, Python 3 stdlib only.
The arithmetic certificate plus the established class-group/genus bounds
implies delta >= 6 on this infinite original-branch progression.
"""
from math import gcd, isqrt
from functools import lru_cache
ROWS = [(307,163,23),(467,227,94),(541,288,8),(631,338,6),(1283,635,312),(1483,761,221),(1493,748,276),(1747,899,147),(1811,313,77),(2131,1031,13),(2179,1075,702),(2267,383,59),(2339,1171,567),(2851,1451,5),(2999,1482,968),(3011,1491,182),(3083,1549,665),(3491,1735,1322),(3907,661,132),(4003,2003,995),(4987,2529,1034),(5227,2633,393),(5519,677,85),(5779,2903,642),(6011,3033,2069),(6203,3153,2657),(6421,3244,184),(6841,1723,339),(6871,3450,1502),(6907,1151,138),(7499,3833,1344),(8147,4087,292)]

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

a,L=0,1
assert len(ROWS)==len(set(p for p,_,_ in ROWS))==32
for p,r,h in ROWS:
    assert p>23 and all(p%d for d in range(2,isqrt(p)+1))
    assert mul(r,p) is None
    A=mul(h,p);assert A is not None and A[1]!=0
    t=tmod(h,p)
    assert t%p==(1-A[0])%p
    assert D(t)%p==0 and D(t)%(p*p)!=0
    assert pow(2*t*(1-t*t)%p,(p-1)//2,p)==p-1
    g=gcd(L,p*r);assert (h-a)%g==0
    q=p*r//g
    a=(a+L*((h-a)//g*pow(L//g,-1,q)%q))%(L*q)
    L*=q
    print('PASS',p,r,h,'t_mod_p',t%p,'D(t)/p_mod_p',(D(t)//p)%p)
assert 0<a<L
assert all((a-h)%(p*r)==0 for p,r,h in ROWS)
assert a==1793299422710483304097368582619664156529952832925867581542280137845593781242675789302745276571326073806118545272355596687037579300378001880595346176912933394682759681934464953644524160377746457767752
assert L==2454905083370281377956598452732183055098337447787187587477065422078784487404925471556296270208723673518610814322147066934353018059672147512589696371360325438517813301144091964207249516232284403530400
print('a =',a);print('L =',L)
print('PASS 32 distinct inert valuation-one primes; delta >= 32-26 = 6 via class-group bound')
