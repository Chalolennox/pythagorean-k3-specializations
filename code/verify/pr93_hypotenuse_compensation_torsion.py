"""Exact finite hypotenuse torsion and formal-depth scan.
Python 3 + SymPy; direct point counting at p<20000. Not CI-wired.
No full H_m factorizations, no assertion of statistical parity.
"""
from sympy import primerange,factorint
from collections import Counter
from functools import lru_cache

def add(A,B,p):
    if A is None:return B
    if B is None:return A
    x,y=A;u,v=B
    if x==u and (y+v)%p==0:return None
    s=((3*x*x+8*x-4)*pow(2*y,-1,p) if x==u else (v-y)*pow(u-x,-1,p))%p
    z=(s*s-4-x-u)%p
    return z,(s*(x-z)-y)%p

def mul(k,P,p):
    A=None
    while k:
        if k&1:A=add(A,P,p)
        P=add(P,P,p);k//=2
    return A

def count(p):
    sq={x*x%p for x in range(1,p)}
    return p+1+sum(0 if not v else (1 if v in sq else -1) for x in range(p) for v in [x*(x*x+4*x-4)%p])

def depth2(r,p):
    mod=p*p;inv=pow(2,-1,mod)
    @lru_cache(None)
    def w(n):
        if n<5:return [0,1,2,3,-20][n]%mod
        m=n//2
        return ((w(m+2)*w(m)**3-w(m-1)*w(m+1)**3) if n%2 else w(m)*(w(m+2)*w(m-1)**2-w(m-2)*w(m+1)**2)*inv)%mod
    assert w(r)%p==0
    return w(r)==0

print('nonCM',[(p,count(p),p+1-count(p),(p+1-count(p))**2-4*p) for p in (5,7,11,13)])
C=Counter();B=Counter();minratio={};witness={};near=Counter();exc=[]
for p in primerange(5,20000):
    if p%8!=1:continue
    p=int(p);N=count(p);r=N
    for ell in factorint(N):
        while r%ell==0 and mul(r//ell,(2,4),p) is None:r//=ell
    assert mul(r,(2,4),p) is None
    assert all(mul(r//ell,(2,4),p) is not None for ell in factorint(r))
    if r%8!=4 or mul(r//2,(2,4),p)!=(0,0):continue
    m=r//4
    Q=mul(m,(2,4),p);assert Q[0]**2%p==p-4
    c=p%16;k=32 if c==1 else 16
    assert N%(k*m)==0,(p,m,N)
    C[c]+=1;B[c,N//m]+=1
    if depth2(2*m,p):exc.append((p,m,c))
    if m>1 and len(factorint(m))==1 and next(iter(factorint(m).values()))==1:
        near[c]+=1
        if c==1:print('A prime-order witness',p,m,N)
        if p/m<minratio.get(c,1e20):minratio[c]=p/m;witness[c]=(p,m,N)
assert C=={9:73,1:7} and near=={9:34,1:2} and not exc
print('all odd H candidates counts',C)
print('prime order counts',near,'minimum ratios',witness,minratio)
print('group quotients small',sorted(B.items()))
print('primitive depths >=2',exc)
print('PASS')
