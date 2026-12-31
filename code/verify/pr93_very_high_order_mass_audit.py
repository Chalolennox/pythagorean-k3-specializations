"""All-prime order isolation, exact Fraction/gcd replay.
Complete prime lists are inherited from data/factorizations.json.
No new primality claims about the archived factors.
"""
from fractions import Fraction as F
from functools import lru_cache
from math import gcd,prod,isqrt
from pathlib import Path
import csv,json
from sympy import jacobi_symbol,factorint
from collections import defaultdict
@lru_cache(None)
def x(n):
    if n==1:return F(1)
    a=x(n//2)
    if n%2==0:return (a*a-2)**2/(4*a*(a*a-2*a+2))
    b=x(n//2+1);return (a*b-2)**2/(a-b)**2
def sextic(n):
    t=1-x(n);u,v=t.numerator,t.denominator
    f=abs(u**6-30*u**4*v*v-24*u*u*v**4-v**6)
    assert gcd(f,6)==1
    return f,2*u*v*(v*v-u*u)
def strip(a,b):
    while (g:=gcd(a,b))>1:a//=g
    return a
a,b=F(1),F(1)
for n in range(1,25):
    assert a==x(n)
    l=(3*a*a-4*a+2)/(2*b) if n==1 else (b-1)/(a-1)
    c=l*l+1-a;a,b=c,l*(a-c)-b
out=Path(__file__).resolve().parent
with (out/'order_isolation.csv').open('w') as file:
    wr=csv.DictWriter(file,fieldnames=['prefix','n','F_bits','high_order_bits','high_nontrivial','jacobi_eligible_high','high_is_square']);wr.writeheader()
    for N in [16,32,64,96]:
        B=prod(x(j).denominator for j in range(1,N+1));rows=[]
        for n in range(1,N+1):
            f,c=sextic(n);h=strip(f,B);assert gcd(h,B)==1
            row=dict(prefix=N,n=n,F_bits=f.bit_length(),high_order_bits=h.bit_length() if h>1 else 0,high_nontrivial=int(h>1),jacobi_eligible_high=int(jacobi_symbol(c,h)),high_is_square=int(isqrt(h)**2==h));wr.writerow(row);rows.append(row)
        print('N',N,'nontrivial',sum(r['high_nontrivial'] for r in rows),'nonsquare',sum(not r['high_is_square'] for r in rows),'bit share',sum(r['high_order_bits'] for r in rows)/sum(r['F_bits'] for r in rows))
B=prod(x(j).denominator for j in range(1,97))
known=json.loads((out.parent.parent/'data/factorizations.json').read_text())['entries']
with (out/'known_prime_audit.csv').open('w') as file:
    wr=csv.writer(file);wr.writerow(['n','p','eligible','order_gt_96','above_999983'])
    for row in known:
        if row['orbit']!='nP' or row['status']!='complete':continue
        n=row['n'];ps=list(map(int,row['primes']));f,c=sextic(n);assert prod(ps)==f
        for p in ps:wr.writerow([n,p,int(jacobi_symbol(c,p)==1),int(B%p!=0),int(p>999983)])
        w=(-1)**sum(jacobi_symbol(c,p)==1 for p in ps);tr=(-1)**sum(p<=999983 and jacobi_symbol(c,p)==1 for p in ps);hi=(-1)**sum(B%p!=0 and jacobi_symbol(c,p)==1 for p in ps)
        print('known',n,'full',w,'cutoff',tr,'high>96',hi)
def val(a,p):
    z=0
    while a%p==0:a//=p;z+=1
    return z
hits=defaultdict(list);orders={}
for n in range(1,97):
    a=sextic(n)[0];g=gcd(a,B);fs=factorint(g)
    assert prod(int(p)**e for p,e in fs.items())==g
    for p in fs:
        p=int(p)
        if p==23:continue
        if p not in orders:orders[p]=next(j for j in range(1,97) if x(j).denominator%p==0)
        r=orders[p];hits[p,n%r].append((n,val(a,p)))
checks=0
for (p,h),H in sorted(hits.items()):
    r=orders[p];e=val(x(r).denominator,p)//2
    m,d=max(H,key=lambda x:x[1])
    for n,v in H:
        if n==m:continue
        assert v<=e+val(abs(n-m)//r,p)
        checks+=1
print('distinct p',len(orders),'classes',len(hits),'nonmax checks',checks)
