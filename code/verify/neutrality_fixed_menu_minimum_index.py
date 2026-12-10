"""Exact check of fixed 25-point minimum-index comparison on small inert primes."""
from fractions import Fraction as F
from sympy import primerange, factorint
from collections import Counter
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
def order(A,N,fs,p):
    n=N
    for l in fs:
        l=int(l)
        while n%l==0 and mul(A,n//l,p) is None:n//=l
    assert mul(A,n,p) is None
    return n
hist=Counter();pc=0;checks=0;covered=0;roots=0;original=Counter()
for p in map(int,primerange(5,3001)):
    if p%3!=2 or any(d%p==0 for d in pts):continue
    sq={x*x%p:x for x in range(1,p)}
    N=1+sum(1 if (z:=x*(x*x-2*x+2)%p)==0 else 2 if z in sq else 0 for x in range(p));fs=factorint(N)
    ps=[(1,1)]
    for pair in pairs:
        d,=[d for d in pair if d%p in sq];x,y=pts[d];x=int(x.numerator*pow(x.denominator,-1,p)%p);y=int(y.numerator*pow(y.denominator,-1,p)%p)
        S=(x*pow(d,-1,p)%p,y*pow(d*sq[d%p],-1,p)%p)
        assert (S[1]**2-S[0]*(S[0]**2-2*S[0]+2))%p==0
        ps.append(S)
    I=[]
    for k in range(25):
        T=None
        for j,A in enumerate(ps):T=add(T,mul(A,pow(k,j,N),p),p)
        I.append(N//order(T,N,fs,p));checks+=1
    original[I[0]]+=1;hist[min(I)]+=1;pc+=1
    rough=[int(l) for l in fs if l>24]
    for l in rough:
        if fs[l]!=1:continue
        assert any(mul(A,N//l,p) is not None for A in ps)
        assert sum(i%l==0 for i in I)<=6;roots+=1
    if all(fs[l]==1 for l in rough):
        assert any(all(i%l for l in rough) for i in I);covered+=1
print('primes',pc,'fixed direction checks',checks,'min index histogram',dict(sorted(hist.items())),'rough root checks',roots,'rough covered',covered)
print('2-isogeny witnesses', 1+(-2)+2, 2**3+4*2**2-4*2)
