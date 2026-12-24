"""Euclidean congruence escape and exact accumulated cubic root counts.
Python 3 + SymPy, run from any directory; not CI-wired.
Prime lists are archived complete factorizations, not new primality certificates.
"""
from fractions import Fraction as Q
from math import gcd,lcm,prod
from itertools import product
from sympy import sqrt_mod,Poly,symbols,discriminant,resultant
from sympy.ntheory.modular import crt
rows={3:[307,7743563],5:[2851,12281,2694341003516553346451],7:[2479847,6272027,346414885467478394713,1504836637469463028067],9:[599,27269502419,505725298418800171,941088050120417071,949422469729513196700385704989772978754361]}
def add(A,B,p=None):
    if A is None:return B
    if B is None:return A
    x,y=A;u,v=B
    if x==u and ((y+v)%p==0 if p else y==-v):return None
    if p:s=((3*x*x-4*x+2)*pow(2*y,-1,p) if x==u else (v-y)*pow(u-x,-1,p))%p
    else:s=(3*x*x-4*x+2)/(2*y) if x==u else (v-y)/(u-x)
    z=s*s+2-x-u;w=s*(x-z)-y
    return (z%p,w%p) if p else (z,w)
def mul(n,P,p=None):
    A=None
    while n:
        if n&1:A=add(A,P,p)
        P=add(P,P,p);n//=2
    return A
def f(u,v):return u**6-30*u**4*v*v-24*u*u*v**4-v**6
def xy(n,m):
    def dbl(P):
        x,z=P;return ((x*x-2*z*z)**2%m,4*x*z*(x*x-2*x*z+2*z*z)%m)
    def diff(P,Q):
        x,z=P;y,w=Q;return ((x*y-2*z*w)**2%m,(x*w-y*z)**2%m)
    P,Q=(1,0),(1,1)
    for bit in bin(n)[2:]:
        C=diff(P,Q)
        if bit=='0':P,Q=dbl(P),C
        else:P,Q=C,dbl(Q)
    return P
ps=[5,7,11,13,17,19,23,29,31,307];orders=[]
for p in ps:
    A=(1,1);r=1
    while A is not None:A=add(A,(1,1),p);r+=1
    orders.append(r)
for e in (1,2,3):
    L=lcm(2,*[r*p**(e-1) for p,r in zip(ps,orders)])
    for j in (1,2,5):
        n=1+L*j
        for p in ps:
            m=p**e;x,z=xy(n,m);assert gcd(z,m)==1
            t=(1-x*pow(z,-1,m))%m
            assert t==0 and f(t,1)%m==m-1
print('Euclidean congruences:',len(ps)*3*3,'PASS; orders',orders)
D={}
for n,ps in rows.items():
    u,v=(1-mul(n,(Q(1),Q(1)))[0]).as_integer_ratio();N=abs(f(u,v));A=2*u*v*(v*v-u*u)
    assert N==prod(ps) and gcd(N,A)==1
    local=[];s=0
    for p in ps:
        chi=pow(A%p,(p-1)//2,p);assert chi in (1,p-1)
        if chi==1:
            r=int(sqrt_mod(A%p,p));assert r*r%p==A%p;local.append([0,r,-r%p]);s+=1
        else:local.append([0])
    roots=set()
    for v0 in product(*local):
        z=int(crt(ps,v0)[0]);assert z*(z*z-A)%N==0;roots.add(z)
    assert len(roots)==3**s
    D[n]=(N,A,roots)
    print('n',n,'eligible',s,'roots',len(roots),'mod4',len(roots)%4)
for inds in [(3,5,7),(3,5,9),(3,5,7,9)]:
    Ns=[D[n][0] for n in inds];assert all(gcd(x,y)==1 for i,x in enumerate(Ns) for y in Ns[:i])
    N=prod(Ns);A=int(crt(Ns,[D[n][1] for n in inds])[0]);roots=set()
    for v0 in product(*[D[n][2] for n in inds]):
        z=int(crt(Ns,v0)[0]);assert z*(z*z-A)%N==0;roots.add(z)
    assert len(roots)==prod(len(D[n][2]) for n in inds)
    print('block',inds,'roots',len(roots),'mod4',len(roots)%4)
t=symbols('t');d=f(t,1)
assert Poly(d,t).is_irreducible and discriminant(d,t)==2**6*3**18*23**2
assert resultant(d,(1-t)*(1+t*t),t)==-3456
print('geometric target polynomial checks PASS')
