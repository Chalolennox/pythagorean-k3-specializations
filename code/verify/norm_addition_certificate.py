#!/usr/bin/env python3
"""Small exact witnesses for the geometric-target/eligibility norm separation."""
from fractions import Fraction as F
from math import isqrt


def prime(p):
    return p >= 2 and all(p % d for d in range(2, isqrt(p) + 1))


def D(t):
    return t**6 - 30*t**4 - 24*t*t - 1


def delta(t):
    return (1-t)*(1+t*t)


def gamma(t):
    return 2*t*(1-t*t)


def add(A, B):
    x, y = A
    u, v = B
    slope = (3*x*x-4*x+2)/(2*y) if A == B else (v-y)/(u-x)
    w = slope*slope+2-x-u
    return w, slope*(x-w)-y


p, t = 47, 38
assert prime(p) and D(t) % p == 0
assert (6*t**5-120*t**3-48*t) % p == 14
assert delta(t) % p == 16**2 % p == 21
assert gamma(t) % p == 30 and pow(30, (p-1)//2, p) == p-1
print('PASS p=47: simple root 38, delta square, gamma nonsquare')

P = (F(1), F(1))
Q = {1: P}
for n in range(2, 6):
    Q[n] = add(Q[n-1], P)
    x, y = Q[n]
    assert y*y == x**3-2*x*x+2*x
assert add(Q[2], Q[3]) == Q[5]
x, y = Q[2]; u, v = Q[3]; w, z = Q[5]
slope = (v-y)/(u-x); intercept = y-slope*x
# Compare coefficients of f(X)-ell(X)^2 and the three linear factors.
assert (-intercept**2, 2-2*slope*intercept, -2-slope*slope, F(1)) == (-x*u*w, x*u+x*w+u*w, -x-u-w, F(1))
print('PASS chord identity for 2P+3P=5P')

p = 2851
assert prime(p)
for n, expected in ((2, 8030658), (3, 4289052), (5, 1465414)):
    t = 1-Q[n][0]; u, v = t.numerator, t.denominator
    assert p % 2 and v % p and isqrt(v)**2 == v
    N = u**6-30*u**4*v*v-24*u*u*v*v-v**6
    assert N % (p*p) == expected
    if n == 5:
        assert N % p == 0 and N % (p*p) != 0
        t0 = u*pow(v,-1,p) % p
        assert t0 == 2083 and D(t0) % p == 0
        assert gamma(t0) % p == 156 and pow(156,(p-1)//2,p) == p-1
        assert pow(delta(t0) % p,(p-1)//2,p) == 1
    else:
        assert N % p != 0
    print('n', n, 't', t, 'F mod p^2', N%(p*p), 'F mod p', N%p)
print('PASS p=2851: odd inert valuation in the chord product for M, split in L')
