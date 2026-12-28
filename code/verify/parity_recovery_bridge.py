#!/usr/bin/env python3
"""Replays exact joint hit-class files produced by parity_cutoff_scan.cpp.
Uses original modular division-polynomial evaluator for valuation corrections.
No factoring of rational orbit integers. Indices 1..N, centres start..N-1.
"""
import argparse, time, math
import numpy as np
from jacobi_parity_control import modF, dval

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('files',nargs='+',help='ascending nonoverlapping files of exact hit classes')
    ap.add_argument('--n',type=int,default=1000000)
    ap.add_argument('--start',type=int,default=1000)
    ap.add_argument('--marks',default='100,1000,10000,20000,50000,100000,200000,500000,1000000,2000000,3000000,5000000,10000000,20000000,30000000,50000000,100000000')
    ap.add_argument('--bound',type=int,required=True)
    a=ap.parse_args();N,L,B=a.n,a.start,a.bound
    assert 2<=L<N
    marks=sorted(set(int(b) for b in a.marks.split(',') if int(b)<B)|{B});i=0
    E=np.zeros(N+1,dtype=np.uint8);J=E.copy();K=E.copy()
    oldE=E.copy();oldJ=J.copy()
    activeE=activeJ=v2=v3=0;massE=massJ=0.;modelE=modelJ=1.;lastp=0
    start=time.perf_counter()
    def gap(bits):return 1-2*(bits[L-1:N-1]^bits[L+1:N+1]).astype(np.int8)
    def cov(a,b):return float(np.mean(a*b)-np.mean(a)*np.mean(b))
    idx=np.arange(L,N); fullJ=np.where(idx%3==0,1,-1).astype(np.int8)
    states=np.arange(L,N+1); eps=np.where(np.isin(states%6,[0,1,5]),1,-1)
    def report(b):
        ge,gj=gap(E),gap(J); mix=ge*gj; demod=fullJ*mix
        print(f'B={b} E={ge.mean():.9f} J={gj.mean():.9f} mixed={mix.mean():.9f} demod_mixed={demod.mean():.9f} required_tail_agreement={(demod==1).mean():.9f}',flush=True)
        for c in range(3):
            m=idx%3==c
            print('mod3',c,'E',ge[m].mean(),'J',gj[m].mean(),'mixed',mix[m].mean(),'required_agree',(demod[m]==1).mean(),flush=True)
        er=1^E[L:]; jr=(1-2*J[L:].astype(np.int8)!=eps).astype(np.uint8)
        counts=np.bincount(2*er+jr,minlength=4)
        print('conditional residual states E,J 00/01/10/11',counts.tolist(),'min distinct tail incidences',int((er+jr).sum()),'v2/v3',v2,v3,flush=True)
        print('identical omitted forcing signs would imply flip fraction', (demod==-1).mean(),flush=True)
    for filename in a.files:
        with open(filename) as f:
            for line in f:
                p,r,ne,*s=map(int,line.split());e=s[:ne];nj=s[ne];j=s[ne+1:];assert len(j)==nj and p>lastp;lastp=p
                if p>B:break
                while i<len(marks) and marks[i]<p:report(marks[i]);i+=1
                if e:
                    activeE+=1;massE+=ne/r;modelE*=1-4*ne/r
                    assert not(set(e)&{(h+2)%r for h in e})
                    for h in e:E[h::r]^=1
                if not j:continue
                activeJ+=1;massJ+=nj/r
                # Allow ineligible gap-two overlaps (if any) exactly.
                modelJ*=1-2*len({(h+1)%r for h in j}^{(h-1)%r for h in j})/r
                js=[h for h in j if h<=N]
                if not js:continue
                vf,tv=modF(p,2);checks={2:vf}
                for h in js:
                    J[h::r]^=1;K[h::r]^=1
                    if h+r>N:
                        if vf(h):continue
                        first=h;stride=r
                    else:
                        t0=tv(h);t1=tv(h+r);assert (t1-t0)%p==0
                        a0=dval(t0,p*p)//p;a1=(dval(t1,p*p)//p-a0)%p
                        assert dval(t0,p*p)%p==0
                        assert (dval(tv(h+2*r),p*p)//p-a0-2*a1)%p==0
                        if a1:first=h+(-a0*pow(a1,-1,p)%p)*r;stride=p*r
                        elif a0:continue
                        else:first=h;stride=r
                    if first>N:continue
                    J[first::stride]^=1;v2+=(N-first)//stride+1
                    for n in range(first,N+1,stride):
                        assert checks[2](n)==0
                        k=3
                        while True:
                            if k not in checks:checks[k]=modF(p,k)[0]
                            if checks[k](n):break
                            J[n]^=1
                            if k==3:v3+=1
                            k+=1
    while i<len(marks):report(marks[i]);i+=1
    print('PASS. Exact finite-cutoff parity; no global root-number inference.',flush=True)
if __name__=='__main__':main()
