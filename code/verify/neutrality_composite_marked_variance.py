from itertools import product
from math import gcd, prod
from fractions import Fraction as F

def proj(q,a,r):
    m=q**a
    return [u+(1,)+v for i in range(r) for u in product(range(0,m,q),repeat=i) for v in product(range(m),repeat=r-i-1)]
def canon(v,q,b):
    m=q**b; v=tuple(x%m for x in v); t=next(x for x in v if x%q)
    return tuple(x*pow(t,-1,m)%m for x in v)
def dot(c,v,m):return sum(x*y for x,y in zip(c,v))%m
checks=0
for q,a,r in [(2,2,3),(2,3,3),(3,2,3),(2,2,4)]:
    m=q**a; V=proj(q,a,r); M=len(V); k=q**((a-1)*(r-2))*(q**(r-1)-1)//(q-1)
    lam=[q**t*q**((a-1)*(r-3))*(q**(r-2)-1)//(q-1) for t in range(a)]+[k]
    assert M==q**((a-1)*(r-1))*(q**r-1)//(q-1)
    masks=[sum(1<<i for i,c in enumerate(V) if dot(c,v,m)==0) for v in V]
    assert all(z.bit_count()==k for z in masks)
    keys={b:[canon(v,q,b) for v in V] for b in range(1,a+1)}
    for i in range(M):
        for j in range(i,M):
            t=max([0]+[b for b in keys if keys[b][i]==keys[b][j]])
            assert (masks[i]&masks[j]).bit_count()==lam[t]
            checks+=1
    weights=[(i*i+3*i+1)%7 for i in range(M)]; T=sum(weights)
    E=[sum(w for w,v in zip(weights,V) if dot(c,v,m)==0)-F(k*T,M) for c in V]
    C={}
    for b in keys:
        bins={}
        for z,w in zip(keys[b],weights):bins[z]=bins.get(z,0)+w
        C[b]=sum(w*w for w in bins.values())
    rhs=(F(lam[0])-F(k*k,M))*T*T+sum((lam[b]-lam[b-1])*C[b] for b in C)
    assert sum(x*x for x in E)==rhs and sum(E)==0
    print(q,a,r,M,'variance PASS')
print('pair intersections',checks)
r=3; factors=[(2,1),(3,1)]; V=[(x,y) for x in proj(2,1,r) for y in proj(3,1,r)]; M=len(V)
k=prod((q**(r-1)-1)//(q-1) for q,a in factors); weights=[(i*i+5*i+2)%9 for i in range(M)]; T=sum(weights)
E=[sum(w for w,v in zip(weights,V) if all(dot(cj,vj,q)==0 for cj,vj,(q,a) in zip(c,v,factors)))-F(k*T,M) for c in V]
C={}
for d in [1,2,3,6]:
    bins={}
    for v,w in zip(V,weights):
        key=tuple(z for z,(q,a) in zip(v,factors) if d%q==0)
        bins[key]=bins.get(key,0)+w
    C[d]=sum(w*w for w in bins.values())
assert sum(x*x for x in E)==sum(d*C[d] for d in C)-F(k*k,M)*T*T
print('CRT variance',M,'PASS')
for u,r in [(F(1,4),11),(F(1,2),17),(F(3,4),37),(F(9,10),97),(F(99,100),1001)]:
    lower=F(2)/(r*(1-u)+2);upper=F(1)/(2*(u+2)); assert lower<upper
    theta=(lower+upper)/2
    assert F(2,r)+theta*(u-1-F(2,r))<0 and theta*(u+2)<F(1,2)
    print('moment',u,'rank',r,'theta',theta,'PASS')
