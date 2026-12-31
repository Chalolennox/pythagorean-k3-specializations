"""Bounded-ratio generic shifted-order pair replay.
Input the corrected 2m eligible CSV from pr93_sparse_cutoff_eligible_scan.cpp.
Python 3, NumPy, SymPy. Finite cutoff only.
"""
from math import gcd,lcm,isqrt
from collections import Counter,defaultdict
from itertools import combinations
from fractions import Fraction
import csv,sys
import numpy as np
from sympy import primerange
rows=[tuple(map(int,r)) for r in list(csv.reader(open(sys.argv[1])))[1:]]
assert len(rows)==22558 and len({p for p,r,h in rows})==9674
M=65079936171330232152
def strip(r):
    while r%761==0:r//=761
    return r
Lstar=761*lcm(M,*[strip(r) for p,r,h in rows if p<=10**6],*[strip(r) for r in range(1,10001)])
assert Lstar.bit_length()==34891
K=200000;counts={};ambiguous=0
def cardinality(p,r):
    global ambiguous
    if p in counts:return counts[p]
    b=isqrt(4*p);lo=(p+1-b+r-1)//r;hi=(p+1+b)//r
    assert lo<=hi
    if lo==hi:N=r*lo
    else:
        ambiguous+=1
        xx=np.arange(p,dtype=np.int64);sq=np.zeros(p,dtype=np.int8);sq[(xx*xx)%p]=1
        z=(xx*((xx*xx-2*xx+2)%p))%p
        N=p+1+int(np.sum(np.where(z==0,0,2*sq[z]-1),dtype=np.int64))
    assert N%r==0 and abs(N-p-1)<=b
    counts[p]=N;return N
expected={4:(8621,1962,4876,18782,2016,67),20:(5551,1181,2933,14093,2036,44),
100:(3918,845,2069,10219,1641,15),500:(2871,622,1498,3038,510,12),
10000:(1177,266,660,7,1,1)}
for a,L,cut,H in [(1,lcm(484224,*range(1,H+1)),0,H) for H in (4,20,100,500)]+[(23,Lstar,10**6,10000)]:
    hits=defaultdict(list);stats=Counter()
    for p,r,h in rows:
        if p<=cut:continue
        g=gcd(L,r)
        if (h-a)%g:continue
        s=r//g
        if s<=1:continue
        b=((h-a)//g*pow(L//g,-1,s))%s;d=s//gcd(s,b)
        if d!=s:continue
        stats['generic clocks']+=1
        for C in (2,4,8,16):
            if p>C*s:continue
            N=cardinality(p,r);t=N//s
            assert t%g==0
            for q in primerange(C+2,H+1):
                if q>t:assert N%q!=0
            if H>t*t:assert all(s%q for q in primerange(2,H+1))
            stats[f'ratio<={C}']+=1
        for k in range(b or s,K+1,s):hits[k].append((p,s))
    for k,hs in hits.items():
        for (p,s),(q,t) in combinations(hs,2):
            assert p!=q
            stats['generic pair incidences']+=1
            if gcd(s,t)==1 and max(s,t)<=2*min(s,t):
                stats['comparable coprime pairs']+=1
                for C in (2,4,8,16):
                    if p<=C*s and q<=C*t:stats[f'comparable coprime ratio<={C}']+=1
    print('a,H',a,H,'modulus bits',L.bit_length(),dict(stats))
    keys=('generic clocks','ratio<=2','ratio<=4','generic pair incidences','comparable coprime pairs','comparable coprime ratio<=4')
    assert tuple(stats[k] for k in keys)==expected[H]
assert len(counts)==4490 and ambiguous==0
print('group counts',len(counts),'direct',ambiguous)
for ell in (3,5,7,11):
    count=tot=0
    for a in range(ell):
        for b in range(ell):
            for c in range(ell):
                for d in range(ell):
                    if (a*d-b*c)%ell:
                        tot+=1;count+=((a-1)*(d-1)-b*c)%ell==0
    assert Fraction(count,tot)==Fraction(ell*ell-2,(ell-1)**2*(ell+1))
    print('GL2',ell,count,tot)
for p,N in [(5,8),(7,12)]:
    assert 1+sum(sum((y*y-x*(x*x-2*x+2))%p==0 for y in range(p)) for x in range(p))==N
print('PASS')
