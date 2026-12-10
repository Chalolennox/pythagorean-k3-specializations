"""Exact finite checks for small second-eigenvalue orders and trace congruences.
The trace pairs are synthetic Hasse-compatible pairs, not an actual prime scan.
"""
from math import gcd, isqrt
from fractions import Fraction

def order(a,p):
    t=a%p;k=1
    while t!=1:
        t=t*a%p;k+=1
    return k

def phi(n):
    return sum(gcd(n,j)==1 for j in range(1,n+1))

primes=[3,5,7,11,13,17,19,23,29,31,37,41,43]
c=0
for p in primes:
    for K in range(1,p+3):
        roots={a for a in range(1,p) if order(a,p)<=K}
        assert len(roots)==sum(phi(k) for k in range(1,K+1) if (p-1)%k==0)
        assert len(roots)<=K*(K+1)//2
        c+=1
print('small-order root count checks',c,'PASS')
c=0
for l1,l2 in [(3,5),(5,7),(7,11),(11,13),(13,17)]:
    for K in (1,2,3,4,5,8):
        s1={a for a in range(1,l1) if order(a,l1)<=K}
        s2={a for a in range(1,l2) if order(a,l2)<=K}
        roots=[a for a in range(l1*l2) if a%l1 in s1 and a%l2 in s2]
        assert len(roots)==len(s1)*len(s2)
        c+=1
print('CRT small-order pair counts',c,'PASS')
c=0
for p in primes:
    for a in range(-isqrt(4*p),isqrt(4*p)+1):
        N=p+1-a;D=a*a-4*p
        assert D==(a-2)**2-4*N
        for l in primes:
            if l==p or N%l:continue
            assert D%l==(p-1)**2%l
            if (p-1)%l:
                assert pow(D%l,(l-1)//2,l)==1
            if p%l and order(p%l,l)<=8:
                assert pow(a-1,order(p%l,l),l)==1
            c+=1
print('synthetic Hasse-compatible trace congruence checks',c,'PASS')
D=Fraction(1,10);E=Fraction(1,10);A=2
assert 2-2*D-2*E>1
assert 2-2*D-4*E>1
assert 3-2*D-2*E>1
assert A>4*E and A>2*E
print('all exponent inequalities PASS')
