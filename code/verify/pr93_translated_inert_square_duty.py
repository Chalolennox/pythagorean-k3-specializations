"""Exact inert even-depth duties on Q_k=(864k+3)P+T for an inert-root CSV.
All finite p-adic depth tests; not a bound for the all-prime tail.
"""
import sys,csv
from fractions import Fraction
def xy(n,m):
    def dbl(P):
        x,z=P
        return (x*x-2*z*z)**2%m,4*x*z*(x*x-2*x*z+2*z*z)%m
    def diff(P,Q):
        x,z=P;y,w=Q
        return (x*y-2*z*w)**2%m,(x*w-y*z)**2%m
    P,Q=(1,0),(1,1)
    for b in bin(n)[2:]:
        C=diff(P,Q)
        if b=='0':P,Q=dbl(P),C
        else:P,Q=C,dbl(Q)
    return P
def D(t,m):return (t**6-30*t**4-24*t*t-1)%m
def t(k,m):
    x,z=xy(864*k+3,m)
    return (1-2*z*pow(x,-1,m))%m
rows={}
with open(sys.argv[1]) as f:
    for a in csv.DictReader(f):
        p,r,k=map(int,(a['p'],a['r'],a['k_mod_r']))
        assert p%4==3
        if p not in rows:rows[p]=(r,[])
        assert rows[p][0]==r
        rows[p][1].append(k)
S=10**14
for X in [100,1000,10000,100000,1000000]:
    lower=upper=0; primes=hits=0; exceptions=[]
    for p,(r,hs) in rows.items():
        if p>X:continue
        x,z=xy(864*r,p**3); assert x%p and z%(p*p)==0
        regular=(z%p**3!=0)
        good=True
        for k in hs:
            m=p*p
            a=t(k,m);b=t(k+r,m)
            assert D(a,p)==0 and a%p==b%p
            if (6*a**5-120*a**3-48*a)%p==0 or (D(b,m)-D(a,m))%m==0:good=False
        if not regular or not good:
            exceptions.append((p,r,len(hs),regular,good))
            continue
        primes+=1;hits+=len(hs)
        n=len(hs);den=r*(p+1)
        lower+=S*n//den
        upper+=(S*n+den-1)//den
    print(X,'primes',primes,'hits',hits,'even duty upper',upper/S,'lower',lower/S,'exceptions',exceptions,flush=True)

from math import gcd
M=5*23*13*83
assert M==124085
for p in [23,83]:
    a=t(0,p*p)
    assert D(a,p*p)%p==0 and D(a,p*p)!=0
    assert t(M,p*p)==a
print('freeze modulus',M)
for X in [1000,10000,100000,1000000]:
    upper=0; nact=0; biggest=[]
    for p,(r,hs) in rows.items():
        if p>X or p in (23,83):continue
        g=gcd(M,r);c=sum(k%g==0 for k in hs)
        if c:
            den=r*(p+1)
            num=g*c
            upper+=(S*num+den-1)//den;nact+=1;biggest.append((Fraction(num,den),p,r,c,g))
    print('cylinder',X,'active',nact,'upper duty',upper/S,'top',[(p,r,c,g,float(v)) for v,p,r,c,g in sorted(biggest,reverse=True)[:6]],flush=True)
