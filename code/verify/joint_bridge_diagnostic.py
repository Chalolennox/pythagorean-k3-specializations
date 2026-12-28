#!/usr/bin/env python3
"""Joint bridge, distinct and multiplicity parity, on archived exact hit classes.
Requires numpy and archived jacobi_parity_control.py/modular_parity_dynamics.py.
No global root-number inference. Counts include both endpoints as indicated.
"""
import argparse, hashlib, zipfile, math
import numpy as np
from jacobi_parity_control import modF,dval

def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('archive');ap.add_argument('--n',type=int,default=1000000);ap.add_argument('--start',type=int,default=1000);a=ap.parse_args();N,L=a.n,a.start
    assert 2<=L<N
    rows=[]
    with zipfile.ZipFile(a.archive) as z:
        assert z.testzip() is None
        manifest=[l.split() for l in z.read('SHA256SUMS.txt').decode().splitlines() if l.strip()]
        for sha,name in manifest:
            raw=z.read(name);assert hashlib.sha256(raw).hexdigest()==sha
            if not name.startswith('parity_hits_'):continue
            for l in raw.splitlines():
                p,r,ne,*s=map(int,l.split());e=s[:ne];nj=s[ne];j=s[ne+1:];assert len(j)==nj and len(set(e+j))==ne+nj and all(0<h<r for h in e+j);rows.append((p,r,e,j))
    rows.sort();assert len(rows)==len({v[0] for v in rows});print('PASS archive hashes',len(manifest),'active primes',len(rows),flush=True)
    E=np.zeros(N+1,dtype=np.uint8);J=E.copy();CE=E.copy();CJ=E.copy();v2=[0,0];v3=[0,0];marks=iter((200000,1000000,5000000,10000000,30000000));mark=next(marks,None);model=1.;state_model=1.
    eps=np.where(np.isin(np.arange(L,N+1)%6,[0,1,5]),1,-1);idx=np.arange(L,N);K=np.where(idx%3==0,1,-1)
    def sign(a):return 1-2*a.astype(np.int8)
    def gap(a):return sign(a[L-1:N-1]^a[L+1:N+1])
    def report(B):
        D=E^J;Z=D^CJ;Lam=D^CE^CJ
        print('B',B,'states',N-L+1,'centres',N-L,'v2 E/J',v2,'v3 E/J',v3,flush=True)
        for label,b in [('distinct',D),('joint',Z),('liouville',Lam)]:
            s=sign(b[L:]);g=gap(b)
            print(label,'state_mean',f'{s.mean():.9f}','eps_alignment',f'{(s*eps).mean():.9f}','gap2',f'{g.mean():.9f}','K_alignment',f'{(g*K).mean():.9f}','mod6 means',*[f'{s[np.arange(L,N+1)%6==c].mean():.9f}' for c in range(6)],flush=True)
        print('correction state E/J',f'{CE[L:].mean():.9f}',f'{CJ[L:].mean():.9f}','correction gap E/J',f'{(gap(CE)==-1).mean():.9f}',f'{(gap(CJ)==-1).mean():.9f}','distinct model state/gap',f'{state_model:.9f}',f'{model:.9f}',flush=True)
    for p,r,e,j in rows:
        while mark is not None and mark<p:report(mark);mark=next(marks,None)
        S=set(e+j);state_model*=1-2*len(S)/r;model*=1-2*len({(h+1)%r for h in S}^{(h-1)%r for h in S})/r
        if not any(h<=N for h in e+j):continue
        vf,tv=modF(p,2);checks={2:vf}
        for k,(hs,b,c) in enumerate(((e,E,CE),(j,J,CJ))):
            for h in hs:
                if h>N:continue
                b[h::r]^=1
                if h+r>N:
                    if vf(h):continue
                    first=h;stride=r
                else:
                    t0,t1=tv(h),tv(h+r);assert (t1-t0)%p==0
                    a0=dval(t0,p*p)//p;a1=(dval(t1,p*p)//p-a0)%p
                    assert dval(t0,p*p)%p==0 and (dval(tv(h+2*r),p*p)//p-a0-2*a1)%p==0
                    if a1:first=h+(-a0*pow(a1,-1,p)%p)*r;stride=p*r
                    elif a0:continue
                    else:first=h;stride=r
                if first>N:continue
                c[first::stride]^=1;v2[k]+=(N-first)//stride+1
                for n in range(first,N+1,stride):
                    assert vf(n)==0
                    l=3
                    while True:
                        if l not in checks:checks[l]=modF(p,l)[0]
                        if checks[l](n):break
                        c[n]^=1
                        if l==3:v3[k]+=1
                        l+=1
    while mark is not None:report(mark);mark=next(marks,None)
    print('PASS finite-cutoff signs; no unrestricted factorization or parity inference')
if __name__=='__main__':main()
