#!/usr/bin/env python3
"""Original branch eligible-even correction audit (AI-assisted; human review pending).
Run from repository root: python code/verify/pr93_original_regular_even_bias.py
Python 3.10+, SymPy and g++ -O3 C++17. Optional, not wired into default CI.
Million-prime scan + exact lift audit + order sieve to 300; the separate
components ran successfully, order sweep about 80 s in this environment.
"""
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess
from math import isqrt
import pr93_simultaneous_wieferich_order_sieve as old
tmp=TemporaryDirectory()
d=Path(tmp.name)
source=Path(__file__).with_name('pr93_companion_cutoff_bsgs.cpp').read_text()
sentinel='assert(mult(r,P).x<0);'
assert source.count(sentinel)==1
source=source.replace(sentinel,sentinel+
    'int rr=r;for(int l=2;1LL*l*l<=rr;l++)if(rr%l==0){'
    'assert(mult(r/l,P).x>=0);while(rr%l==0)rr/=l;}'
    'if(rr>1)assert(mult(r/rr,P).x>=0);')
cpp=d/'scan.cpp'; exe=d/'scan'; hits=d/'hits.csv'
cpp.write_text(source)
subprocess.run(['g++','-O3','-std=c++17',str(cpp),'-o',str(exe)],check=True)
with hits.open('w') as f:
    subprocess.run([str(exe),'1000000'],stdout=f,check=True)
import csv
from math import gcd
from fractions import Fraction as F
from collections import defaultdict
def xy(n,p,k):
    mod=p**k
    def dbl(P):
        x,z=P
        return ((x*x-2*z*z)**2%mod,4*x*z*(x*x-2*x*z+2*z*z)%mod)
    def add(P,Q):
        x,z=P;y,w=Q
        return ((x*y-2*z*w)**2%mod,(x*w-y*z)**2%mod)
    P,Q=(1,0),(1,1)
    for b in bin(n)[2:]:
        C=add(P,Q)
        P,Q=(dbl(P),C) if b=="0" else (C,dbl(Q))
        assert gcd(gcd(*P),p)==gcd(gcd(*Q),p)==1
    return P
def val(n,p,k):
    q=p**k;x,z=xy(n,p,k)
    assert z%p
    t=(1-x*pow(z,-1,q))%q
    return (t**6-30*t**4-24*t*t-1)%q
def chi(a,p):
    return {0:0,1:1,p-1:-1}[pow(a%p,(p-1)//2,p)]
# Verify p=23 independently, including O reset.
p=23
assert xy(10,p,1)[1]==0
assert xy(5,p,1)[1] and xy(2,p,1)[1]
for h in range(1,10):
    x,z=xy(h,p,1)
    assert z
    t=(1-x*pow(z,-1,p))%p
    if val(h,p,1)==0: assert chi(2*t*(1-t*t),p)==-1
# Eligible-even square term, only regular primes.
by=defaultdict(list)
with hits.open() as f:
    for row in csv.DictReader(f):
        p,r,h=map(int,(row["p"],row["r"],row["n_mod_r"]))
        by[p].append((r,h))
cutoffs=(100,1000,10000,100000,1000000)
scale=10**15
sums={c:[0,0,0,0] for c in cutoffs}
exceptions=[]
for p,entries in sorted(by.items()):
    r=entries[0][0]
    assert len(entries)==len(set(entries))<=12
    assert all(rr==r for rr,h in entries)
    x,z=xy(r,p,3)
    assert z%p**2==0
    reg=z!=0
    if not reg: exceptions.append((p,r))
    for _,h in entries:
        x,z=xy(h,p,1)
        assert z
        t=(1-x*pow(z,-1,p))%p
        assert val(h,p,1)==0 and chi(2*t*(1-t*t),p)==1
        assert (6*t**5-120*t**3-48*t)%p
        a,b,c=[val(h+j*r,p,2)//p for j in range(3)]
        slope=(b-a)%p
        assert (c-b)%p==slope and bool(slope)==reg
        if not reg: continue
        hh=h+r*((-a*pow(slope,-1,p))%p)
        assert val(hh,p,2)==0 and val(hh+r,p,2)!=0
        g=gcd(2,r)
        assert gcd(2,p*r)==g
        for j in (0,1):
            if (h-j)%g: continue
            even=F(g,r*(p+1))
            square=F(g,r*p)
            for B in cutoffs:
                if p<=B:
                    for col,a in ((j,even),(2+j,square)):
                        sums[B][col]+=(scale*a.numerator+a.denominator-1)//a.denominator
print('active', len(by), 'hits', sum(map(len,by.values())), 'exceptions', exceptions)
for B,s in sums.items(): print(B, s, [v/scale for v in s])

assert len(by)==5123 and sum(map(len,by.values()))==11894 and not exceptions
assert sums[1000000]==[1771258943340,1670018428494,1788561418138,1686299172904]

class OriginalRing(old.Ring):
    def ladder(self,r):
        S=(self.sub(self.one,self.t),self.one)
        P,Q=(self.one,self.zero),S
        for bit in bin(r)[2:]:
            C=self.diff(P,Q,S)
            if bit=="0": P,Q=self.dbl(P),C
            else: P,Q=C,self.dbl(Q)
        return P
w=old.eds(300)
gs=[]
for r in range(1,301):
    a=old.strip(abs(w[r]),2*3*23)
    for q in old.divisors_prime(r): a=old.strip(a,abs(w[r//q]))
    if a==1: continue
    ring=OriginalRing(a)
    x,z=ring.ladder(r)
    g=gcd(a,ring.norm(z))
    if g!=1: gs.append((r,g))
print('original order sieve',gs)
assert gs==[(32,2113),(36,229),(39,83),(51,547),(72,4073),(84,149),(92,35657),(96,173),(136,1151),(156,2141),(163,307),(196,397),(202,1601),(220,2269),(227,467),(265,2063),(280,557),(288,541),(292,9281)]
assert max(g for r,g in gs)==35657
assert all(not any(g%(k*k)==0 for k in range(2,isqrt(g)+1)) for r,g in gs)
old.height_certificate()
log10lo=2*sum((F(9,11)**(2*k+1)/(2*k+1) for k in range(100)),F(0))
assert F(sums[1000000][1],scale)+F(480,1000)/(6*log10lo)<F(364136,10000000)
print('PASS: original regular even bias and all-prime small-order exclusion')
