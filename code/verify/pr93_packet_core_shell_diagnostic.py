"""Reproduce prime-cutoff packet and core/shell diagnostics.
Python 3, numpy, SymPy, g++; run from any directory.
Outputs are finite-model diagnostics, NOT full sign or packet estimates.
"""
import numpy as np, csv, subprocess, sys
from collections import defaultdict
from math import gcd
from sympy import primerange, factorint
from functools import lru_cache
from pathlib import Path
src=Path(__file__).resolve().parent
base=Path(sys.argv[1] if len(sys.argv)>1 else '/tmp/pr93_packets').resolve()
base.mkdir(parents=True,exist_ok=True)
def run_scan(source,exe,out):
    subprocess.run(['g++','-O3','-std=c++17',str(source),'-o',str(exe)],check=True)
    with out.open('w') as f:subprocess.run([str(exe),'1000000'],stdout=f,check=True)
run_scan(src/'pr93_packet_cutoff.cpp',base/'ordinary',base/'pr93_packet_cutoff.csv')
# Reuse repository's exact polynomial-root and BSGS scanner, as in pr93_split_cubic_clock.py.
s=(src/'pr93_companion_cutoff_bsgs.cpp').read_text()
assert 'if(eligible(u)){' in s and 'label(u)}' in s
s=s.replace('if(eligible(u)){','if(chi(69%p)==1){').replace('label(u)}','eligible(u)?1:0}')
(base/'split.cpp').write_text(s)
run_scan(base/'split.cpp',base/'split',base/'pr93_packet_split_scan.csv')
rows=[tuple(map(int,r)) for r in list(csv.reader(open(base/'pr93_packet_cutoff.csv')))[1:]]
assert len(rows)==78496 and sum(r[3] for r in rows)==0
split=[tuple(map(int,r[:3])) for r in list(csv.reader(open(base/'pr93_packet_split_scan.csv')))[1:]]
assert len(split)==11918 and len({r[0] for r in split})==3831
@lru_cache(None)
def fac(n):return tuple((int(p),int(e)) for p,e in factorint(n).items())
S=65536; qs=[int(q) for q in primerange(7,200) if q!=17]; ps=[int(p) for p in primerange(2,200)];cuts=(10000,100000,1000000)
rng=np.random.default_rng(17093);v={p:rng.geometric(1-1/p,size=S).astype(np.int16)-1 for p in ps}
@lru_cache(maxsize=128)
def masks(q,d,odd):
    z=np.ones(S,dtype=bool)
    for p,e in fac(d):
        if odd and p==2:return np.zeros(S,dtype=bool)
        z &= v[p]>=e
    return z
