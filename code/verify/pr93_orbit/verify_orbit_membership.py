# Observed runtime about 0.36 s with assertions enabled (standard library).
"""Check the orbit membership criterion by height. Standard library, assertions."""
from fractions import Fraction
from math import gcd, isqrt


def square(n):
    return n >= 0 and isqrt(n)**2 == n


def scan(H):
    for b in range(1, isqrt(H)+1):
        v = b*b
        for a in range(1, isqrt(H+v)+1):
            u = v-a*a
            if gcd(u,v) == 1 and square(u*u+v*v):
                assert u == 0 or not square(v+u)
                yield Fraction(u,v)


def multiples(H):
    x = y = Fraction(1)
    n = 1
    # h_x(P) >= log(2)/4 in the doubled canonical normalization.
    # Height <= H for t implies height <= 2H for x.
    while 2**(n*n) <= (4*H)**4:
        t = 1-x
        u,v = t.as_integer_ratio()
        if max(abs(u),v) <= H:
            yield n,t
        m = Fraction(1,2) if n == 1 else (y-1)/(x-1)
        x = m*m + 1-x
        y = m*(1-x)-1
        n += 1


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    for p in (3,5):
        size = 1 + sum((y*y-x**3+2*x*x-2*x) % p == 0
                       for x in range(p) for y in range(p))
        assert size == {3:6,5:8}[p]
    H = 10**6
    orbit = dict(multiples(H))
    assert set(scan(H)) == set(orbit.values())
    print("Height bound", H)
    for n,t in orbit.items():
        print(n, t)
