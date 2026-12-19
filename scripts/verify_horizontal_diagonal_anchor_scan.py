from fractions import Fraction as F
from math import gcd
from sympy import jacobi_symbol
from itertools import combinations
def add(A,B):
    if A is None:return B
    if B is None:return A
    x,y=A;z,w=B
    if x==z and y==-w:return None
    m=(y-w)/(x-z) if x!=z else (3*x*x-4*x+2)/(2*y)
    u=m*m+2-x-z
    return u,m*(x-u)-y
P=(F(1),F(1));Q=None;t={}
for n in range(1,42):
    Q=add(Q,P);t[n]=1-Q[0]
def sextic(t):
    u,v=t.numerator,t.denominator
    return u**6-30*u**4*v**2-24*u**2*v**4-v**6
Fs={i:sextic(t[i]) for i in t}
def edge(i,j):
    a,b=t[i],t[j];ui,vi=a.numerator,a.denominator;uj,vj=b.numerator,b.denominator
    N=abs(Fs[i]*Fs[j]);L=uj*vi-ui*vj
    if gcd(N,ui*vi*uj*vj*L)!=1:return None
    c=b/a*(b-a)
    z=int(jacobi_symbol(c.numerator,N)*jacobi_symbol(c.denominator,N))
    assert abs(z)==1
    return z
from functools import lru_cache
edge=lru_cache(None)(edge)
H=20
A={}
for m in range(3,41):
    for h in range(1,min(H,m-2)+1):
        a,b=edge(m-h,m),edge(m-h,m+1)
        if a is not None and b is not None:A[m,h]=a*b
# first two witnesses for each pair
pairs={}
for h,k in combinations(range(1,H+1),2):
    p={}
    for m in range(k+2,41):
        if (m,h) in A and (m,k) in A:p.setdefault(A[m,h]*A[m,k],m)
    pairs[h,k]=p
for h in range(1,H+1):
    missing=[(i,j,p) for (i,j),p in pairs.items() if j<=h and len(p)<2]
    print('H',h,'missing',len(missing),missing[:5])
print('sample early pairs',[(hk,p) for hk,p in pairs.items() if hk[1]<=5])
# count common-domain rows for H=4,6,8 etc
for h in (2,3,4,5,6,8,10,15,20):
    rows=[(m,''.join('+' if A[m,k]==1 else '-' for k in range(1,h+1))) for m in range(h+2,41) if all((m,k) in A for k in range(1,h+1))]
    print('common',h,len(rows),rows[:10])
assert len(pairs)==190 and all(set(p)=={-1,1} for p in pairs.values())
print('PASS all 190 pairs have both raw-unit ratio witnesses')
for (h,k),p in pairs.items():
    print(h,k,p[-1],p[1])
