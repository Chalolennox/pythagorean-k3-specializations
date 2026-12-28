#!/usr/bin/env python3
"""Standalone CRT witness replay; standard library only."""
import base64,zlib,struct,hashlib
from math import gcd,isqrt
from functools import lru_cache
raw=zlib.decompress(base64.b64decode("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"))
assert hashlib.sha256(raw).hexdigest()=="dbd54a0ab0cc9a162ab3fd4b534870ce3e24c0911d50051922999649468c9c77"
rows=list(struct.iter_unpack("<III",raw))
def D(t):return t**6-30*t**4-24*t*t-1
def crt(a,m,b,n):
    g=gcd(m,n); assert (b-a)%g==0
    h=n//g
    return ((a+m*((b-a)//g*pow(m//g,-1,h)%h))%(m*h),m*h) if h>1 else (a,m)
def psi_fn(m):
    @lru_cache(None)
    def psi(k):
        if k<0:return -psi(-k)%m
        if k<5:return (0,1,2,3,-20)[k]%m
        a=k//2
        if k%2:return (psi(a+2)*psi(a)**3-psi(a-1)*psi(a+1)**3)%m
        return psi(a)*pow(2,-1,m)*(psi(a+2)*psi(a-1)**2-psi(a-2)*psi(a+1)**2)%m
    return psi
def add(A,B,p):
    if A is None:return B
    if B is None:return A
    x,y=A;u,v=B
    if x==u:
        if (y+v)%p==0:return None
        assert y==v
        s=(3*x*x-4*x+2)*pow(2*y,-1,p)%p
    else:s=(v-y)*pow(u-x,-1,p)%p
    w=(s*s+2-x-u)%p
    return w,(s*(x-w)-y)%p
def mul(n,p):
    R=None;P=(1,1)
    while n:
        if n&1:R=add(R,P,p)
        P=add(P,P,p);n//=2
    return R
a,L=0,18;seen=set()
for p,r,h in rows:
    assert p>23 and p not in seen and all(p%d for d in range(2,isqrt(p)+1))
    seen.add(p)
    assert mul(r,p) is None
    Q=mul(h,p);assert Q is not None and Q[1]!=0
    psi=psi_fn(p*p);assert psi(r)%p==0
    t=psi(h-1)*psi(h+1)*pow(psi(h)**2,-1,p*p)%(p*p)
    assert (1-Q[0]-t)%p==0
    assert D(t)%p==0 and D(t)%(p*p)!=0
    assert pow(2*t*(1-t*t)%p,(p-1)//2,p)==1
    a,L=crt(a,L,h,p*r)
assert len(seen)==256 and 0<a<L and a%18==0
assert all(L%(p*r)==0 and (a-h)%(p*r)==0 for p,r,h in rows)
assert len(str(L))==2238 and L.bit_length()==7432
print("PASS: 256 valuation-one eligible primes; CRT modulus 2238 digits, 7432 bits")
print("Relative rank >= 242, using original-branch Delta_a>=0 and u_M<=14")
print("a =",a)
print("L =",L)
