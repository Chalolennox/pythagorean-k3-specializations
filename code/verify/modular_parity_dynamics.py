#!/usr/bin/env python3
"""Standalone modular parity dynamics for J:y²=x³-2x²+2x, P=(1,1).
Python 3 + SymPy. No factorization of orbit integers, no rational orbit construction.
Polynomial gcd/factorization over F_p finds degree-six roots; group BSGS finds
all eligible hit classes. Results are exact for the prime cutoff, not global signs.
Run: python modular_parity_dynamics.py --bound 100000 --n 100000
"""
import argparse
import csv
from math import isqrt
from time import perf_counter
from sympy import primerange, sqrt_mod, ZZ
from sympy.polys.galoistools import gf_pow_mod, gf_gcd, gf_sub, gf_factor

D=[1,0,-30,0,-24,0,-1]

def eligible_points(p):
    f=[a%p for a in D]
    # gcd(D, t^p-t) selects exactly the distinct rational roots.
    h=gf_gcd(f,gf_sub(gf_pow_mod([1,0],p,f,p,ZZ),[1,0],p,ZZ),p,ZZ)
    if len(h)<=1:return set()
    targets=set()
    for fac,_ in gf_factor(h,p,ZZ)[1]:
        assert len(fac)==2
        t=(-int(fac[1])*pow(int(fac[0]),-1,p))%p
        c=2*t*(1-t*t)%p
        assert (t**6-30*t**4-24*t*t-1)%p==0 and c
        if pow(c,(p-1)//2,p)!=1:continue
        x=(1-t)%p;s=(1+t*t)%p
        # P is in the dual-isogeny image: both square classes are trivial.
        if pow(x,(p-1)//2,p)!=1 or pow(s,(p-1)//2,p)!=1:continue
        y2=x*(x*x-2*x+2)%p
        for y in sqrt_mod(y2,p,all_roots=True):targets.add((x,int(y)))
    return targets

def hit_classes(p,targets):
    P=(1,1)
    def add(A,B):
        if A is None:return B
        if B is None:return A
        x,y=A;u,v=B
        if x==u:
            if (y+v)%p==0:return None
            s=(3*x*x-4*x+2)*pow(2*y,-1,p)%p
        else:s=(v-y)*pow((u-x)%p,-1,p)%p
        w=(s*s+2-x-u)%p
        return w,(s*(x-w)-y)%p
    def neg(A):return None if A is None else (A[0],-A[1]%p)
    # Hasse upper bound, m^2 >= #J(F_p).
    U=p+1+isqrt(4*p);m=isqrt(U)+1
    baby={None:0};cur=None
    for j in range(1,m+1):
        cur=add(cur,P)
        if cur is None:
            return j,{baby[T] for T in targets if T in baby}
        if j<m:baby[cur]=j
    step=cur;giant=step
    for i in range(1,m+1):
        if giant in baby:
            d=i*m-baby[giant];break
        giant=add(giant,step)
    else:raise AssertionError('order not found')
    # first collision yields exact order, since d > m and earlier blocks
    # contain every positive integer below d (and no multiple of the order).
    hits=set();back=neg(step)
    for T in targets:
        cur=T
        for i in range((d-1)//m+1):
            j=baby.get(cur)
            if j is not None:
                hits.add((i*m+j)%d);break
            cur=add(cur,back)
    assert 0 not in hits and all((-h)%d in hits for h in hits)
    return d,hits

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--bound',type=int,default=20000)
    ap.add_argument('--n',type=int,default=100000)
    ap.add_argument('--start',type=int,default=1000,help='first centre for statistics; not a claimed H-minus onset')
    ap.add_argument('--csv',default=None,help='optional index-wise output at final cutoff')
    a=ap.parse_args(); B,N,L=a.bound,a.n,a.start
    assert B>=5 and 2<=L<N
    counts=[0]*(N+1);checked=active=0;last=None;start=perf_counter()
    marks=sorted(set([b for b in (100,1000,10000,20000,50000,100000,200000,500000,1000000) if b<B]+[B]))
    def report(b):
        nonlocal last
        # g is the XOR of adjacent same-parity states, not a fresh random sign.
        bits=bytearray(c&1 for c in counts)
        M=N-L;trans=[0]*4;flips=0
        for n in range(L,N):
            i,j=bits[n-1],bits[n+1];trans[2*i+j]+=1;flips+=i^j
        tail=sum(1-bits[n] for n in range(L,N+1))
        diff='-' if last is None else str(sum(x!=y for x,y in zip(bits[L:],last[L:])))
        print(f'B={b} primes={checked} active={active} centres={M} mean_eligible={sum(counts[L:])/(M+1):.6f} tail_odd={tail}/{M+1} ({tail/(M+1):.6f}) forcing_ones={flips}/{M} ({flips/M:.6f}) 00/01/10/11={trans} changed_since_last={diff}',flush=True)
        # Test the full hypothetical tail dynamics by induction on both branches.
        r0,r1=1^bits[L-1],1^bits[L]
        for n in range(L,N):
            g=bits[n-1]^bits[n+1];r2=r0^g
            assert r2==(1^bits[n+1]);r0,r1=r1,r2
        last=bits
    mi=0
    for p0 in primerange(5,B+1):
        p=int(p0)
        while mi<len(marks) and marks[mi]<p:report(marks[mi]);mi+=1
        checked+=1;T=eligible_points(p)
        if not T:continue
        d,hits=hit_classes(p,T)
        if not hits:continue
        active+=1
        # Existing F.57(f) gap-two theorem predicts no common eligible prime.
        assert not (hits & {(h+2)%d for h in hits}), (p,d,hits)
        for h in hits:
            for n in range(h,N+1,d):counts[n]+=1
    while mi<len(marks):report(marks[mi]);mi+=1
    if a.csv:
        with open(a.csv,'w',newline='') as f:
            w=csv.writer(f);w.writerow(['n','eligible_count_le_B','e_B','required_tail_under_Hminus','g_B'])
            for n in range(1,N+1):
                w.writerow([n,counts[n],counts[n]&1,1^(counts[n]&1),((counts[n-1]^counts[n+1])&1) if 2<=n<N else ''])
    print(f'PASS finite cutoff only; no large integer factorization. wall={perf_counter()-start:.3f}s',flush=True)
if __name__=='__main__':main()
