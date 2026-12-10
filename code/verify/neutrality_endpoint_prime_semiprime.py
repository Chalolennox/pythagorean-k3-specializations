"""Exact checks for endpoint lattice expectation and prime/semiprime selector.
No new prime scan or zero computation.
"""
from fractions import Fraction as F
from math import gcd,lcm,isqrt
from itertools import product

def psi(p,k):
    return 1 if k==0 else p**k+p**(k-1)
def pred(p,k):
    n=p**k
    return sum(F(psi(p,k-2*a),n**3)/(1-F(1,p*p)) *
               (1 if a==0 else 1/(1-F(1,p))) for a in range(k//2+1))
def check(p,k):
    n=p**k
    gl=n**4*(1-F(1,p))*(1-F(1,p*p))
    value=F()
    for d in range(1,n+1):
        if n%d:
            continue
        e=n//d
        for h in range(d):
            U=[(x,y) for x,y in product(range(n),repeat=2)
               if y%e==0 and (x-h*(y//e))%d==0]
            assert len(U)==n
            good=sum(gcd((1+x)*(1+w)-y*z,n)==1
                     for (x,y),(z,w) in product(U,repeat=2))
            value+=F(good,gl)/n
    assert value==pred(p,k),(p,k,value,pred(p,k))
    return n,value,n*n*value

for p,k in [(2,1),(2,2),(2,3),(2,4),(3,1),(3,2),(5,1),(7,1),(11,1)]:
    print(p,k,check(p,k),'PASS')
checks=0
for b in range(1,121):
    for a in range(1,b+1):
        if b%a:
            continue
        I=a*b
        for B0,B1 in [(2,4),(3,6),(4,10),(5,12)]:
            m0=lcm(*range(1,B0+1));m1=lcm(*range(1,B1+1))
            i0=gcd(a,m0)*gcd(b,m0);i1=gcd(a,m1)*gcd(b,m1)
            assert i1%i0==0 and I%i1==0
            if i1!=i0:
                assert any(b%r==0 and m1%r==0 and m0%r!=0 for r in range(2,B1+1))
            for r in range(1,I+1):
                if I%r==0 and gcd(r,m1)==1:
                    assert I%(r*i1)==0
            checks+=1
print('cofactor tests',checks)

def factor(n):
    out=[];p=2
    while p*p<=n:
        while n%p==0:
            out.append(p);n//=p
        p+=1
    if n>1:
        out.append(n)
    return out
def divisors(n):
    return {d for k in range(1,isqrt(n)+1) if n%k==0 for d in (k,n//k)}
counts=[0,0,0]
for R,Z,Y in [(5,30,3000),(7,60,9000),(10,105,20000)]:
    assert R*R<=Z and Y<Z**3
    for I in range(2,20001,2):
        if any(R<=d<=Z for d in divisors(I)):
            continue
        ff=factor(I);s=1;rr=[]
        for p in ff:
            if p<=Z:s*=p
            else:rr.append(p)
        assert s<R and s%2==0
        rough=I//s
        if rough>Y:continue
        assert len(rr)<=2
        if len(rr)==2:assert max(rr)<=Y/Z
        counts[len(rr)]+=1
print('selector cases by rough length',counts)
