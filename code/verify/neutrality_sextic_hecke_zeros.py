"""Replay of numerical degree-three Hecke zero search. Requires NumPy, SciPy, SymPy.
Run with full-circle root CSV (gzip): python neutrality_sextic_hecke_zeros.py circle_roots_30m.csv.gz
No certified truncation/quadrature error or complete zero count.
"""
import numpy as np, math, gzip, csv, sys
from scipy.special import loggamma
from scipy.optimize import brentq
from sympy import primerange, Poly, symbols, factor_list
from sympy.polys.numberfields import round_two,prime_decomp
from collections import Counter
x=symbols('x'); D=Poly(x**6-30*x**4-24*x*x-1,x); C=Poly(x**3-6*x-3,x)
def coefficients(N,rootfile):
    counts=Counter()
    with gzip.open(rootfile,'rt') as f:
        for row in csv.DictReader(f):
            p=int(row['p'])
            if p>N:break
            counts[p]+=1
    out=np.ones(N+1,dtype=np.int64);out[0]=0
    ram={}
    for f,d0 in [(D,24681024),(C,621)]:
        Z,d=round_two(f);assert d==d0
        for p in [2,3,23]:ram[f,p]=[a.f for a in prime_decomp(p,ZK=Z,dK=d)]
    for p in primerange(2,N+1):
        if p*p>N and p not in (2,3,23):
            r=counts[p]
            nr=1 if pow(621%p,(p-1)//2,p)==p-1 else 3 if r else 0
            out[p::p]*=r-nr
            continue
        def deg(f):return ram[f,p] if (f,p) in ram else [a.degree() for a,e in factor_list(f,modulus=p)[1] for _ in range(e)]
        a,b=deg(D),deg(C)
        if p not in (2,3,23):assert a.count(1)==counts[p]
        jmax=0;pp=p
        while pp<=N:jmax+=1;pp*=p
        v=[1]+[0]*jmax
        for f in b:
            for j in range(jmax,f-1,-1):v[j]-=v[j-f]
        for f in a:
            for j in range(f,jmax+1):v[j]+=v[j-f]
        pp=p
        for j in range(1,jmax+1):
            ids=np.arange(pp,N+1,pp);ids=ids[ids%(pp*p)!=0];out[ids]*=v[j];pp*=p
    return out
def calculate(a,theta,c,Nfft,Tmax,L=64.,order=12):
    h=L/Nfft;n=np.flatnonzero(a);n=n[n>0];y=np.log(n)/h;base=np.floor(y).astype(np.int64)-(order//2-1);f=y-base
    buf=np.zeros(Nfft)
    for k in range(order):
        w=np.ones(len(n))
        for j in range(order):
            if j!=k:w*=(f-j)/(k-j)
        np.add.at(buf,(base+k)%Nfft,w*a[n]*n.astype(float)**(-c))
    t=2*np.pi*np.fft.fftfreq(Nfft,d=h);s=c+1j*t
    logg=s*np.log(np.sqrt(39744)/np.pi**1.5)+loggamma(s/2)+2*loggamma((s+1)/2)+theta*t
    G=np.exp(logg)*np.fft.fft(buf);F=np.fft.fft(G)/L
    u=np.arange(0,15,h);v=F[:len(u)]*np.exp(-(c-.5)*(u+1j*theta));v[0]/=2
    def z(t):return float(2*h*np.real(np.dot(v,np.exp(1j*t*u))))
    ts=np.arange(0,Tmax+.001,.04);vals=np.array([z(t) for t in ts]);r=[]
    for i in range(len(ts)-1):
        if vals[i]*vals[i+1]<0:r.append(brentq(z,ts[i],ts[i+1],xtol=1e-10))
    print('theta,c,Nfft,Tmax,roots,z0',theta,c,Nfft,Tmax,len(r),z(0),flush=True)
    return np.array(r)
if __name__=='__main__':
    a=coefficients(1500000,sys.argv[1])
    r=calculate(a,2.32,1.35,131072,240);s=calculate(a,2.325,1.25,262144,240)
    assert len(r)==len(s)==707 and max(abs(r-s))<1e-7
    print('maximum disagreement',max(abs(r-s)))
    with open('sextic_hecke_zero_ordinates.csv','w') as f:
        w=csv.writer(f);w.writerow(['index','approx_ordinate','comparison_ordinate']);w.writerows((j+1,f'{b:.11f}',f'{a:.11f}') for j,(a,b) in enumerate(zip(r,s)))