def model(cut):
    R=defaultdict(int);K=defaultdict(int)
    for p,r,b,e,g,t in rows:
        if p>cut:break
        d=r if r%2 else r//2
        if gcd(d,85)==1:R[d]^=b^e
        if d%2 and gcd(d,510)==1:K[d]^=(b if r%2 else g)
    def grouped(H):
        out=defaultdict(list)
        for d,bit in H.items():
            if not bit or d<7:continue
            ff=fac(d);q,e=ff[-1]
            if q in qs and e==1:out[q].append(d//q)
        return out
    return grouped(R),grouped(K)
def evals(q,ds,odd=False):
    z=np.zeros(S,dtype=bool)
    for d in ds:z^=masks(q,d,odd)
    return z
signs={}
for cut in cuts:
    r,k=model(cut);results=[]
    for q in qs:
        x=evals(q,r[q]);y=evals(q,k[q]);xoc=evals(q,[d for d in r[q] if d%3],True)
        results.append((q,float(x.mean()),float(y.mean()),float(xoc.mean()),float((xoc^y).mean())))
        signs[cut,q]=(x,y,xoc)
    for lo,hi in [(7,31),(37,97),(101,199),(7,199)]:
        sel=[row for row in results if lo<=row[0]<=hi];wt=sum(1/row[0] for row in sel)
        print(cut,lo,hi,len(sel),*[round(sum(row[j]/row[0] for row in sel)/wt,5) for j in range(1,5)])
for a,b in zip(cuts,cuts[1:]):
    wt=sum(1/q for q in qs)
    print('cutoff disagreements',a,b,*[round(sum(np.mean(signs[a,q][j]^signs[b,q][j])/q for q in qs)/wt,5) for j in range(3)])
# True packet at 7 is zero on the masked kappa and common odd/3-free spectrum;
# this numerical assertion checks the opposite truncated value.
assert signs[1000000,7][1].all() and signs[1000000,7][2].all()
N=10_000_000
def clock(z,M,r,h):
    d=gcd(510,r)
    if (h-z)%d:return slice(0,0)
    period=r//d
    j=((h-z)//d*pow(510//d,-1,period))%period if period>1 else 0
    return slice(j,M,period)
def xy(n,m):
    def dbl(P):
        x,z=P;return ((x*x-2*z*z)**2%m,4*x*z*(x*x-2*x*z+2*z*z)%m)
    def add(P,Q):
        x,z=P;y,w=Q;return ((x*y-2*z*w)**2%m,(x*w-y*z)**2%m)
    P,Q=(1,0),(1,1)
    for bit in bin(n)[2:]:
        C=add(P,Q)
        if bit=='0':P,Q=dbl(P),C
        else:P,Q=C,dbl(Q)
    return P
def valbit(n,p):
    e=2
    while True:
        m=p**e;x,z=xy(n,m);assert z%p;u=(z-x)%m
        f=(u**6-30*u**4*z*z-24*u*u*z**4-z**6)%m
        assert f%p==0
        if f:
            v=0
            while f%p==0:v+=1;f//=p
            return v%2
        e+=1
for z in (163,463):
    M=(N-z)//510+1;ns=z+510*np.arange(M,dtype=np.int64);Q=np.zeros(M,dtype=bool);S=np.zeros(M,dtype=bool)
    prevQ=prevS=None;oi=si=count=higher=0
    for cut in cuts:
        while oi<len(rows) and rows[oi][0]<=cut:
            p,r,b,e,g,t=rows[oi];oi+=1
            if b^e:
                for h in (1,-1):Q[clock(z,M,r,h)]^=True
            if b:Q[clock(z,M,r,0)]^=True
            if g:Q[clock(z,M,r,r//2)]^=True
            if p%4==3:
                pp=p
                while pp*r<=N+1:
                    for h in (1,-1):Q[clock(z,M,pp*r,h)]^=True
                    pp*=p
        while si<len(split) and split[si][0]<=cut:
            p,r,h=split[si];si+=1;sl=clock(z,M,r,h)
            for j in range(sl.start,sl.stop,sl.step or 1):
                count+=1;b=valbit(int(ns[j]),p)
                if not b:higher+=1
                S[j]^=bool(b)
        w=1/ns;mis=Q^S
        print(z,cut,'N',M,'Qminus',round(Q.mean(),6),'Sminus',round(S.mean(),6),'mismatch',round(mis.mean(),6),'log_mismatch',round(np.dot(mis,w)/sum(w),6),'split hits',count,'even',higher)
        if prevQ is not None:
            dq=Q^prevQ;ds=S^prevS
            print('increments',round(dq.mean(),6),round(ds.mean(),6),round((dq^ds).mean(),6),'both',round((dq&ds).mean(),6),'cov',round((dq&ds).mean()-dq.mean()*ds.mean(),8))
            P=1-2*(prevQ^prevS).astype(int);V=1-2*(dq^ds).astype(int)
            print('core/shell means and signed covariance',round(P.mean(),6),round(V.mean(),6),round((P*V).mean()-P.mean()*V.mean(),6))
        prevQ=Q.copy();prevS=S.copy()
