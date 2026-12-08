#!/usr/bin/env python3
"""AI-authored (ChatGPT), 2026-12-05. No human review.
Exact p-adic lifting and targeted finite cutoff replay. Python 3 + SymPy.
Executed locally with PASS. No factorization of the large orbit values.
"""
from functools import lru_cache
from math import isqrt,gcd
from sympy import primerange,factorint
P0=599
R0=306
Y=10**6

def psi_pair(n,m):
    @lru_cache(None)
    def f(n):
        if n<=4:return (0,1,2,3,-20)[n]%m
        k=n//2
        if n%2:return (f(k+2)*f(k)**3-f(k-1)*f(k+1)**3)%m
        return (f(k)*pow(2,-1,m)*(f(k+2)*f(k-1)**2-f(k-2)*f(k+1)**2))%m
    return f(n-1)*f(n+1)%m,f(n)**2%m

def sextic(u,v):return u**6-30*u**4*v**2-24*u*u*v**4-v**6

def val(n,p,k):
    m=p**k;u,v=psi_pair(n,m);assert v%p
    F=sextic(u,v)%m;e=0
    while e<k and F%p==0:F//=p;e+=1
    return e

def add(A,B,p):
    if A is None:return B
    if B is None:return A
    x,y=A;u,v=B
    if x==u and (y+v)%p==0:return None
    a=((3*x*x-4*x+2)*pow(2*y,-1,p) if x==u else (v-y)*pow((u-x)%p,-1,p))%p
    z=(a*a+2-x-u)%p
    return z,(a*(x-z)-y)%p

def mul(n,p):
    A=(1,1);B=None
    while n:
        if n&1:B=add(A,B,p)
        A=add(A,A,p);n//=2
    return B

def order_from_multiple(N,p):
    assert mul(N,p) is None
    r=N
    for l in factorint(N):
        while r%l==0 and mul(r//l,p) is None:r//=l
    return r

assert order_from_multiple(R0,P0)==R0
Q=mul(9,P0);t=(1-Q[0])%P0
assert sextic(t,1)%P0==0 and Q[1]%P0!=0
assert pow(2*t*(1-t*t)%P0,(P0-1)//2,P0)==P0-1
m=P0**2
local=[]
for n in (9,315,40707,77207481):
    u,v=psi_pair(n,m);t=u*pow(v,-1,m)%m;D=sextic(t,1)%m
    local.append((n,t,D,D//P0,(6*t**5-120*t**3-48*t)%P0))
assert [x[3] for x in local]==[9,90,0,0]
assert all(x[4]==157 for x in local)
print('LOCAL',local,'slope',(90-9)%P0)
assert val(9,P0,3)==1
n=9;lifts=[9]
for k in range(1,7):
    step=R0*P0**(k-1)
    hits=[j for j in range(P0) if val(n+j*step,P0,k+1)>=k+1]
    assert len(hits)==1,(k,hits)
    j=hits[0];n+=j*step;lifts.append(n)
    assert val(n,P0,k+2)==k+1
    print('LIFT',k+1,j,n)
assert lifts==[9,40707,77207481,27305897769,10549877176809,5959025187288615,6046773581172618279]
u,v=360706316862320,1115133122044881
F9=abs(sextic(u,v))
u0,v0=psi_pair(9,10**100+1);g=gcd(u0,v0)
assert (u0//g,v0//g)==(u,v)
checked=0;maxexp=0;hits=[[],[]];count100k=0
for pp in primerange(5,Y+1):
    p=int(pp)
    if p==P0:continue
    assert F9%p!=0,('seed factor',p)
    H=isqrt(4*p);lo=p+1-H;hi=p+1+H
    assert hi<P0**3
    # Any order divisible by 599 divides a candidate group order in this list.
    for N in range(((lo+P0-1)//P0)*P0,hi+1,P0):
        if mul(N,p) is not None:continue
        r=order_from_multiple(N,p)
        if r%P0:break
        d=r;a=1;exp=0
        while d%P0==0:d//=P0;a*=P0;exp+=1
        maxexp=max(maxexp,exp);checked+=1;count100k+=p<=100000
        for i,seed in enumerate((40707,77207481)):
            b=(9+d*((seed-9)*pow(d,-1,a)%a))%r
            W=mul(b,p)
            if W is not None and sextic((1-W[0])%p,1)%p==0:
                hits[i].append((p,r,b))
        break
assert checked==135 and count100k==17 and hits==[[],[]]
print('CUTOFF',Y,'affected',checked,'through100000',count100k,'max599exponent',maxexp,'hits',hits)
print('PASS')
