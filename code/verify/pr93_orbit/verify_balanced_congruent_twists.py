# Observed runtime about 0.87 s with assertions enabled (standard library).
"""Exact replay for balanced_congruent_twists.md. Python 3.10+, standard library.
AI-assisted with ChatGPT. Uses the published root-number table as input.
"""
from fractions import Fraction as Q
from math import gcd

if not __debug__:
    raise RuntimeError("Enable assertions")


def sign(x):
    assert x
    return 1 if x > 0 else -1


def depth(x):
    return (abs(x) & -abs(x)).bit_length() - 1


def unit(x):
    a, b = x.numerator, x.denominator
    assert a
    i, j = depth(a), depth(b)
    return i-j, (a >> i) * pow(b >> j, -1, 8) % 8


def root(x):
    e, u = unit(abs(x))
    residue = ((1 << (e % 2)) * u) % 8
    assert residue in (1, 2, 3, 5, 6, 7)
    return 1 if residue in (1, 2, 3) else -1


def jacobi(a, b):
    assert b % 2 and b > 0 and gcd(a,b) == 1
    s = 1
    a %= b
    while a:
        k = depth(a)
        a >>= k
        if k % 2 and b % 8 in (3, 5):
            s *= -1
        if a % 4 == b % 4 == 3:
            s *= -1
        a, b = b % a, a
    assert b == 1
    return s


def replay():
    x = y = Q(1)
    records = {}
    for n in range(1, 98):
        if n > 1 and n % 2:
            t = 1-x
            u, v = t.numerator, t.denominator
            U, V = v-2*u, -v-u
            F = u**6-30*u**4*v**2-24*u**2*v**4-v**6
            H = Q(F*u*U*V, v**9)
            A = (1-t*t)/(1+t*t)
            B = 2*t/(1+t*t)
            X = 144-6*B/A
            d = X**3 + 4*A*X - 8*B
            assert unit(d) == (6, 1)
            e, w = unit(t)
            eps = 1 if n % 4 == 1 else -1
            j = depth(n-eps)
            assert e == j+1 and unit(H) == (e, w)
            records[n] = (j, w)
            assert root(H*d) == sign(d)*root(H)
            cubic = -sign(F)*jacobi(F, abs(u*U*V) >> e)
            assert root(H if e % 2 else 2*H) == cubic
            assert root(H) == cubic * (-1 if e % 2 == 0 and w in (3,5) else 1)
        s = Q(1,2) if n == 1 else (y-1)/(x-1)
        X = s*s+1-x
        x, y = X, s*(x-X)-y
    quartets = 0
    for n, (j,w) in records.items():
        step = 2**(j+1)
        if n + 3*step <= max(records):
            units = {records[n+i*step][1] for i in range(4)}
            assert units == {1,3,5,7}
            quartets += 1
    print("PASS: odd indices checked", len(records), "unit quartets", quartets)


if __name__ == "__main__":
    replay()
