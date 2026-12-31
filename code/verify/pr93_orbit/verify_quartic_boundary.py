# Observed runtime about 1.3 s with assertions enabled (SymPy).
"""Reciprocity for the two boundaries on the original twists. AI-assisted.
Python 3.10+ with SymPy and assertions. Uses the root-number bridge as input.
"""
from fractions import Fraction as Q
from math import gcd
import sympy as s
from verify_balanced_congruent_twists import root, unit, sign, jacobi

if not __debug__:
    raise RuntimeError("Enable assertions")


def F(t):
    return t**6 - 30*t**4 - 24*t**2 - 1


def L(t):
    return 12*t*t - 3*t + 4


def K(t):
    return 8634*t**4 + 129*t**3 + 6815*t*t + 40*t + 272


def check_polynomials():
    t = s.Symbol("t")
    B = (1-2*t)*(-1-t)
    assert s.expand(B*L(t)**2 - 288*F(t) - K(t)) == 0
    assert s.expand(F(t) - (t*t-1)**3 + 27*t*t*(1+t*t)) == 0
    assert s.resultant(F(t), L(t), t) == 71*732833
    for p, r in [(71, 55), (732833, 567702)]:
        assert s.isprime(p)
        g = s.Poly(s.gcd(F(t), L(t), modulus=p), t, modulus=p)
        assert g.monic() == s.Poly(t-r, t, modulus=p)
        assert pow(1+r*r, (p-1)//2, p) == p-1
    assert 129**2 < 4*8634*6813 and 40**2 < 4*2*272
    for i in range(16):
        assert K(8*i) % 128 == 16
        assert ((1-16*i)*(-1-8*i)) % 8 == 7


def add_mod(P, R, m):
    x, y = P
    a, b = R
    slope = (y-b)*pow(x-a, -1, m) % m
    X = (slope*slope+2-x-a) % m
    return X, (slope*(x-X)-y) % m


def replay():
    check_polynomials()
    p = 83
    m = p**3
    x = y = Q(1)
    points = {}
    hits = []
    for n in range(1, 66):
        if n in (27, 38, 40):
            points[n] = tuple(c.numerator*pow(c.denominator, -1, m) % m for c in (x, y))
        if n < 39:
            t = 1-x.numerator*pow(x.denominator, -1, p) % p
            if F(t) % p == 0:
                hits.append((n, t % p))
        if n == 39:
            assert x.denominator % p == 0
        if n % 2:
            t = 1-x
            u, v = t.numerator, t.denominator
            N = abs(F(t).numerator)
            U, V = 1-2*t, -1-t
            B = U*V
            D = B*K(t)
            assert gcd(N, (L(t)*D).numerator) == 1
            assert (D-(B*L(t))**2).numerator % N == 0
            assert jacobi(B.numerator, N) == 1
            assert unit(K(t)) == (4, 1) and K(t) > 0
            assert jacobi(F(t).numerator, abs((v-2*u)*(v+u))) == -sign(B)
            for h in (1, 2, -3, -10, F(t), 83*F(t)):
                assert root(h*D)*root(h) == -sign(B)
                assert root(h*K(t)) == root(h)
                assert root(h*3*U*K(t))*root(h) == (-1)**unit(h)[0]*sign(U)
                assert root(h*3*V)*root(h) == -(-1)**unit(h)[0]*sign(V)
        slope = Q(1, 2) if n == 1 else (y-1)/(x-1)
        X = slope*slope+1-x
        x, y = X, slope*(x-X)-y
    assert hits == [(12, 33), (16, 51), (23, 51), (27, 33)]
    assert pow((1-66)*(-34), 41, 83) == 82
    assert pow((1-102)*(-52), 41, 83) == 1
    R = points[27]
    for _ in range(49):
        R = add_mod(add_mod(R, points[40], m), points[38], m)
    assert 27+49*78 == 3849 and (1-R[0]) % p == 33
    assert F(1-R[0]) % m == 78*p**2
    print("PASS: quartic, 33 odd specializations, 83-adic lift at 3849")


if __name__ == "__main__":
    replay()
