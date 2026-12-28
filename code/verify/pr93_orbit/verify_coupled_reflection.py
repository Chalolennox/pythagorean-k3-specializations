# Observed runtime about 0.73 s with assertions enabled (SymPy).
"""Coupled reflected cubics. Python 3.10+, SymPy, assertions.
AI-assisted with ChatGPT.
"""
from fractions import Fraction
from math import gcd, prod
from pathlib import Path
import json
from sympy import factorint, jacobi_symbol

if not __debug__:
    raise RuntimeError("Enable assertions")


def predicted(D, factors):
    # Return original, independent, projected, nilpotent bit, even-depth bit.
    a = b = s = nil = extra = 0
    for p, j in factors.items():
        plus = pow(D, (p-1)//2, p) == 1
        minus = pow(-D, (p-1)//2, p) == 1
        a += plus
        b += minus
        s += plus and minus
        nil += (p % 4 == 3) * (2*j//3)
        extra += (p % 4 == 3 and j % 2 == 0)
    assert (7**s * 3**(a-s)) % 8 == (7 if s % 2 else 1) * (3 if (a-s) % 2 else 1) % 8
    return 3**a, 3**(a+b), 7**s * 3**(a-s), nil % 2, extra % 2


def small():
    cases = units = 0
    for N in range(1, 102, 2):
        fs = factorint(N)
        R = prod(fs)
        roots = [[z for z in range(N) if (z**3-c*z) % N == 0] for c in range(N)]
        for D in range(N):
            if gcd(D, N) != 1:
                continue
            cases += 1
            A, P, B, bit, e = predicted(D, fs)
            assert len(roots[D]) == A
            pairs = {(x,y) for x in roots[D] for y in roots[-D % N]}
            projected = {(x, x*x*pow(D,-1,N)*y % N) for x,y in pairs}
            fixed = {(x,y) for x,y in pairs if ((x*x-D)*y) % N == 0}
            raw = {(x,y) for x in roots[D] for y in roots[-x*x % N]}
            assert projected == fixed == {(x,y) for x,y in raw if ((x*x-D)*y) % N == 0}
            assert (len(pairs), len(fixed)) == (P, B)
            assert (B-A) % 4 == (P*(-1)**e-N) % 4 == (len(raw)*(-1)**bit-A) % 4 == 0
            if (N,D) == (49,1):
                assert (len(raw),len(fixed)) == (9,3)
            if R == N:
                assert raw == fixed
            for t in range(N):
                if gcd(t,N) != 1:
                    continue
                units += 1
                count = sum(len(roots[-(t*D+(1-t)*x*x) % N]) for x in roots[D])
                assert (count-int(jacobi_symbol(-t,R))) % 4 == 0
    print("Unit (N,D) cases and unit (N,D,t) cases:", cases, units)


def archive(entries):
    table = {r["n"]: r for r in entries if r["orbit"] == "nP"}
    x = y = Fraction(1)
    for n in range(1,10):
        u,v = (1-x).as_integer_ratio()
        N = abs(u**6 - 30*u**4*v*v - 24*u*u*v**4 - v**6)
        D = 2*u*v*(v*v-u*u)
        ps = [] if n == 1 else list(map(int,table[n]["primes"]))
        assert prod(ps) == N and len(set(ps)) == len(ps) and gcd(D,N) == 1
        A, P, B, bit, e = predicted(D, dict.fromkeys(ps,1))
        assert bit == e == 0
        assert (B-A) % 4 == (P-N) % 4 == 0
        assert (B-(1 if n in (1,6,7,9) else -1)) % 4 == 0
        print(n, A, P, B)
        m = Fraction(1,2) if n == 1 else (y-1)/(x-1)
        x = m*m + 1 - x
        y = m*(1-x) - 1


if __name__ == "__main__":
    small()
    path = Path(__file__).resolve().parents[3]/"data/factorizations.json"
    archive(json.loads(path.read_text())["entries"])
