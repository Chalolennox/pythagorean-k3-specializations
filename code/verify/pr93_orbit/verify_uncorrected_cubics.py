# Observed runtime about 0.47 s with assertions enabled (standard library).
"""Cubic counts for the uncorrected sign. AI-assisted with ChatGPT.
Python 3.10+, standard library, assertions on.
"""
from fractions import Fraction
from math import gcd, prod
from pathlib import Path
import json

if not __debug__:
    raise RuntimeError("Enable assertions")


def count(m, a):
    return sum(z*(z*z-a) % m == 0 for z in range(m))


def split(p, a):
    return pow(a, (p-1)//2, p) == 1


def local_test():
    # Count both levels directly, including positive even valuations.
    tests = 0
    for m in (1, 3, 5, 7, 9, 11, 15, 21, 25, 27, 35, 45, 49, 63, 75, 81,
              99, 121, 125, 147, 175, 225, 243, 343):
        n = m
        factors = []
        for p in (3, 5, 7, 11):
            e = 0
            while n % p == 0:
                n //= p
                e += 1
            if e:
                factors.append((p, e))
        assert n == 1
        values = {}
        for a in (1, -1, 2, -2, 5, -5, 7, -7):
            if gcd(a, m) != 1:
                continue
            c, lift = count(m, a), count(m*m, m*a)
            assert c == 3**sum(split(p, a) for p, e in factors)
            h = sum(split(p, a*(m//p**e)) for p, e in factors if e%2 == 0)
            assert lift == m*3**h
            values[a] = c*(lift//m)
            assert values[a]*values[1] % 4 == prod(
                (1 if split(p, a) else -1)**e for p, e in factors) % 4
            tests += 1
        for a in values:
            assert values[a]*values[-a] % 4 == m % 4
    assert count(49, 1)*count(49, -1) % 4 == 3
    print("Direct tests:", tests)


def orbit(entries):
    # These rows use the archived primes certified in verify_both_norm_ranks.py.
    rows = {r["n"]: r for r in entries if r["orbit"] == "nP"}
    x = y = Fraction(1)
    for n in range(1, 10):
        t = 1-x
        u, v = t.numerator, t.denominator
        D = 2*u*v*(v*v-u*u)
        F = u**6-30*u**4*v*v-24*u*u*v**4-v**6
        N = abs(F)
        ps = [] if n == 1 else list(map(int, rows[n]["primes"]))
        assert N == prod(ps) and len(ps) == len(set(ps)) and gcd(D, N) == 1
        a, b = [3**sum(split(p, d) for p in ps) for d in (D, -D)]
        G = (-1)**n*(1 if F > 0 else -1)
        assert a*b % 4 == N % 4 == G % 4
        print(n, a, b, a*b, G)
        slope = Fraction(1, 2) if n == 1 else (y-1)/(x-1)
        X = slope*slope+1-x
        x, y = X, slope*(x-X)-y
        assert y*y == x**3-2*x*x+2*x


if __name__ == "__main__":
    local_test()
    path = Path(__file__).resolve().parents[3]/"data/factorizations.json"
    orbit(json.loads(path.read_text())["entries"])
