"""Exact finite check of Smith-type quotient normalized degrees and ambient means.
Run: python code/verify/neutrality_smith_haar.py
No prime scan; no claim about actual prime averages.
"""
from fractions import Fraction
from itertools import product
from math import gcd

def prime_divisors(n):
    p=2
    while p*p<=n:
        if n%p==0:
            yield p
            while n%p==0:
                n//=p
        p+=1
    if n>1:
        yield n

for s,t in [(1,1),(1,2),(1,3),(1,4),(1,6),(2,1),(2,2),(2,3),
            (3,2),(2,4),(3,3),(4,1),(6,1),(2,6)]:
    n=s*t
    gl=sum(gcd(a*d-b*c,n)==1 for a,b,c,d in product(range(n),repeat=4))
    mean=Fraction()
    num=0
    for d in range(1,t+1):
        if t%d:
            continue
        e=t//d
        for k in range(d):
            if gcd(gcd(d,e),k)!=1:
                continue
            num+=1
            U=[(x,y) for x,y in product(range(n),repeat=2)
               if y%(s*e)==0 and (x-s*k*(y//(s*e)))%(s*d)==0]
            assert len(U)*s*s*t==n*n
            good=sum(gcd((1+x)*(1+w)-y*z,n)==1
                     for (x,y),(z,w) in product(U,repeat=2))
            mean+=Fraction(good,gl)*Fraction(len(U),n*n)**2
    psi=Fraction(t)
    for p in prime_divisors(t):
        psi*=1+Fraction(1,p)
    pred=psi/Fraction(s**8*t**4)
    for p in prime_divisors(n):
        pred/=1-Fraction(1,p*p)
        if s%p==0:
            pred/=1-Fraction(1,p)
    assert num==psi and pred==mean,(s,t,mean,pred)
    print(f's={s:2} t={t:2} normalized_degree={num:2} mean={mean} PASS')
print('ALL 14 SMITH-TYPE CHECKS PASS')
