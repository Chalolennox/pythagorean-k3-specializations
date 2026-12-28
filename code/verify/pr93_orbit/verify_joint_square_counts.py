# Observed runtime about 0.57 s with assertions enabled (SymPy).
"""Off-driver joint cubic counts and the reflection comparison.
Python 3.10+, SymPy, assertions. AI-assisted with ChatGPT.
"""
from fractions import Fraction as Q
from math import gcd, prod
from pathlib import Path
import sys

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from root_number_formula import parts

if not __debug__:
    raise RuntimeError("Enable assertions")


def twist(t):
    A = (1-t*t)/(1+t*t)
    B = 2*t/(1+t*t)
    s = 144-6*B/A
    return s**3+4*A*s-8*B


def check(u, v):
    t = Q(u,v)
    D = 2*u*v*(v*v-u*u)
    data = parts(u,v)
    N = -data["Fs"]
    assert N%8 == 7 and gcd(N,6*D) == 1
    assert prod(data["fac"]) == N
    d = twist(t)
    assert d > 0 and gcd(N,d.numerator*d.denominator) == 1
    assert (u-719407763*v)%767397887 != 0
    assert -data["w2"]*data["w3"]*data["two_c"] == 1
    m = abs(d.numerator*d.denominator)
    assert m%64 == 0 and m%128 != 0
    m //= 64
    j = v*pow(u,-1,8)%8
    assert m%8 == (-1-j)%8
    fac = sp.factorint(m)
    assert prod(q**e for q,e in fac.items()) == m
    assert all(p < 2**64 and sp.isprime(p) for p in list(fac)+list(data["fac"]))
    T = [q for q,e in fac.items() if q%4 == 3 and e%2]
    R = (-1)**len(T)
    assert R == (-1 if j in (0,4) else 1)
    a = sum(sp.legendre_symbol(D,p)==1 for p in data["fac"])
    A, C = 3**a, 3**(a+len(T))
    assert (A-data["W"])%4 == (C-R*data["W"])%4 == 0
    print(t, "transfer primes", T, "counts", A,C)
    return A,C


if __name__ == "__main__":
    assert check(3,8) == (9,243)
    assert check(-3,8) == (3,729)
    assert check(3,10) == (3,27)
    assert check(-3,10) == (1,81)
    assert check(3,50) == (9,81)
    assert check(-3,50) == (3,243)
    u, v = 34440, 34969
    for i in (1,-1):
        data = parts(i*u,v)
        assert data["W"] == -1
        assert sum(sp.legendre_symbol(data["a"]*data["b"],p)==1
                   for p in data["fac"])%2 == 1
    assert twist(Q(34440,34969)) < 0  # 5P
