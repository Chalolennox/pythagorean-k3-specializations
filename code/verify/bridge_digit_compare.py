#!/usr/bin/env python3
"""Compare finite prime products C and U on balanced exact 23-adic digits.
Requires numpy, sympy and archived jacobi_parity_control.py and modular_parity_dynamics.py.
Run in a directory containing the archive and these helpers.
Usage: python bridge_digit_compare.py parity_cutoff_30m_archive.zip 2000 5
"""
import sys, csv, hashlib, math, time, zipfile
from collections import defaultdict
import numpy as np
from jacobi_parity_control import modF, dval

def chi(x,p):
    z=pow(x%p,(p-1)//2,p)
    return 0 if z==0 else 1 if z==1 else -1

def vp(n,p):
    a=0
    while n%p==0:n//=p;a+=1
    return a

def load(path):
    rows=[]
    with zipfile.ZipFile(path) as z:
        assert z.testzip() is None
        manifest=[l.split() for l in z.read('SHA256SUMS.txt').decode().splitlines() if l.strip()]
        for sha,name in manifest:
            raw=z.read(name);assert hashlib.sha256(raw).hexdigest()==sha,name
            if not name.startswith('parity_hits_'):continue
            for l in raw.splitlines():
                p,r,ne,*s=map(int,l.split());nj=s[ne];E=s[:ne];J=s[ne+1:];assert len(J)==nj and len(set(E+J))==ne+nj
                assert all(0<h<r for h in E+J)
                rows.append((p,r,E,J,chi(69,p),vp(r,23)))
    rows.sort();assert len(rows)==len({x[0] for x in rows})==202601
    assert [x[0] for x in rows if x[0]<=23]==[23]
    print('PASS archive',len(manifest),'manifest entries',len(rows),'active rows; sha256',hashlib.sha256(open(path,'rb').read()).hexdigest(),flush=True)
    return [x for x in rows if x[0]>23]

def run(e,h,rows,K,marks,writer,dwriter):
    step=10*23**(e-1);m=23**(e+1);_,t=modF(23,e+1)
    rootdigits=[dval(t(h+step*j),m)//23**e for j in range(23)]
    assert sorted(rootdigits)==list(range(23))
    j0=next(j for j in range(3) if (h+step*j)%3==2)
    n0=h+step*j0; stride=3*step; T=23*stride
    digits=np.array([dval(t(n0+stride*j),m)//23**e for j in range(23)])
    assert sorted(digits.tolist())==list(range(23))
    good=np.tile(digits!=0,K//23)
    signs=np.tile(np.array([-chi(int(d),23) for d in digits],dtype=np.int8),K//23) # R, n=2 mod3
    assert signs[good].sum()==0
    C=np.zeros((2,K),dtype=np.uint8);U=C.copy();CH=C.copy();UH=C.copy()
    masses=np.zeros((3,23)); counts=np.zeros(3,dtype=int); compatible=np.zeros(3,dtype=int)
    i=0; checks=0;v2=0;v3=0; hits=0
    def report(B):
        nonlocal i
        mass=[float(a[digits!=0].mean()) for a in masses]
        print('depth',e,'B',B,'n0',n0,'stride',stride,'sample',int(good.sum()),'high prime counts C/split/eligible-transposition',counts.tolist(),'compatible',compatible.tolist(),'high distinct masses',mass,flush=True)
        for label,arr,union in [('C',C,CH),('U',U,UH)]:
            lo=1-2*arr[0].astype(np.int8);hi=1-2*arr[1].astype(np.int8);full=lo*hi
            rr=signs[good]; N=int(good.sum());corr=float(np.mean(rr*full[good]));lc=float(np.mean(rr*lo[good]));hc=float(np.mean(rr*hi[good]));unionrate=float(np.mean(union[1,good]));align=(-1)**e*corr
            writer.writerow([e,B,N,n0,stride,label,corr,lc,hc,unionrate,align,*counts,*compatible,*mass,checks,v2,v3])
            print(label,'R*all',f'{corr:.9f}','R*low',f'{lc:.9f}','R*high',f'{hc:.9f}','high negative union',f'{unionrate:.9f}','alignment with full C',f'{align:.9f}',flush=True)
            for j,d in enumerate(digits):
                if not d:continue
                ix=np.arange(j,K,23);dwriter.writerow([e,B,label,int(d),int(signs[j]),len(ix),float(full[ix].mean()),float(lo[ix].mean()),float(hi[ix].mean()),float(union[1,ix].mean()),*masses[:,j]])
        print('valuation checks',checks,'v>=2',v2,'v>=3',v3,'prime-index hits',hits,flush=True)
        i+=1
    for p,r,E,J,d,a in rows:
        while i<len(marks) and marks[i]<p:report(marks[i])
        high=int(a>=e);g=math.gcd(r,stride);r1=r//g; inv=pow(stride//g,-1,r1) if r1>1 else 0
        if high:
            pop=int(d==1);counts[pop]+=1
            if d==-1 and E:counts[2]+=1
            gT=math.gcd(r,T); got=[False,False,False]
            for hs,eligible in [(E,True),(J,False)]:
                for q in hs:
                    if (q-n0)%g:continue
                    k=((q-n0)//g*inv)%r1 if r1>1 else 0
                    assert r1%23==0
                    j=k%23
                    if not digits[j]:continue
                    masses[pop,j]+=gT/r;got[pop]=True
                    if d==-1 and eligible:masses[2,j]+=gT/r;got[2]=True
            compatible+=got
        f2=None
        for hs,eligible in [(E,True),(J,False)]:
            for q in hs:
                if (q-n0)%g:continue
                k0=((q-n0)//g*inv)%r1 if r1>1 else 0
                for k in range(k0,K,r1):
                    if not good[k]:continue
                    hits+=1
                    if d==1 and eligible:
                        U[high,k]^=1;UH[high,k]=1;continue
                    n=n0+stride*k
                    if f2 is None:f2=modF(p,2)[1]
                    val=1;checks+=1
                    if dval(f2(n),p*p)==0:
                        v2+=1;val=2
                        while dval(modF(p,val+1)[1](n),p**(val+1))==0:val+=1
                        if val>=3:v3+=1
                    if d==-1 and val%2:C[high,k]^=1;CH[high,k]=1
                    if (d==1 and val%2) or (eligible and val%2==0):U[high,k]^=1;UH[high,k]=1
    while i<len(marks):report(marks[i])
    return h+step*rootdigits.index(0)

def main():
    path=sys.argv[1];per=int(sys.argv[2]) if len(sys.argv)>2 else 2000;depth=int(sys.argv[3]) if len(sys.argv)>3 else 5
    start=time.monotonic();rows=load(path);h=2
    with open('digit_comparison.csv','w',newline='') as f,open('digit_detail.csv','w',newline='') as df:
        w=csv.writer(f);dw=csv.writer(df)
        w.writerow('depth cutoff sample n0 stride population corr_R_all corr_R_low corr_R_high high_negative_union align_full_C high_C_primes high_split_primes high_eligible_C_primes compatible_C_primes compatible_split_primes compatible_eligible_C_primes high_C_distinct_mass high_split_distinct_mass high_eligible_C_distinct_mass valuation_checks v_ge_2 v_ge_3'.split())
        dw.writerow('depth cutoff population normalized_digit R sample mean_all mean_low mean_high high_negative_union high_C_distinct_mass high_split_distinct_mass high_eligible_C_distinct_mass'.split())
        for e in range(1,depth+1):
            h=run(e,h,rows,23*per,[200000,1000000,5000000,30000000],w,dw);f.flush();df.flush()
    print('PASS finite comparison; seconds',round(time.monotonic()-start,3),flush=True)
if __name__=='__main__':main()
