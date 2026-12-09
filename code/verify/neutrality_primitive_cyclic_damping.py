"""Run on the exact quotient CSV from neutrality_quotient_tail.cpp.
Uses the already certified quotient data; does not generate new primes.
"""
import csv,math,sys,collections
from functools import lru_cache
from math import gcd
@lru_cache(None)
def divisors(n):
    ds=[1];k=n;q=2
    while q*q<=k:
        if k%q==0:
            a=0
            while k%q==0:k//=q;a+=1
            ds=[d*q**j for d in ds for j in range(a+1)]
        q+=1 if q==2 else 2
    if k>1:ds=[d*q for d in ds for q in (1,k)]
    return tuple(sorted(ds))
@lru_cache(None)
def pf(n):
    return tuple(d for d in divisors(n)[1:] if len(divisors(d))==2)
def weight(q,m,b):
    p,N,d,I,x,y,e0,e1,cyclic,e,f,a,j0,i0,j1,i1=q
    m=gcd(m,I);order=(e0,e1)[b]
    if cyclic:return m if (I//m)%order==0 else 0
    j,i=(j0,i0) if b==0 else (j1,i1)
    h=gcd(e*f,e*m,f*m,a*m,m*m)
    return h if gcd(h,e*i,-a*i-f*j,m*i,m*j)==h else 0
rows=[tuple(map(int,row)) for row in csv.reader(open(sys.argv[1])) if row[0]!='p']
D=collections.defaultdict(lambda:[0,0,0,0])
zs=(0,.25,.5,1.,1.5,2.,3.)
cutoffs=(1000,10000,100000,1000000,3000000)
@lru_cache(None)
def coeffs(I,z):
    return tuple((e,e**(-z)*math.prod(-math.expm1(-z*math.log(l)) for l in pf(I//e))) for e in divisors(I))
results={B:[[0.0]*len(zs) for _ in range(2)] for B in cutoffs}
for q in rows:
    p,N,d,I,x,y,e0,e1,cyclic,e,f,a,*_=q
    mult=2 if y else 1
    for l in pf(I):
        if l<13 or l**4<=p or l**3>p*p:continue
        if not cyclic and gcd(e,f,a)%l==0:continue
        w=weight(q,l,0);assert w==weight(q,l,1) and w in (0,l)
        t=D[(p,l)];t[0]+=mult;t[1]+=mult*(w==l);t[2]+=mult*(w-1);t[3]=N
    ds=divisors(I);w=[{e:weight(q,e,b) for e in ds} for b in (0,1)]
    for k,z in enumerate(zs):
        coeff=coeffs(I,z);assert abs(math.fsum(c for e,c in coeff)-1)<1e-12
        for b in (0,1):
            v=math.fsum(c*w[b][e] for e,c in coeff)
            if z==0:assert v==w[b][I]
            assert -1e-10<=v<=I/q[6+b]+1e-8
            for B in cutoffs:
                if p<=B:results[B][b][k]+=mult*v/N
for (p,l),(C,A,c,N) in D.items():
    assert 0<C<=12 and c==l*A-C and c!=0
for lo,hi in [(0,100000),(100000,1000000),(1000000,2000000),(2000000,3000000),(1000000,3000000),(0,3000000)]:
    R=[(p,l,C,A,c,N) for (p,l),(C,A,c,N) in D.items() if lo<p<=hi]
    pos=math.fsum(c/N for p,l,C,A,c,N in R if c>0);neg=math.fsum(-c/N for p,l,C,A,c,N in R if c<0)
    print('cyclic window',lo,hi,len(R),sum(c>0 for p,l,C,A,c,N in R),sum(c<0 for p,l,C,A,c,N in R),sum(C for p,l,C,A,c,N in R),sum(A for p,l,C,A,c,N in R),pos,neg,pos-neg)
print('positive examples',sorted([(p,l,C,A,c,N) for (p,l),(C,A,c,N) in D.items() if c>0]))
print('max ell',max(l for p,l in D))
print('z values',zs)
for B in cutoffs:
    print('cutoff',B)
    for b in (0,1):print(b,[round(v-.5*math.log(math.log(B)),10) for v in results[B][b]])
