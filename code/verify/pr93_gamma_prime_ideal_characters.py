"""Odd-index selected prime-ideal characters; exact replay (Python + SymPy)."""
from fractions import Fraction as F
from math import isqrt,prod
from collections import Counter
from sympy import factorint, primerange, sqrt_mod, isprime

def ch(a,p):
    x=pow(int(a)%p,(p-1)//2,p)
    assert x in (1,p-1)
    return 1 if x==1 else -1

def add(A,B):
    if A is None:return B
    if B is None:return A
    x,y=A;u,v=B
    if x==u and y==-v:return None
    l=(3*x*x+8*x-4)/(2*y) if A==B else (v-y)/(u-x)
    X=l*l-4-x-u
    return X,l*(x-X)-y
R=(F(2),F(4));Q=None;count=0
for n in range(1,12):
    Q=add(Q,R)
    if n%2==0:continue
    x,y=Q;a,b=isqrt((x/2).numerator),isqrt((x/2).denominator)
    assert F(a*a,b*b)==x/2
    H=(a**4+b**4)//2;c=isqrt((a**4+2*a*a*b*b-b**4)//2)
    assert 2*c*c==a**4+2*a*a*b*b-b**4
    f=factorint(H);assert prod(p**e for p,e in f.items())==H
    for p,e in f.items():
        p=int(p);assert p<2**64 and isprime(p)
        z=-a*pow(b,-1,p)%p;d=(z+pow(z,-1,p))%p
        assert pow(z,4,p)==p-1 and d*d%p==2
        assert ch(1+z*z,p)==ch(1+z,p)==ch(1+d,p)==1
        assert pow(2,(p-1)//4,p)==(1 if p%16==1 else p-1)
        count+=1
        print(n,p,e,p%32,z)
    assert b%8 in (1,7)
print('orbit prime incidences:',count)
C=Counter();ex={}
for p in primerange(3,10000):
    if p%8!=1:continue
    roots=[int(z) for i in sqrt_mod(-1,p,all_roots=True) for z in sqrt_mod(i,p,all_roots=True)]
    assert len(roots)==4
    allowed=[z for z in roots if ch(1+z*z,p)==ch(1+z,p)==1]
    if allowed:
        assert len(allowed)==(4 if p%16==1 else 2)
        C[p%32]+=1;ex.setdefault(p%32,(p,sorted(allowed)))
print('candidate rational primes by residue:',dict(sorted(C.items())))
print('first examples:',dict(sorted(ex.items())))
print('PASS')
