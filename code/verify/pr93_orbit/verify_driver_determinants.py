"""Exact reduced driver determinants. PR #93. AI-assisted with ChatGPT.
Python 3.10+ and SymPy. Run with assertions.
"""
from fractions import Fraction as Q
from math import gcd, isqrt

if not __debug__:
    raise RuntimeError("Enable assertions")


def det(a, b):
    return a[0]*b[1]-b[0]*a[1]


def pair(x):
    return x.numerator, x.denominator


def check_doubling_support():
    from sympy import Poly, isprime, resultant, symbols
    x = symbols('x')
    t = 1-x
    f = t**6-30*t**4-24*t*t-1
    g = 3*x**4-8*x**3+12*x**2-4
    assert resultant(f, g, x) == 2**6*19*797*7351
    for p, r in [(19, 18), (797, 219), (7351, 4295)]:
        assert isprime(p)
        h = Poly(f, x, modulus=p).gcd(Poly(g, x, modulus=p)).monic()
        assert h.degree() == 1 and h.eval(r) == 0
        assert pow(r**3-2*r*r+2*r, (p-1)//2, p) == p-1


def check(limit=48):
    check_doubling_support()
    x = y = Q(1)
    rows, translated, den = {}, {}, {}
    for n in range(1, 2*limit+1):
        assert y*y == x**3-2*x*x+2*x
        rows[n] = pair(1-x)
        translated[n] = pair(1-2/x)
        u, v = rows[n]
        den[n] = isqrt(v)
        assert den[n]**2 == v and (v-u) % 2
        assert translated[n] == (-u-v, v-u)
        slope = Q(1, 2) if n == 1 else (y-1)/(x-1)
        x = slope*slope+1-x
        y = slope*(1-x)-1

    assert min(n for n, val in den.items() if val % 19 == 0) == 11
    assert den[11] == 173735193013
    hits = 0
    for m in range(1, limit):
        for n in range(m+1, limit+1):
            d = den[n-m]*den[n+m]
            assert abs(det(rows[m], rows[n])) == d
            assert abs(det(translated[m], translated[n])) == 2*d
            assert d != 3743 and (d % 19 or d % den[11] == 0)
            hits += 1
    for n in range(1, limit-1):
        assert gcd(det(rows[n], rows[n+1]), det(rows[n+1], rows[n+2])) == 1
    for n in range(1, limit//4+1):
        a, b, c = rows[n], rows[2*n], rows[4*n]
        d = det(a, b)
        k, r = divmod(det(a, c), d)
        ell, s = divmod(det(b, c), d)
        assert r == s == 0
        assert c == tuple(k*y-ell*x for x, y in zip(a, b))
    print(hits, "pairs verified on each branch")
    print("Consecutive:", [den[2*n+1] for n in range(1, 7)])
    print("Doubling:", [den[n]*den[3*n] for n in (1, 2, 4)])


if __name__ == "__main__":
    check()
