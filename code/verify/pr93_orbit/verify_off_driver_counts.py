# Observed runtime about 1.3 s with assertions enabled (SymPy).
"""Checks for off-driver square solution counts. Python 3.10+, SymPy.
AI-assisted with ChatGPT. Run with assertions from the repository root.
"""
from math import gcd, prod
from pathlib import Path
import sys

import sympy as sp
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from root_number_formula import parts

if not __debug__:
    raise RuntimeError("Enable assertions")


def F(u, v):
    return u**6-30*u**4*v**2-24*u**2*v**4-v**6


def check(u, v):
    N = -F(u, v)
    D = 2*u*v*(v*v-u*u)
    assert 0 < u < v and gcd(u, v) == 1
    assert N > 0 and N % 8 == 7 and gcd(N, 6*D) == 1
    fac = sp.factorint(N)
    assert prod(p**e for p,e in fac.items()) == N
    assert all(p < 2**64 and sp.isprime(p) for p in fac)
    if max(fac.values()) > 1:
        return None
    counts = []
    for sign in [1, -1]:
        d = parts(sign*u, v)
        assert (d["w2"], d["w3"], d["two_c"]) == (-1, 1, 1)
        a = sum(sp.legendre_symbol(sign*D, p) == 1 for p in fac)
        counts.append(3**a)
        assert d["W"] == (-1)**a
        if (u, v) == (3, 8):
            roots = [z for z in range(N) if z*(z*z-sign*D) % N == 0]
            print("sign", sign, "direct roots", roots)
            assert len(roots) == counts[-1]
    assert prod(counts) % 4 == 3
    return tuple(counts)


if __name__ == "__main__":
    t = sp.Symbol("t")
    assert sp.discriminant(F(t, 1), t) == 2**6*3**18*23**2
    assert -F(3, 4) == 23*4241 and sp.isprime(4241)
    assert check(3, 4) == (3, 9)
    assert check(3, 8) == (9, 3)
    assert check(51, 440) == (3, 81)
    good = 0
    for v in range(8, 600, 48):
        for u in range(3, v, 48):
            if (u, v) != (3, 8) and gcd(u, v) == 1:
                good += check(u, v) is not None
    print("PASS: extra squarefree pairs in box", good)
