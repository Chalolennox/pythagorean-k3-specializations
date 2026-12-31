# Observed runtime about 0.13 s with assertions enabled (standard library).
"""Companion cubic and relative class kernel. AI-assisted with ChatGPT.
Python 3.10+, standard library. Run with assertions enabled.
"""
from fractions import Fraction as Q
from math import gcd, isqrt, prod

if not __debug__:
    raise RuntimeError("Enable assertions")

PSTAR = 767397887


def prime(p):
    return p > 1 and all(p % j for j in range(2, isqrt(p)+1))


def twist(t):
    a, b = (1-t*t)/(1+t*t), 2*t/(1+t*t)
    x = 144-6*b/a
    return x**3 + 4*a*x-8*b


def check_local():
    p, t = PSTAR, 719407763
    assert prime(p) and p % 4 == 3
    assert (t**6-30*t**4-24*t*t-1) % p == 0
    assert pow(2*t*(1-t*t), (p-1)//2, p) == 1
    for e in range(1, 7):
        for chi in (1, -1):
            correction = -1 if e % 2 else chi
            remove = (e % 2 == 0 and chi == -1)
            assert (-1)**e * correction == (-1)**remove
    for p in (3, 5, 7, 11, 13):
        for M in ([3] if p == 3 else [p, p*p]):
            for b in ([1] if p == 3 else range(1, p)):
                m = 3*b
                roots = {x for x in range(M) if (x**3-b*x) % M == 0}
                lines = {r for r in range(M) if gcd(1+m*r*r, M) == 1
                         and (3*r-m*r**3) % M == 0}
                assert {b*r % M for r in lines} == roots
                for r in lines:
                    for s in lines:
                        z = (r+s)*pow(1-m*r*s, -1, M) % M
                        x, y = b*r % M, b*s % M
                        assert b*z % M == (x+y)*(1-3*x*y*pow(2*b,-1,M)) % M


def main():
    check_local()
    x = y = Q(1)
    for n in range(1, 13):
        t = 1-x
        d = twist(t)
        L = abs(d.numerator*d.denominator)//64
        assert d.denominator % 2 and abs(d.numerator*d.denominator) == 64*L
        assert L % 2 and (d.numerator//64*d.denominator) % 4 == (-1)**(n+1) % 4
        assert (t.numerator-719407763*t.denominator) % PSTAR
        R = 1 if L % 4 == 1 else -1
        assert R == (-1)**(n+1)*(1 if d > 0 else -1)
        if n == 2:
            u, v = t.as_integer_ratio()
            D = 2*u*v*(v*v-u*u)
            N = abs(u**6-30*u**4*v**2-24*u**2*v**4-v**6)
            assert (N,D) == (23*4241,168)
            assert L == 3*5**2*7**3*19*1259*3511
            qs = [3,7,19,1259,3511]
            assert all(prime(p) for p in qs+[5,23,4241])
            assert all(p % 4 == 3 for p in qs)
            H = prod(qs)
            M = N*H
            b = (1+H*((D-1)*pow(H,-1,N) % N)) % M
            assert b % H == 1 and b % N == D
            axes = [p for p in [23,4241]+qs if pow(b,(p-1)//2,p)==1]
            assert axes == [4241]+qs and R == -1
            print("2P modulus, coefficient, axes, count:", M, b, axes, 3**len(axes))
        if n == 12:
            assert R == -1
            print("12P transfer:", R)
        slope = Q(1,2) if n == 1 else (y-1)/(x-1)
        x = slope*slope+1-x
        y = slope*(1-x)-1
    print("Local and orbit checks passed")


if __name__ == "__main__":
    main()
