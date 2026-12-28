#!/usr/bin/env python3
"""Diagnose finite-prime gap-two parity correlations. Python 3, NumPy, SymPy.
Requires modular_parity_dynamics.py in the same directory (archived in PR92).
No claims about omitted prime contributions. No large integer factorization.
"""
import argparse, math, time
import numpy as np
from sympy import primerange
from modular_parity_dynamics import eligible_points, hit_classes

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--bound',type=int,default=200000)
    ap.add_argument('--n',type=int,default=1000000)
    ap.add_argument('--start',type=int,default=1000)
    a=ap.parse_args(); B,N,L=a.bound,a.n,a.start
    assert B>=83 and 2<=L<N
    x=np.zeros(N+1,dtype=np.uint8); prev=x.copy(); prime83=x.copy(); linked=x.copy(); coprime=x.copy()
    M=N-L; marks=sorted(set([b for b in (100,1000,10000,20000,50000,100000,200000,1000000) if b<B]+[B])); i=0
    model_b=model_c=1.; mass=0.; sumsq=0.; active=0; start=time.perf_counter(); modcounts={1:0,3:0,13:0,39:0}; modmass={g:0. for g in modcounts}; modlink={g:np.zeros(N+1,dtype=np.uint8) for g in modcounts}
    def sign(y):return 1-2*y.astype(np.int8)
    def g(y):return sign(y[L-1:N-1]^y[L+1:N+1])
    def report(b):
        nonlocal prev
        v=sign(x[L:N]); w=sign(x[L+1:N+1]); l=sign(x[L-1:N-1]); C=float(np.mean(l*w)); bias=float((np.mean(l)+np.mean(w))/2); cov=C-float(np.mean(l)*np.mean(w)); old=g(prev); band=g(x^prev); new=g(x)
        assert np.array_equal(old*band,new)
        bandcov=C-float(old.mean()*band.mean()); denom=float(old.std()*band.std()); corr=bandcov/denom if denom else float('nan')
        print(f'B={b:7d} active={active:5d} mass={mass:.9f} sumsq={sumsq:.9f} bias={bias:.9f} C={C:.9f} lag_cov={cov:.9f} model_bias={model_b:.9f} model_C={model_c:.9f} C/model={C/model_c:.9f} band_cov={bandcov:.9f} band_corr={corr:.9f} band_bias={band.mean():.9f}',flush=True)
        prev=x.copy()
    for p in primerange(5,B+1):
        p=int(p)
        while i<len(marks) and marks[i]<p:report(marks[i]);i+=1
        T=eligible_points(p)
        if not T:continue
        r,hs=hit_classes(p,T)
        if not hs:continue
        assert not(hs & {(h+2)%r for h in hs})
        c=len(hs)/r; mass+=c; sumsq+=c*c; model_b*=1-2*c;model_c*=1-4*c;active+=1
        assert c<.25
        if p==83: print('83',r,sorted(hs),flush=True)
        gr=math.gcd(r,39)
        if p!=83:modcounts[gr]+=1;modmass[gr]+=c
        for h in hs:
            x[h::r]^=1
            if p==83:prime83[h::r]^=1
            elif gr==1:coprime[h::r]^=1
            else:linked[h::r]^=1
            if p!=83:modlink[gr][h::r]^=1
    while i<len(marks):report(marks[i]);i+=1
    assert np.array_equal(x,prime83^coprime^linked)
    mask=g(prime83)==-1
    for name,y in [('coprime',coprime),('linked',linked),('all other',coprime^linked)]+[(f'gcd={d}',modlink[d]) for d in (1,3,13,39)]:
        z=g(y)==-1; pin=float(z[mask].mean());pout=float(z[~mask].mean());print(name,'forcing inside',pin,'outside',pout,'difference',pin-pout,flush=True)
    print('counts excluding 83',modcounts,'mean masses',modmass,flush=True)
    print('PASS finite cutoff; wall',time.perf_counter()-start,flush=True)
if __name__=='__main__':main()
