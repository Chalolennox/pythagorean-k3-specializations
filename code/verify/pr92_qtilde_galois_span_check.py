#!/usr/bin/env python3
"""Claude (a language model), 2026-12-05; no human review.  Stdlib only.
Checks behind notes/QTILDE_ORTHOGONALITY_AND_LFUNCTION_LINK_2026-12-05.md.
 (1) y^2 = (1-t)(1+t^2) is not a square in K = Q[t]/D: Legendre symbol -1 at a degree-1 prime (p=7, t=4);
     also D(t)=t^6-30t^4-24t^2-1 is irreducible (no factorisation (t^3+a t^2+b t+c)(t^3-a t^2+b t-c)).
 (2) At the completely split primes 2621, 93491 (#J = 2680, 94022, gcd 2): the 12 points (x_i, +-y_i) are F_p-rational,
     and for all 30 pairs/sign choices Q_i -+ Q_j has order > 2 (torsion of J(L) has exponent | 2, so these differences are non-torsion).
"""
from math import gcd
from itertools import combinations
def leg(a,p):
    a%=p
    return 0 if a==0 else (1 if pow(a,(p-1)//2,p)==1 else -1)
# (1a) irreducibility of D over Z: c=+-1, a=2m, b=2m^2-15, need b^2-2ac=-24
sol=[(a,b,c) for a in range(-200,201) for c in (1,-1) for b in [ (a*a-30)//2 ] if (a*a-30)%2==0 and b*b-2*a*c==-24]
print("cubic-times-cubic factorisations of D with |a|<=200:",sol,"(parity argument shows none exist)")
D=lambda t,p:(t**6-30*t**4-24*t*t-1)%p
for p in (7,):
    for t in range(p):
        if D(t,p)==0: print("p",p,"root",t,"symbol of (1-t)(1+t^2):",leg((1-t)*(1+t*t),p))
def run(p):
    inv=lambda a:pow(a%p,-1,p)
    def add(A,B):
        if A is None:return B
        if B is None:return A
        (x,y),(z,w)=A,B
        if x==z:
            if (y+w)%p==0:return None
            k=(3*x*x-4*x+2)*inv(2*y)%p
        else:k=(w-y)*inv(z-x)%p
        X=(k*k+2-x-z)%p;return (X,(k*(x-X)-y)%p)
    def mul(n,A):
        R=None
        while n:
            if n&1:R=add(R,A)
            A=add(A,A);n>>=1
        return R
    def sqrt(a):
        a%=p
        q=p-1;s=0
        while q%2==0:q//=2;s+=1
        z=2
        while pow(z,(p-1)//2,p)!=p-1:z+=1
        c=pow(z,q,p);r=pow(a,(q+1)//2,p);t=pow(a,q,p);m=s
        while t!=1:
            i=0;tt=t
            while tt!=1:tt=tt*tt%p;i+=1
            b=pow(c,1<<(m-i-1),p);r=r*b%p;c=b*b%p;t=t*c%p;m=i
        assert r*r%p==a;return r
    cnt=1
    for x in range(p):
        r=(x**3-2*x*x+2*x)%p;cnt+=1 if r==0 else (2 if pow(r,(p-1)//2,p)==1 else 0)
    roots=[t for t in range(p) if D(t,p)==0]; assert len(roots)==6
    pts=[((1-t)%p,sqrt((1-t)**3-2*(1-t)**2+2*(1-t))) for t in roots]
    big=0
    for A,B in combinations(pts,2):
        for s in (1,-1):
            Dd=add(A,(B[0],(-s*B[1])%p))
            if Dd is not None and mul(2,Dd) is not None:big+=1
    print("p",p,"#J",cnt,"rational targets",len(pts),"pairs/signs with order>2:",big,"of 30");return cnt
print("gcd of #J:",gcd(run(2621),run(93491)))
