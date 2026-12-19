"""Exact inherited-prime mean on translated m=864k+3 through cutoff 10000."""
from math import gcd, prod
from fractions import Fraction
from collections import Counter
import numpy as np
import sympy as sp

def scan(X):
    out=[]
    for p in sp.primerange(5,X+1):
        roots={t for t in range(p) if
               (t**6-30*t**4-24*t*t-1)%p==0 and
               pow(2*t*(1-t*t)%p,(p-1)//2,p)==1}
        if not roots:
            continue
        Q=(0,0); n=0; hits=[]
        while True:
            if Q is not None and (1-Q[0])%p in roots:
                hits.append(n)
            if Q is None:
                Q=(1,1)
            elif Q==(1,p-1):
                Q=None
            else:
                x,y=Q
                l=pow(2,-1,p) if x==1 else (1-y)*pow(1-x,-1,p)%p
                u=(l*l+1-x)%p
                Q=(u,(l*(x-u)-y)%p)
            n+=1
            if Q==(0,0):
                break
        d=n//gcd(n,864)
        hs=[k for k in range(d) if (864*k+3)%n in hits]
        if hs:
            out.append([p,n,d,*hs])
    return out

def mean(rows):
    fact=[sp.factorint(d) for _,_,d,*_ in rows]
    allp=set().union(*(set(x) for x in fact))
    shared={int(p):int(p**max(x.get(p,0) for x in fact))
            for p in allp if sum(p in x for x in fact)>1}
    fs=[]; den=1
    for row,fac in zip(rows,fact):
        _,_,d,*hits=row
        scope=tuple(sorted(p for p in fac if p in shared))
        q=prod(int(p**fac[p]) for p in scope); private=d//q
        den*=private
        cnt=Counter(x%q for x in hits)
        if not scope:
            fs.append(((),np.array(private-2*len(hits),dtype=object)))
            continue
        a=np.zeros(tuple(shared[p] for p in scope),dtype=np.int64)
        for p in scope:
            pp=int(p**fac[p]); c=(q//pp)*pow(q//pp,-1,pp)%q
            x=(np.arange(shared[p])%pp*c).reshape(
                tuple(shared[z] if z==p else 1 for z in scope))
            a=(a+x)%q
        b=np.full(q,private,dtype=object)
        for h,c in cnt.items():
            b[h]-=2*c
        fs.append((scope,b[a]))
    while shared:
        def score(p):
            sc=set().union(*(set(x) for x,y in fs if p in x))
            return prod(shared[x] for x in sc)
        p=min(shared,key=score)
        sel=[(x,y) for x,y in fs if p in x]
        fs=[(x,y) for x,y in fs if p not in x]
        scope=tuple(sorted(set().union(*(set(x) for x,y in sel))))
        acc=np.array(1,dtype=object)
        for x,y in sel:
            acc=acc*y.reshape(tuple(shared[z] if z in x else 1 for z in scope))
        acc=acc.sum(axis=scope.index(p))
        den*=shared.pop(p)
        fs.append((tuple(z for z in scope if z!=p),acc))
    return Fraction(prod(int(y) for x,y in fs),den)

if __name__=="__main__":
    rows=scan(10000)
    assert len(rows)==35
    for row in rows:
        print(*row)
    expected={
        1000:Fraction(4827441307131,8298223598665),
        2000:Fraction(429749055104053149,800156210501272625),
        5000:Fraction(74222979628686953282992692076102977141,151842944661759490642341041727721535065),
        10000:Fraction(323917266194944094010007515712531582206035516411768691421132379175,676241784563924726053927393351410043432071971096126133487351582243),
    }
    for X,b in expected.items():
        v=mean([x for x in rows if x[0]<=X])
        assert v==b
        print(X,v,float(v),'required tail error under W=-1',float((1-v)/2))
    print('PASS')
