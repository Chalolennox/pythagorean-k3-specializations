"""Exact real-sign reduction replay. Python 3 stdlib only, under a second.
Tests normalized units and character factorization, not full Liouville parity.
Run from any directory; not CI-wired.
"""
from fractions import Fraction as F
from math import gcd, isqrt, lcm
w=[0,1,2,3,-20]
for m in range(5,122):
    k=m//2
    w.append(w[k+2]*w[k]**3-w[k-1]*w[k+1]**3 if m%2 else w[k]*(w[k+2]*w[k-1]**2-w[k-2]*w[k+1]**2)//2)
def unit(m):
    a=m;v=w[m]
    for p in (2,3):
        while a%p==0:
            a//=p;assert v%p==0;v//=p
    assert gcd(v,6)==1
    return v,a
def strip(x):
    x=abs(x)
    for p in (2,3):
        while x%p==0:x//=p
    return x
for m in range(1,122):
    v,a=unit(m);assert v%8==a*(3 if m%4==0 else 1)%8
for n in range(3,121,2):
    t=F(w[n-1]*w[n+1],w[n]**2);a,b=t.numerator,t.denominator
    assert b==isqrt(b)**2
    A,B,C=(unit(m)[0] for m in (n-1,n,n+1))
    assert strip(a)*strip(isqrt(b))==abs(A*B*C)
    assert (1 if abs(A*B*C)%4==1 else -1)==(1 if A*B*C%4==1 else -1)*(1 if A*B*C>0 else -1)
for inv in (0,1):
    intervals=[(F(0),F(1))]
    for m in range(1,122):
        parity=(w[m]<0)^bool(inv and m%2==0)
        cuts=[(F(k,m),F(k+1,m)) for k in range(m) if k%2==parity]
        intervals=[(max(a,c),min(b,d)) for a,b in intervals for c,d in cuts if max(a,c)<min(b,d)]
    assert intervals==([(F(34,115),F(21,71))] if inv==0 else [(F(50,71),F(81,115))])
    print('inverse',inv,'intervals',intervals)
print('121 normalized units and 59 sign-character checks PASS')
p=23;P=(1,1)
def add(A,B):
    if A is None:return B
    if B is None:return A
    x,y=A;u,v=B
    if x==u and (y+v)%p==0:return None
    m=((3*x*x-4*x+2)*pow(2*y,-1,p) if x==u else (v-y)*pow(u-x,-1,p))%p
    z=(m*m+2-x-u)%p;return z,(m*(x-z)-y)%p
A=None;pts=[]
while True:
    pts.append(A);A=add(A,P)
    if A is None:break
assert len(pts)==10
print('ord23',len(pts),'orbit',pts)
for n in (1483,2203):
    M=lcm(510,16,9);prod=1
    for m in (n-1,n,n+1):
        a=m;k=0
        while a%2==0:a//=2;k+=1
        while a%3==0:a//=3
        prod=prod*a*(3 if k>=2 else 1)%4
    x=pts[n%len(pts)][0];t=(1-x)%p;D=t**6-30*t**4-24*t*t-1
    assert (M,prod,t,pow(D%p,11,p))==(12240,1,16,1)
    print(n,'M',M,'signedunit product mod4',prod,'t23',t,'F23chi',pow(D%p,11,p))
