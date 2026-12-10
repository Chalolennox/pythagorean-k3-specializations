"""Finite field verification of the sparse moment curve and distinguished root."""
from fractions import Fraction as F
from sympy import primerange, factorint
from collections import Counter
from itertools import product
pairs=[(17,-51),(10,-30),(15,-5),(58,-174),(259,-777),(2031,-677)]
pts={17:(F(49,9),F(1295,27)),-51:(F(34),F(578)),10:(F(5),F(25)),-30:(F(405),F(8775))}
for d,x,z in [(15,3,1),(-5,-40,116),(58,100,130),(-174,-1392,3940),(259,7,1),(-777,-42,10),(2031,27,3),(-677,-25,5)]:
    assert x*(x*x-2*x+2)==d*z*z
    pts[d]=(F(d*x),F(d*d*z))
def add(A,B,p):
    if A is None:return B
    if B is None:return A
    x,y=A;z,w=B
    if x==z and (y+w)%p==0:return None
    m=((3*x*x-4*x+2)*pow(2*y,-1,p) if x==z else (w-y)*pow(z-x,-1,p))%p
    a=(m*m+2-x-z)%p
    return a,(m*(x-a)-y)%p
def mul(A,n,p):
    B=None
    while n:
        if n&1:B=add(B,A,p)
        A=add(A,A,p);n//=2
    return B
counts=Counter();pc=0;pcases=0;cohits=Counter();allchecks=0
for p in map(int,primerange(5,3001)):
    if p%3!=2 or any(d%p==0 for d in pts):continue
    sq={x*x%p:x for x in range(1,p)}
    N=1+sum(1 if (z:=x*(x*x-2*x+2)%p)==0 else 2 if z in sq else 0 for x in range(p))
    ps=[(1,1)]
    for pair in pairs:
        d,= [d for d in pair if d%p in sq]
        x,y=pts[d];x=int(x.numerator*pow(x.denominator,-1,p)%p);y=int(y.numerator*pow(y.denominator,-1,p)%p)
        S=(x*pow(d,-1,p)%p,y*pow(d*sq[d%p],-1,p)%p)
        assert (S[1]**2-S[0]*(S[0]**2-2*S[0]+2))%p==0
        ps.append(S)
    pc+=1
    for l,e in factorint(N).items():
        l=int(l)
        if l<7 or e!=1:continue
        B=[mul(A,N//l,p) for A in ps]
        G=next((A for A in B if A is not None),None)
        assert G is not None
        coord={mul(G,k,p):k for k in range(l)}
        assert len(coord)==l
        v=[coord[A] for A in B]
        roots=[]
        for k in range(l):
            val=sum(a*pow(k,j,l) for j,a in enumerate(v))%l
            if val==0:roots.append(k)
            if k<min(l,12):
                T=None
                for j,A in enumerate(ps):T=add(T,mul(A,pow(k,j,l),p),p)
                assert (mul(T,N//l,p) is None)==(val==0)
                allchecks+=1
        assert len(roots)<=6
        counts[len(roots)]+=1
        if 0 in roots:pcases+=1;cohits[len(roots)-1]+=1
print('primes',pc,'pairs',sum(counts.values()),'root histogram',dict(sorted(counts.items())),'P hits',pcases,'other roots on P hits',dict(sorted(cohits.items())),'direct group checks',allchecks)
for l,r in [(7,4),(11,3)]:
    n=0
    for v in product(range(l),repeat=r):
        roots=sum(sum(a*pow(k,j,l) for j,a in enumerate(v))%l==0 for k in range(l))
        assert roots==l if not any(v) else roots<=r-1
        n+=1
    print('exhaustive polynomials',l,r,n,'PASS')
