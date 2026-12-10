"""Exact paired twist certificates, projective identities and finite joint index scan."""
from fractions import Fraction as F
from sympy import primerange
from itertools import product
from collections import Counter
pairs=[(17,-51),(10,-30),(15,-5),(58,-174),(259,-777),(2031,-677)]
pts={17:(F(49,9),F(1295,27)),-51:(F(34),F(578)),10:(F(5),F(25)),-30:(F(405),F(8775))}
for d,x,z in [(15,3,1),(-5,-40,116),(58,100,130),(-174,-1392,3940),(259,7,1),(-777,-42,10),(2031,27,3),(-677,-25,5)]:
    assert x*(x*x-2*x+2)==d*z*z
    pts[d]=(F(d*x),F(d*d*z))
def add(A,B,p,d=1):
    if A is None:return B
    if B is None:return A
    x,y=A;z,w=B
    if x==z and (y+w)%p==0:return None
    m=((3*x*x-4*d*x+2*d*d)*pow(2*y,-1,p) if x==z else (w-y)*pow(z-x,-1,p))%p
    a=(m*m+2*d-x-z)%p
    return a,(m*(x-a)-y)%p
def red(R,p):
    return tuple(int(t.numerator*pow(t.denominator,-1,p)%p) for t in R)
def order(d,R,p):
    P=red(R,p);A=P;n=1
    while A is not None:
        A=add(A,P,p,d);n+=1
        assert n<=p+1+2*int(p**.5)+2
    return n
for d,(x,y) in pts.items():
    assert y*y==x**3-2*d*x*x+2*d*d*x
    os=[(p,order(d,(x,y),p)) for p in primerange(5,60) if d%p and x.denominator%p and y.denominator%p]
    cert=next((p,a,q,b) for p,a in os for q,b in os if p!=q and any(a%r==0 and b%r!=0 and r!=q for r in primerange(2,a+1)))
    print(d,x,y,cert)
for l,r in [(2,7),(3,4),(5,3),(3,7)]:
    lines=[(0,)*j+(1,)+c for j in range(r) for c in product(range(l),repeat=r-j-1)]
    assert len(lines)==(l**r-1)//(l-1)
    vs=list(product(range(l),repeat=r)) if r<7 or l==2 else [(0,)*r,(1,)*r]+[tuple(int(i==j) for i in range(r)) for j in range(r)]
    for v in vs:
        assert sum(l*int(sum(a*b for a,b in zip(c,v))%l==0)-1 for c in lines)==l**r*int(not any(v))-1
    print('projective identity',l,r,len(lines),len(vs),'PASS')
Icount=Counter();Kcount=Counter();cnt=0;reduced=0
for p in primerange(5,3001):
    if p%3!=2 or any(d%p==0 for d in pts):continue
    sq={x*x%p:x for x in range(1,p)}
    N=1+sum(1 if (z:=x*(x*x-2*x+2)%p)==0 else 2 if z in sq else 0 for x in range(p))
    H={None};P=(1,1);A=P
    while A is not None:
        H.add(A);A=add(A,P,p)
    I=N//len(H);assert N%len(H)==0
    for pair in pairs:
        ds=[d for d in pair if d%p in sq];assert len(ds)==1
        d=ds[0];x,y=red(pts[d],p)
        S=(x*pow(d,-1,p)%p,y*pow(d*sq[d%p],-1,p)%p)
        a,b=S;assert (b*b-a*(a*a-2*a+2))%p==0
        if S in H:continue
        orig=tuple(H);A=S
        while A not in H:
            H.update(add(A,Q,p) for Q in orig);A=add(A,S,p)
    K=N//len(H);assert N%len(H)==0 and I%K==0
    Icount[I]+=1;Kcount[K]+=1;cnt+=1;reduced+=K<I
assert cnt==217 and Kcount=={1:203,2:14} and reduced==212
print('inert primes',cnt,'strict improvement',reduced,'I',sorted(Icount.items()),'K',sorted(Kcount.items()))
