"""Exact small-index replay of relative M/L division-clock identity.
SymPy used only to factor finite EDS values. No root-number engine.
"""
from fractions import Fraction as Q
from math import prod, isqrt
from sympy import factorint, legendre_symbol

def ch(a,p): return int(legendre_symbol(a,p))
def fac(a):
    f={int(p):int(e) for p,e in factorint(abs(a)).items()}
    assert prod(p**e for p,e in f.items())==abs(a)
    assert all(p>=2 and all(p%d for d in range(2,isqrt(p)+1)) for p in f)
    return {p:e for p,e in f.items() if p>=5}
N=7
w=[0,1,2,3,-20]
for n in range(5,2*N+1):
    m=n//2
    if n%2:w.append(w[m+2]*w[m]**3-w[m-1]*w[m+1]**3)
    else:w.append(w[m]*(w[m+2]*w[m-1]**2-w[m-2]*w[m+1]**2)//2)
fs={m:fac(w[m]) for m in range(1,2*N+1)}
orders={}
for m,ff in fs.items():
    for p,e in ff.items():orders.setdefault(p,(m,e))

def add(A,B,p):
    if A is None:return B
    if B is None:return A
    x,y=A;u,v=B
    if x==u and (y+v)%p==0:return None
    l=((3*x*x-4*x+2)*pow(2*y,-1,p) if x==u else (v-y)*pow(u-x,-1,p))%p
    z=(l*l+2-x-u)%p
    return z,(l*(x-z)-y)%p

def mul(m,p):
    A=None;B=(1,1)
    while m:
        if m&1:A=add(A,B,p)
        B=add(B,B,p);m//=2
    return A

def vp(m,p):
    e=0
    while m%p==0:m//=p;e+=1
    return e

for p,(r,s) in orders.items():
    assert mul(r,p) is None and all(mul(r//int(q),p) is not None for q in factorint(r))
    assert r%p!=0
    for m in fs:
        assert fs[m].get(p,0)==(s+vp(m,p) if m%r==0 else 0)
alpha={};beta={};gamma={}
for p,(r,s) in orders.items():
    alpha[r]=alpha.get(r,1)*(-ch(-1,p)**s)
    beta[r]=beta.get(r,1)*(-ch(-1,p))
    if r%2==0 and mul(r//2,p)!=(0,0):
        assert p%4==1
        gamma[r]=gamma.get(r,1)*(-ch(2,p))
def divprod(dic,m):return prod(v for r,v in dic.items() if m%r==0)
def I(m):return prod(ch(-1,p)**vp(m,p) for p,(r,s) in orders.items() if m%r==0)
def A(m):return divprod(alpha,m)*I(m)
def B(m):return divprod(beta,m)
def C(m):return divprod(gamma,m)
for n in range(2,N+1):
    t=Q(w[n-1]*w[n+1],w[n]**2);u,v=t.numerator,t.denominator;a=v*v-u*u;b=u*u+v*v
    F=u**6-30*u**4*v*v-24*u*u*v*v-v**6
    assert abs(F)%8 in (1,7) and F%3!=0
    uf=fac(u);vf=fac(v);bf=fac(b)
    assert all(e%2==0 for e in vf.values()) and all(e%2==0 for e in bf.values())
    directU=prod(-ch(-1,p)**e for p,e in uf.items())
    directV=prod(-ch(-1,p) for p in vf)
    directB=prod(-ch(2,p) for p in bf)
    assert directU==A(n-1)*A(n+1)
    assert directV==B(n)
    assert directB==C(2*n)*C(n)
    # Direct tame defect table from common-local dimensions.
    for p,e in uf.items():
        d=2 if ch(-a*b,p)==1 else 1
        defect=d-1 if e%2 else int(ch(a*b,p)==1)
        assert (-1)**defect==-ch(-1,p)**e
    for p,e in vf.items():
        assert e%2==0
        assert (-1)**int(ch(a*b,p)==1)==-ch(-1,p)
    for p,e in bf.items():
        k=e//2;d=2 if ch(-a*(b//p**e),p)==1 else 1
        defect=d-1 if k%2 else int(ch(a*(b//p**e),p)==1)
        assert (-1)**defect==-ch(2,p)
    print(n, 'u/v/b signs',directU,directV,directB,'coordinate product',directU*directV*directB)
for l,r in [(2,3),(2,7),(3,6),(4,7)]:
    assert prod(A(n-1)*A(n+1) for n in range(l,r+1))==A(l-1)*A(l)*A(r)*A(r+1)
print('clock primes',len(orders),'exact coordinate and block identities PASS')
# First counterexample to a constant coordinate product, checked separately.
t=Q(w[7]*w[9],w[8]**2);u,v=t.numerator,t.denominator;b=u*u+v*v
uf,vf,bf=fac(u),fac(v),fac(isqrt(b));assert isqrt(b)**2==b
signs=(prod(-ch(-1,p)**e for p,e in uf.items()),prod(-ch(-1,p) for p in vf),prod(-ch(2,p) for p in bf))
assert signs==(-1,-1,-1)
print('8P coordinate factors:',uf,vf,bf,'signs',signs,'product',prod(signs))
print('PASS')
