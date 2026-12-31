# Observed runtime about 1.1 s with assertions enabled (SymPy).
"""Eligibility quartic, fixed tower and two square hits. AI-assisted with ChatGPT.
Run with Python 3.10+, SymPy and assertions. Assumes the common-twist bridge.
"""
import json
from fractions import Fraction as Q
from math import prod, gcd
from pathlib import Path
import sympy as s
from verify_balanced_congruent_twists import root, unit, jacobi

if not __debug__:
    raise RuntimeError("Enable assertions")


def F(t):
    return t**6 - 30*t**4 - 24*t*t - 1


def H(t):
    return 234*t**4 + 2*t**3 + 192*t*t + 8


def symbol(a, p):
    z = pow(a % p, (p-1)//2, p)
    assert z in (1, p-1)
    return 1 if z == 1 else -1


def identities():
    t = s.Symbol("t")
    assert s.expand(2*t*(1+t)*(2*t**2-t)**2-8*F(t)-H(t)) == 0
    assert 2**2 < 4*234*192
    assert all(H(8*i) % 64 == 8 for i in range(8))
    for f, degree in ((F(t), 6), (6**6*F(-t**2/6), 12)):
        g = s.Poly(f, t, domain=s.ZZ)
        assert g.degree() == degree and g.is_irreducible and g.count_roots(-s.oo, s.oo) == 2
    assert s.discriminant(F(t), t) == 2**6*3**18*23**2


def archived(records):
    rows = {r['n']: r for r in records if r['orbit'] == 'nP' and r['status'] == 'complete'}
    x = y = Q(1)
    for n in range(1, 66):
        if n % 2:
            t = 1-x
            u, v = t.numerator, t.denominator
            f = F(t).numerator
            N = abs(f)
            C = H(t)*v**4/8
            assert C.denominator == 1
            C = int(C)
            assert C > 0 and C % 8 == 1 and gcd(C, N) == 1
            assert unit(H(t)) == (3, 1) and root(H(t)) == 1
            assert jacobi(C, N) == jacobi(f, C) == (-1)**(n % 3 == 0)
            if n in (3, 5, 7, 9):
                primes = list(map(int, rows[n]['primes']))
                assert N == prod(primes) and len(set(primes)) == len(primes)
                chars = [symbol(2*u*v*(v*v-u*u), p) for p in primes]
                assert chars == [symbol(8*C, p) for p in primes]
                W = prod(-c for c in chars)
                WH = prod(-c*symbol(8*C, p) for p, c in zip(primes, chars))
                assert W == {3:-1, 5:-1, 7:1, 9:1}[n]
                assert WH == (-1)**len(primes)
                print(n, "W, W(H), eligible count", W, WH, chars.count(1))
        slope = Q(1, 2) if n == 1 else (y-1)/(x-1)
        X = slope*slope+1-x
        x, y = X, slope*(x-X)-y


def multiple(n, m):
    # Binary multiplication only for the stated witnesses. Inversions check units.
    x = y = 1
    for c in bin(n)[3:]:
        b = (3*x*x-4*x+2)*pow(2*y, -1, m) % m
        X = (b*b+2-2*x) % m
        x, y = X, (b*(x-X)-y) % m
        if c == "1":
            b = (y-1)*pow(x-1, -1, m) % m
            x = (b*b+1-x) % m
            y = (b*(1-x)-1) % m
    assert (y*y-x*(x*x-2*x+2)) % m == 0
    return x, y


def lifts():
    common, period = 261435018084086935507, 300935346691905514606
    for p, r, n, t0, a, chi in [(22993, 5749, 42638523, 20658, 10520, 1),
                                (467, 227, 179917, 217, 387, -1)]:
        assert s.isprime(p) and multiple(r-1, p) == (1, p-1)
        t = 1-multiple(n, p**3)[0]
        assert t % p == t0 and F(t) % p**3 == a*p*p
        assert symbol(H(t), p) == symbol(2*t*(1-t*t), p) == chi
        assert (common-n) % (2*r*p*p) == period % (2*r*p*p) == 0
        if p == 22993:
            U, V = 1-2*t, -1-t
            J = t*U*V
            K = U*V*(12*t*t-3*t+4)**2 - 288*F(t)
            assert all(symbol(b, p) == 1 for b in
                       [-1, 2, 3, 23, t, 1-t, 1+t*t, U, V, a, H(t), K,
                        4*J*J-81*F(t)*J, 4*J*J-162*F(t)*J])
            assert symbol(5, p) == -1
        print("square hit", p, n, 2*r*p*p, a, chi)


if __name__ == "__main__":
    identities()
    path = Path(__file__).resolve().parents[3]/"data/factorizations.json"
    archived(json.loads(path.read_text())["entries"])
    lifts()
