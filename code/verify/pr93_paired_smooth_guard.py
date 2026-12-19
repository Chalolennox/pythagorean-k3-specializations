"""Replay protected-pair diagnostic after pr93_packet_core_shell_diagnostic.py.
Usage: python pr93_paired_smooth_guard.py /path/to/generated/CSV/directory
The existing paired replay supplies finite signs, not full arithmetic.
"""
import runpy,sys
from pathlib import Path
import numpy as np
from math import log,gcd
from sympy import divisors
D=runpy.run_path(str(Path(__file__).with_name('pr93_paired_shell_chunk.py')))
results=D['results'];N=D['N'];cuts=D['cuts']
s=np.ones(N+2,dtype=bool);s[:2]=False
for p in range(2,int((N+1)**.5)+1):
    if s[p]:s[p*p::p]=False
qs=np.flatnonzero(s);lp=np.zeros(N+2,dtype=np.int32)
for p in qs[qs>int(N**.85)]:lp[p::p]=p
sq=np.zeros(N+2,dtype=bool)
for p in qs[(qs>1000)&(qs<=int((N+1)**.5))]:sq[p*p::p*p]=True
expected={300:(19607,8063,4032,2015),3360:(19601,8168,4061,2044),360360:(18901,8011,4005,1992)}
for h in (300,3360,360360):
    j=(h-300)//510;L=min(len(results[163,cuts[0]]),len(results[463,cuts[0]]))-j
    n=163+510*np.arange(L,dtype=np.int64);m=n+h
    forms=(n,(n-1)//2,(n+1)//2,m,(m-1)//2,(m+1)//2)
    largest=np.maximum.reduce([lp[f] for f in forms])
    A=results[163,100000][:L];B=results[463,100000][j:j+L]
    C=results[163,1000000][:L];E=results[463,1000000][j:j+L]
    agree=(A^C)==(B^E);flip=A^B
    for alpha in (.86,.9,.95,.995):
        ok=largest<=int(N**alpha);good=ok&agree&flip
        assert ((C^E)[good]).all()
        print('smooth',h,alpha,L,int(ok.sum()),int((ok&agree).sum()),int(good.sum()))
    ok=largest<=int(N**.86)
    for f in forms:ok&=(f%1024!=0)&(~sq[f])
    row=(L,int(ok.sum()),int((ok&agree).sum()),int((ok&flip&agree).sum()))
    assert row==expected[h];print('combined guard',h,row)
    for v in (n[ok],m[ok]):
        k=(v-1)//2;d=k+k%2
        assert np.all(d%2==0) and np.all(d%5!=0) and np.all(d%17!=0)
        assert np.all(lp[d]<=int(N**.86)) and np.all(d%1024!=0) and not np.any(sq[d])
    if h==300:
        # Abstract interpolation on smooth-only guard. Keep all odd rho,
        # kappa and low coefficients fixed; this is NOT an EDS realization.
        guard=largest<=int(N**.86)
        wanted=sorted(zip(np.concatenate((n[guard],m[guard])).tolist(),
            np.concatenate((A[guard],B[guard])).tolist()))
        rho={3:1,13:1};kap={3:1,11:1};assigned=0
        def folded(v):
            k=(v-1)//2
            return (sum(rho.get(int(d),0) for d in divisors(k))+
                    sum(rho.get(int(d),0) for d in divisors(k+1))+
                    sum(kap.get(int(d),0) for d in divisors(v)))%2
        for v,t in wanted:
            k=(v-1)//2;d=k+k%2
            assert d>32 and d%2==0 and gcd(d,85)==1 and d not in rho
            if folded(v)!=t:rho[d]=1;assigned+=1
        assert all(folded(v)==t for v,t in wanted)
        assert (len(wanted),assigned)==(16192,7960)
        print('abstract interpolation',len(wanted),assigned,'PASS, not EDS bits')
print('asymptotic combined reversal bound',1-6*log(1/.86)-4/1024-6/1000-(.011821169+1/547))
