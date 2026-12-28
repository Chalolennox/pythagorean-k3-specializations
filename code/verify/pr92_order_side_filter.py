"""Verify all emitted gcd factors and compute exact eligible central classes."""
from collections import defaultdict
from fractions import Fraction
from math import gcd, lcm
from pathlib import Path
import sys
from sympy import factorint, isprime

def add(A,B,p):
    if A is None: return B
    if B is None: return A
    x,y=A; z,w=B
    if x==z:
        if (y+w)%p==0:return None
        s=(3*x*x-4*x+2)*pow(2*y,-1,p)%p
    else:s=(w-y)*pow(z-x,-1,p)%p
    X=(s*s+2-x-z)%p
    return X,(s*(x-X)-y)%p

def mul(n,P,p):
    Q=None
    while n:
        if n&1:Q=add(Q,P,p)
        P=add(P,P,p);n//=2
    return Q

B=defaultdict(set); primes=defaultdict(set); A=defaultdict(set)
rows=0
lines=Path(sys.argv[1]).read_text().splitlines()
assert lines[-1].startswith('SCAN COMPLETE ')
R=int(lines[-1].split()[-1])
for line in lines[:-1]:
    tag,r,a,g=line.split();assert tag=='GCD';r,a,g=map(int,(r,a,g));rows+=1
    fac=factorint(g);prod=1
    for p,e in fac.items():
        assert isprime(p); p=int(p);prod*=p**e
        assert p>=5 and mul(r,(1,1),p) is None
        assert all(mul(r//q,(1,1),p) is not None for q in factorint(r))
        Q=mul(a,(1,1),p);assert Q is not None
        t=(1-Q[0])%p; assert (t**6-30*t**4-24*t*t-1)%p==0
        ch=pow(2*t*(1-t*t)%p,(p-1)//2,p); assert ch in (1,p-1)
        if ch==1:
            A[r,p].update((a,(-a)%r));primes[r].add(p)
    assert prod==g
for (r,p),aa in sorted(A.items()):
    assert not any((a+2)%r in aa for a in aa)
    B[r].update((a+u)%r for a in aa for u in (-1,1))
    print('ELIGIBLE',r,p,sorted(aa))
print('GCD_ROWS',rows,'R',R)
for r,bb in sorted(B.items()):print('FORBIDDEN',r,sorted(primes[r]),len(bb),sorted(bb))
# Exact density through 200: recursive inclusion-exclusion with generalized CRT.
def crt(a,m,b,n):
    g=gcd(m,n)
    if (b-a)%g:return None
    d=n//g
    k=((b-a)//g*pow(m//g,-1,d))%d if d>1 else 0
    return (a+m*k)%(m*d),m*d

def density(items,i=0,a=0,m=1):
    if i==len(items):return Fraction(1,m)
    r,bb=items[i]; ans=density(items,i+1,a,m)
    for b in bb:
        x=crt(a,m,b,r)
        if x is not None:ans-=density(items,i+1,*x)
    return ans
items=[(r,bb) for r,bb in sorted(B.items()) if r<=200]
d=density(items); tail=sum((Fraction(len(bb),r) for r,bb in B.items() if r>200),Fraction(0));print('DENSITY_200',d,float(d));print('TAIL_SUM',tail,float(tail));print('LOWER_BOUND',d-tail,float(d-tail))
