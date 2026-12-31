"""Conditional unknown-cofactor transfer at 10P.  No factoring of Q.

Verify with Python 3.10+ and assertions enabled.  No third-party dependency.
The semiprime hypothesis is NOT verified by this script.
"""
from fractions import Fraction
from itertools import product
from math import gcd, isqrt

def prime_by_trial(p):
    if p < 2 or p % 2 == 0:
        return p == 2
    return all(p % d for d in range(3, isqrt(p) + 1, 2))

def jacobi(a, n):
    assert n > 0 and n % 2
    a %= n
    s = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                s = -s
        a, n = n, a
        if a % 4 == n % 4 == 3:
            s = -s
        a %= n
    return s if n == 1 else 0

def valuation(n, p):
    n = abs(n)
    k = 0
    while n % p == 0:
        k += 1
        n //= p
    return k

def matmul(a, b):
    return [[sum(x*y for x, y in zip(row, col)) % 3
             for col in zip(*b)] for row in a]

def transpose(a):
    return list(map(list, zip(*a)))

u, v = -5801645105015653917, 178248417060236644
D = 2*u*v*(v*v-u*u)
N = u**6-30*u**4*v*v-24*u*u*v**4-v**6
p0, p1, p2 = 547, 12323894684537, 2557
Q = 2149588324331168952381234383582830746151739813353825687411724950397481307158392891625584263399
assert N > 0 and N == p0*p1*p2*Q and gcd(Q,p0*p1*p2)==1
assert gcd(D,N)==1
for p in (p0,p1,p2,3,7,1367):
    assert prime_by_trial(p)
assert [jacobi(D,p) for p in (p0,p1,p2)] == [1,1,-1]
assert p0%4==3 and p1%4==p2%4==1
assert Q%4==3 and jacobi(D,Q)==1 and pow(2,Q-1,Q)!=1
assert jacobi(3,Q)==-1 and jacobi(1367,Q)==1
assert jacobi(3*1367,Q)==-1

s = -Fraction(u,v)
A = (1-s*s)/(1+s*s)
B = 2*s/(1+s*s)
x = 144-6*B/A
d = x**3+4*A*x-8*B
h = 12*(144-9*B/A)
assert gcd(h.numerator*h.denominator*d.numerator*d.denominator,N)==1
assert (d-h*h).numerator % N == 0
for r,e in ((3,3),(7,-3),(1367,1)):
    assert r%4==3 and gcd(r,N)==1
    assert valuation(d.numerator,r)-valuation(d.denominator,r)==e
assert jacobi(p0,7)==jacobi(p1,7)==1

# The known-plane map: rows (p1,p0), columns (shared p1, pole 7).
K = [[1,1],[0,1]]
Kinv = [[1,2],[0,1]]
I = [[1,0],[0,1]]
J = [[0,2],[1,0]]
assert matmul(K,Kinv)==I and matmul(J,J)==[[2,0],[0,2]]
assert matmul(matmul(K,J),Kinv)==[[1,1],[1,2]]

# Exhaust all possible character matrices if Q=ell*m (distinct primes)
# and both hidden primes are eligible. Column products are -1 and +1.
count = 0
for a,b,c,e in product((-1,1),repeat=4):
    if a*c != -1 or b*e != 1:
        continue
    C = [[a,b],[c,e]]
    Cinv = [[-z for z in row] for row in transpose(C)]
    assert matmul(C,transpose(C))==[[2,0],[0,2]]
    assert matmul(C,Cinv)==matmul(Cinv,C)==I
    T = matmul(matmul(C,J),Cinv)
    assert matmul(T,T)==[[2,0],[0,2]]
    assert matmul(T,C)==matmul(C,J)
    count += 1
assert count==4
# Above this exact integer lower bound there cannot be three prime factors.
b = 12905804979730972630468360561689
assert b**3<Q<(b+1)**3
assert 10**93<=Q<10**94
assert (10**30)**4>Q
print("PASS: arithmetic, actual poles, known plane, all four hidden inverse matrices")
print("SEMIPRIME HYPOTHESIS NOT VERIFIED")
