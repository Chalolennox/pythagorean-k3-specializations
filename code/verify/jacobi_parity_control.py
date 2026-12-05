#!/usr/bin/env python3
"""Exact Jacobi-parity control; depends on modular_parity_dynamics.py, numpy, sympy.
Uses the canonical F.53 full Jacobi law, not any claim about global root numbers.
No large integer factorization. First lift uses formal group modulo p^2.
"""
import argparse,time
from functools import lru_cache
import numpy as np
from sympy import primerange,sqrt_mod,ZZ
from sympy.polys.galoistools import gf_pow_mod,gf_gcd,gf_sub,gf_factor
from modular_parity_dynamics import hit_classes,D

def targets(p):
    f=[a%p for a in D]; h=gf_gcd(f,gf_sub(gf_pow_mod([1,0],p,f,p,ZZ),[1,0],p,ZZ),p,ZZ)
    if len(h)<=1:return set()
    out=set()
    for fac,_ in gf_factor(h,p,ZZ)[1]:
        assert len(fac)==2
        t=(-int(fac[1])*pow(int(fac[0]),-1,p))%p; c=2*t*(1-t*t)%p
        assert c
        if pow(c,(p-1)//2,p)!=p-1:continue
        x=(1-t)%p; s=(1+t*t)%p
        if pow(x,(p-1)//2,p)!=1 or pow(s,(p-1)//2,p)!=1:continue
        for y in sqrt_mod(x*(x*x-2*x+2)%p,p,all_roots=True):out.add((x,int(y)))
    return out

def modF(p,k):
    mod=p**k; inv2=pow(2,-1,mod)
    @lru_cache(None)
    def psi(n):
        if n<=4:return (0,1,2,3,-20)[n]%mod
        j=n//2
        if n%2:return (psi(j+2)*psi(j)**3-psi(j-1)*psi(j+1)**3)%mod
        return psi(j)*(psi(j+2)*psi(j-1)**2-psi(j-2)*psi(j+1)**2)*inv2%mod
    def val(n):
        u=psi(n-1)*psi(n+1)%mod;v=psi(n)**2%mod
        assert v%p!=0
        return (u**6-30*u**4*v**2-24*u*u*v**4-v**6)%mod
    def t(n):return psi(n-1)*psi(n+1)*pow(psi(n)**2,-1,mod)%mod
    return val,t

def dval(t,mod):return (t**6-30*t**4-24*t*t-1)%mod

def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--bound',type=int,default=20000);ap.add_argument('--n',type=int,default=100000);ap.add_argument('--start',type=int,default=1000);a=ap.parse_args()
    B,N,L=a.bound,a.n,a.start; assert 2<=L<N and B>=5
    bit=np.zeros(N+1,dtype=np.uint8);idx=np.arange(L-1,N+1);eps=np.where(np.isin(idx%6,[0,1,5]),1,-1).astype(np.int8);full=eps[:-2]*eps[2:]
    marks=sorted(set([b for b in (100,1000,10000,20000,50000,100000,200000) if b<B]+[B]));i=active=hits2=hits3=0;start=time.perf_counter()
    def report(b):
        s=1-2*bit[L-1:N+1].astype(np.int8);g=s[:-2]*s[2:];tail=full*g
        def cov(a,b):return float(np.mean(a*b)-np.mean(a)*np.mean(b))
        print(f'B={b} active={active} v>=2={hits2} v>=3={hits3} partial_mean={s.mean():.9f} full_mean={eps.mean():.9f} partial_gap={g.mean():.9f} full_gap={full.mean():.9f} tail_gap={tail.mean():.9f} cov_partial_tail={cov(g,tail):.9f} partial_full_cov={cov(g,full):.9f}',flush=True)
    for p in primerange(5,B+1):
        p=int(p)
        while i<len(marks) and marks[i]<p:report(marks[i]);i+=1
        T=targets(p)
        if not T:continue
        r,hs=hit_classes(p,T)
        if not hs:continue
        active+=1;vf,tv=modF(p,2)
        for h in hs:
            assert h>0
            if h>N:continue
            bit[h::r]^=1
            t0=tv(h);t1=tv(h+r);assert (t1-t0)%p==0
            assert dval(t0,p*p)%p==0
            a0=dval(t0,p*p)//p; a1=(dval(t1,p*p)//p-a0)%p
            assert (dval(tv(h+2*r),p*p)//p-a0-2*a1)%p==0
            if a1: first=h+(-a0*pow(a1,-1,p)%p)*r;stride=p*r
            elif a0:continue
            else:first=h;stride=r
            if first>N:continue
            bit[first::stride]^=1; hits2+=(N-first)//stride+1
            checks={2:vf}
            for n in range(first,N+1,stride):
                assert checks[2](n)==0
                k=3
                while True:
                    if k not in checks:checks[k]=modF(p,k)[0]
                    if checks[k](n):break
                    bit[n]^=1
                    if k==3:hits3+=1
                    k+=1
    while i<len(marks):report(marks[i]);i+=1
    print('PASS; finite-prime valuation parity; wall',time.perf_counter()-start,flush=True)
if __name__=='__main__':main()
