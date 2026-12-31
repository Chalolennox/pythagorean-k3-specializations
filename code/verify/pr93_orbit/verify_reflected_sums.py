# Observed runtime about 1.3 s with assertions enabled (SymPy).
"""Reflected sums, reference sign and three-count identity. Python 3.10+, SymPy.
AI-assisted with ChatGPT. Use assertions.
"""
from fractions import Fraction
from math import gcd, prod
from pathlib import Path
import json
from sympy import factorint, jacobi_symbol

if not __debug__:
    raise RuntimeError("Enable assertions")


def check(N, factors, A, choices):
    R = prod(factors)
    e = sum(p % 4 == 3 and j % 2 == 0 for p, j in factors.items())
    for D in choices:
        a = A(D)
        assert a % 4 == ((-1)**len(factors) * int(jacobi_symbol(D, R))) % 4
        extra = prod(int(jacobi_symbol(D, p)) for p, j in factors.items() if j % 2 == 0)
        assert (a - A(1)*int(jacobi_symbol(D, N))*extra) % 4 == 0
        assert (a + A(-D) - 1 + 2*e - N) % 4 == 0
        for b in choices:
            assert (a + A(b) - 1 - int(jacobi_symbol(D*b, R))) % 4 == 0
            for c in choices:
                assert (A(b) + A(c) + A(b*c*D) - 2 - a) % 4 == 0


def small():
    total = 0
    for N in range(1, 64, 2):
        units = [d for d in range(N) if gcd(d, N) == 1]
        counts = {d: sum(x*(x*x-d) % N == 0 for x in range(N)) for d in units}
        check(N, factorint(N), lambda d: counts[d % N], units)
        total += len(units)**3
    print("Ordered unit triples checked:", total)


def archive(entries):
    table = {r["n"]: r for r in entries if r["orbit"] == "nP"}
    x = y = Fraction(1)
    for n in range(1, 10):
        u, v = (1-x).as_integer_ratio()
        N = abs(u**6 - 30*u**4*v*v - 24*u*u*v**4 - v**6)
        D = 2*u*v*(v*v-u*u)
        ps = [] if n == 1 else list(map(int, table[n]["primes"]))
        assert prod(ps) == N and len(set(ps)) == len(ps) and gcd(N, 6*D) == 1

        def A(d):
            return 3**sum(pow(d, (p-1)//2, p) == 1 for p in ps)

        check(N, dict.fromkeys(ps, 1), A, [D, -D, 1, -1, 2, 3])
        assert (A(D) - (1 if n in (1, 6, 7, 9) else -1)) % 4 == 0
        print(n, A(D), A(-D), N % 4)
        m = Fraction(1, 2) if n == 1 else (y-1)/(x-1)
        x = m*m + 1 - x
        y = m*(1-x) - 1


if __name__ == "__main__":
    small()
    path = Path(__file__).resolve().parents[3]/"data/factorizations.json"
    archive(json.loads(path.read_text())["entries"])
