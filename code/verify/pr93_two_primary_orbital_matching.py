#!/usr/bin/env python3
"""Exact two-primary disjoint phase matching (finite cutoff 999983).
Uses existing BSGS scanner and modular checks; stdlib and g++ C++17.
Measured wall time about 23.4 s (scan and optimization).
Run: python code/verify/pr93_two_primary_orbital_matching.py
Optimizes two successive matching stages, not all possible combined matchings.
"""
from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from itertools import permutations
from math import gcd
from pathlib import Path
from tempfile import TemporaryDirectory

from pr93_horizontal_square_lift_tail import scan, xy, f, euler

Y = 999983
MOD = 30*13*17


def qpart(r,q):
    a = 1
    while r % (q*a) == 0:
        a *= q
    return a


def edge(H,r):
    return H ^ {(h-1)%r for h in H}


def validate(split,correction):
    assert len(split)==11918 and len(correction)==12088
    assert len({p for p,r,h,c in split})==3831
    assert len({p for p,r,h,c in correction})==5159
    for q in (13,17):
        assert all((t**6-30*t**4-24*t*t-1)%q for t in range(q))
        assert 47965488%q and 767397887%q
    for p,r,h,c in split:
        assert euler(69,p)==1 and f(h,p,1)==0 and 0<h<r
    for p,r,h,b in correction:
        assert euler(69,p)==b and f(h,p,1)==0
        assert xy(r,p,3)[1]%(p*p)==0 and xy(r,p,3)[1]!=0
        x,v=xy(h,p,1)
        t=(1-x*pow(v,-1,p))%p
        assert b*euler(2*t*(1-t*t),p)==-1


def matching(split,correction,q,seed_p,seed_r,seed_H,M,allowed):
    base=30*q
    Z=tuple(range(5,base,10))
    assert M%base==0
    cells={z:[x for x in range(z,M,base) if allowed(x)] for z in Z}
    by=defaultdict(set)
    for p,r,h,c in split:
        if r%q==0:by[p,r].add(h)
    assert by.pop((seed_p,seed_r))==seed_H
    assert all(c==1 for p,r,h,c in split if p==seed_p)
    assert all(p!=seed_p for p,r,h,c in correction)
    seed=edge(seed_H,seed_r)
    neg=[z for z in Z if z%seed_r in seed]
    groups=defaultdict(list)
    for (p,r),H in by.items():
        groups[qpart(r,q)].append((r,gcd(M,r),edge(H,r)))
    top=max(groups)
    assert top==q**3
    d={}
    for z in Z:
        C=cells[z]
        total=Q(0)
        for p,r,h,b in correction:
            if r%q==0:
                g=gcd(M,r)
                t=sum((x+j-h)%g==0 for x in C for j in (0,1))
                if t:total+=Q(g*t,r*(p+1))
        d[z]=total

    @lru_cache(None)
    def cost(a_part,a,z):
        total=Q(0)
        C=cells[z]
        for r,g,E in groups[a_part]:
            s=r//a_part
            L=s*(a*pow(s,-1,a_part)%a_part)
            D=E ^ {(h-L)%r for h in E}
            t=sum((h-x)%g==0 for h in D for x in C)
            if t:total+=Q(g*t,r)
        return total

    pair={}
    for z in neg:
        for w in Z:
            if w in neg or z%30!=w%30:continue
            assert len(cells[z])==len(cells[w])
            a0=(w-z)%q
            assert a0
            best=min((sum((cost(k,a%k,z) for k in groups),Q(0)),a)
                     for a in range(a0,top,q))
            pair[z,w]=(best[0]+d[z]+d[w],best[1])

    res=[]
    for phase in (5,15,25):
        S=[z for z in neg if z%30==phase]
        T=[z for z in Z if z%30==phase and z not in neg]
        best=min((sum((pair[z,w][0] for z,w in zip(S,t)),Q(0)),t)
                 for t in permutations(T,len(S)))
        for z,w in zip(S,best[1]):
            e,a=pair[z,w]
            res.append((z,w,a,e))
            print("q",q,"source",z,"target",w,"lag class",a,"mod",top,
                  "mod",base,(w-z)%base,"refined source cells",len(cells[z]),
                  "interference",float(e))
    assert len({x for z,w,a,e in res for x in (z,w)})==2*len(res)
    count=sum(len(cells[z]) for z,w,a,e in res)
    error=sum((e for z,w,a,e in res),Q(0))
    lower=(count-error)/(M//10)
    print("q",q,"source count",count,"interference sum",float(error),
          "conditional successful-pair density lower",float(lower))
    return res,lower


def analyze(split,correction):
    validate(split,correction)
    R13,b13=matching(split,correction,13,83,39,{12,16,23,27},390,
                     lambda x:True)
    used13={h for z,w,a,e in R13 for h in (z,w)}
    R17,b17=matching(split,correction,17,547,51,{10,41},MOD,
                     lambda x:x%390 not in used13)
    print("combined lower",float(b13+b17))
    assert [(z,w,a) for z,w,a,e in R13]==[
        (65,35,9),(245,185,5),(335,215,10),(15,75,8),
        (105,165,8),(285,345,8),(55,85,4),(295,205,1)]
    assert [(z,w,a) for z,w,a,e in R17]==[
        (245,455,6),(315,165,3),(265,55,11),(295,85,11)]
    assert b13>Q("0.1882367") and b17>Q("0.04552598")
    assert b13+b17>Q("0.2337627")
    print("PASS")


def main():
    with TemporaryDirectory(prefix="pr93_two_primary_") as td:
        split=scan(Y,Path(td),"split")
        correction=scan(Y,Path(td),"correction")
        analyze(split,correction)

if __name__=="__main__":
    main()
