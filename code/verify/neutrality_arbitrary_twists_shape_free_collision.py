"""Exact finite shell/variance checks and two new parametric paired twists."""
from itertools import product
from fractions import Fraction
from math import isqrt
from sympy import factorint, primerange

def projective(q,r):
    return [(0,)*j+(1,)+a for j in range(r) for a in product(range(q),repeat=r-j-1)]
def count(R,conditions,r):
    return sum(all(sum(a*b for a,b in zip(x,v))%q==0 for q,v in conditions) for x in product(range(-R,R+1),repeat=r))
checks=0
for q,r in [(3,3),(5,3),(7,3),(3,4)]:
    for v in projective(q,r):
        for D in (1,3,10):
            R=1
            while count(R,[(q,v)],r)<=D:R+=1
            assert count(2*R,[(q,v)],r)<=5**r*D
            assert (R-1)**r<=q*(D+1)
            checks+=1
for v in projective(3,3):
    for w in projective(5,3)[::5]:
        for D in (2,7):
            R=1
            while count(R,[(3,v),(5,w)],3)<=D:R+=1
            assert count(2*R,[(3,v),(5,w)],3)<=125*D
            checks+=1
print('congruence-lattice shell bounds:',checks,'PASS')
checks=0
for q,r in [(2,3),(3,3),(5,3),(3,4)]:
    V=projective(q,r); M=len(V); k=(q**(r-1)-1)//(q-1)
    weights=[((i*i+3*i+7)%11) for i in range(M)]; T=sum(weights)
    D=[sum(w for v,w in zip(V,weights) if sum(a*b for a,b in zip(c,v))%q==0)-Fraction(k*T,M) for c in V]
    assert sum(D)==0
    assert sum(x*x for x in D)==q**(r-2)*(sum(w*w for w in weights)-Fraction(T*T,M))
    assert sum(v[0]==0 for v in V)==k
    checks+=1
print('weighted incidence identities:',checks,'PASS')
def sf(a):
    d=-1 if a<0 else 1
    for p,e in factorint(abs(a)).items():
        if e%2:d*=int(p)
    return d,isqrt(a//d)
def add(A,B,p,d):
    if A is None:return B
    if B is None:return A
    x,y=A;z,w=B
    if x==z and (y+w)%p==0:return None
    m=((3*x*x-4*d*x+2*d*d)*pow(2*y,-1,p) if x==z else (w-y)*pow(z-x,-1,p))%p
    a=(m*m+2*d-x-z)%p
    return a,(m*(x-a)-y)%p
def order(d,R,p):
    P=tuple(x.numerator*pow(x.denominator,-1,p)%p for x in R)
    A=P;n=1
    while A is not None:
        A=add(A,P,p,d);n+=1
        assert n<=p+1+2*isqrt(p)+2
    return n
for n in (2,3):
    t=1-3*n*n;d,s=sf((1+9*n**4)*t);e,c=sf(-3*d)
    x=Fraction(2,t);z=Fraction(2*s,t*t)
    y=2-x;w=n*c*z
    for j,u,v in [(d,x,z),(e,y,w)]:
        assert u*(u*u-2*u+2)==j*v*v
        R=(j*u,j*j*v)
        assert R[1]**2==R[0]**3-2*j*R[0]**2+2*j*j*R[0]
        os=[(p,order(j,R,p)) for p in map(int,primerange(5,100)) if j%p and all(a.denominator%p for a in R)]
        cert=next((p,a,q,b) for p,a in os for q,b in os if p!=q and any(r!=q and b%r for r in factorint(a)))
        print('new twist',n,j,R,cert,'PASS')
