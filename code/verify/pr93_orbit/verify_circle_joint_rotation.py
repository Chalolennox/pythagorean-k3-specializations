"""Original and octic companion on the rational circle, PR #93.
Python 3.10+, SymPy, assertions. AI-assisted with ChatGPT.
"""
from fractions import Fraction as Q
from math import gcd, prod
import sympy as sp

if not __debug__:
    raise RuntimeError("Enable assertions")


def twist(t):
    A, B = (1-t*t)/(1+t*t), 2*t/(1+t*t)
    s = 144-6*B/A
    return s**3+4*A*s-8*B


def check_support():
    t = sp.Symbol("t")
    f = t**6-30*t**4-24*t**2-1
    g = (46647*t**8+11663*t**7-92304*t**6-11634*t**5-54*t**4
         -11640*t**3+92376*t**2+11665*t-46665)
    assert sp.cancel(twist(t)-64*g/((t*t-1)**3*(1+t*t))) == 0
    g43 = sp.Poly(g, t, modulus=43)
    assert g43.degree() == 8 and g43.is_irreducible
    assert [g.subs(t, a) for a in (-1, 0, 1)] == [-54, -46665, 54]
    assert sp.resultant(g, f, t) == 2**8*3**42*767397887**2
    assert sp.resultant(g, t*t+1, t) != 0


def chi(a):
    assert a % 2
    return 1 if a % 4 == 1 else -1


def unit(x):
    assert x
    while x % 2 == 0:
        x //= 2
    return x


def check_dyadic():
    # Each tuple gives (mean of raw local bit, corrected factor, product).
    means = []
    for sign, C in [(1, [1, 1, -1, -1]), (-1, [-1, 1, -1, 1])]:
        bits = [chi(sign-j) for j in range(0, 8, 2)]
        means.append((sum(bits), sum(C), sum(a*b for a, b in zip(bits, C))))
    assert means == [(0, 0, 0), (0, 0, 4)]
    for u in range(-60, 61):
        for v in range(1, 61):
            if gcd(u, v) != 1 or abs(u) == v:
                continue
            d = twist(Q(u, v))
            h = chi(unit(d.numerator*d.denominator))
            if u % 2 == 0:
                assert h == chi(1-u*pow(v, -1, 4))
            elif v % 2 == 0:
                assert h == chi(-1-v*pow(u, -1, 4))
            else:
                a = unit(v*v-u*u)*unit(v*v+u*u)
                b = u*v*unit(v*v+u*u)
                assert h == chi(-3*b*a)
                e = twist(Q(-u, v))
                assert h == -chi(unit(e.numerator*e.denominator))


def factors(n):
    fac = sp.factorint(abs(n))
    assert prod(p**e for p, e in fac.items()) == abs(n)
    assert all(p < 2**64 and sp.isprime(p) for p in fac)
    return fac


def dimensions(u, v):
    N = abs(u**6-30*u**4*v**2-24*u**2*v**4-v**6)
    D = 2*u*v*(v*v-u*u)
    assert gcd(N, 6*D) == 1
    a = sum(pow(D, (p-1)//2, p) == 1 for p in factors(N))
    d = twist(Q(u, v))
    m = d.numerator*d.denominator
    h = sum(p % 4 == 3 and e % 2 == 1 for p, e in factors(m).items())
    assert (-1)**h == (1 if m > 0 else -1)*chi(unit(m))
    return a, a+h, 2*a+h


if __name__ == "__main__":
    check_support()
    check_dyadic()
    for u, v, dims in [(3, 50, (2, 4, 6)), (-3, 50, (1, 5, 6)),
                       (3, 8, (2, 5, 7)), (-3, 8, (1, 6, 7))]:
        assert dimensions(u, v) == dims
        print(Q(u, v), dims)
    p = 767397887
    delta = (1-Q(1, 2*(p+1)))/(p+1)
    nu = Q(7, 36)*(1-2*delta)
    print("Raw and corrected agreement", float((1+nu)/2))
