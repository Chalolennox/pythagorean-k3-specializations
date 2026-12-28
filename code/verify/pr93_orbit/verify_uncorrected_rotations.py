# Observed runtime about 0.17 s with assertions enabled (standard library).
"""Whole rotations of the uncorrected cubic space. AI-assisted with ChatGPT.
Python 3.10+, standard library. Run with assertions. The exhaustive
constructor is a definition for small inputs, not a fast counting algorithm.
"""
from itertools import product
from math import gcd, isqrt


def roots(n, a, lifted):
    m = n if lifted else 1
    return [x for x in range(n) if (x**3-m*a*x) % (m*n) == 0]


def add(x, y, n, a, lifted):
    m = n if lifted else 1
    assert x*y % m == 0
    return (x+y)*(1-3*(x*y//m)*pow(2*a, -1, n)) % n


def basis(n, a, lifted):
    space = roots(n, a, lifted)
    span = {0}
    generators = []
    for x in space:
        if x not in span:
            generators.append(x)
            span = {add(y, c*x, n, a, lifted) for y in span for c in (-1, 0, 1)}
    assert span == set(space) and len(span) == 3**len(generators)
    return generators


def check_rotation(n, a, generators=None):
    # X(D), X(-D), B(D), B(-D), with X(D) the original slice.
    specs = [(a, False), (-a, False), (a, True), (-a, True)]
    if generators is None:
        generators = [(i, x) for i, (b, lift) in enumerate(specs)
                      for x in basis(n, b, lift)]
    dim = len(generators)
    assert (n % 4 == 1) == (dim % 2 == 0)
    if dim % 2:
        return
    nx = sum(i == 0 for i, x in generators)

    def decode(coeffs):
        z = [0]*4
        for c, (i, x) in zip(coeffs, generators):
            z[i] = add(z[i], c*x, n, *specs[i])
        return tuple(z)

    J = {}
    for c in product((-1, 0, 1), repeat=dim):
        r = tuple(v for i in range(0, dim, 2) for v in (-c[i+1], c[i]))
        z = decode(c)
        for w, (b, lift) in zip(z, specs):
            m = n if lift else 1
            assert (w**3-m*b*w) % (m*n) == 0
        J[z] = decode(r)
    assert len(J) == 3**dim and set(J) == set(J.values())
    assert all(J[J[z]] == tuple(-x % n for x in z) for z in J)
    projected = {w[1:] for z, w in J.items() if not any(z[1:])}
    assert len(projected) == 3**(nx % 2)
    return J


def witness(p, d, k, t, r, s):
    assert all(p % j for j in range(2, isqrt(p)+1))
    x = y = 1
    for i in range(1, d):
        if i == k:
            assert (1-x) % p == t
        if i == d-1:
            assert (x, y) == (1, p-1)
            break
        slope = (p+1)//2 if i == 1 else (y-1)*pow(x-1, -1, p) % p
        x = (slope*slope+1-x) % p
        y = (slope*(1-x)-1) % p
    assert 3621 % d == k and 8924 % d == 0
    assert (t**6-30*t**4-24*t*t-1) % p == 0
    g = 2*t*(1-t*t) % p
    assert r*r % p == (-s*s) % p == g and g


if __name__ == "__main__":
    for n in range(1, 202, 2):
        for a in range(1, min(n+1, 10)):
            if gcd(n, a) == 1:
                check_rotation(n, a)
    for n in (343, 441, 625, 1225):
        check_rotation(n, 1)
    print("Small moduli including repeated prime powers passed")
    p, q = 307, 7743563
    N, D = p*q, 1093680
    assert N == 2377273841
    for l in (p, q):
        assert all(l % i for i in range(2, isqrt(l)+1))
    u, v = -40, 9
    assert N == abs(u**6-30*u**4*v**2-24*u**2*v**4-v**6)
    assert D == 2*u*v*(v*v-u*u)
    A, B = 1424815592, 1459346297
    assert (A % p, A % q, B % p, B % q) == (41, 0, 0, 3556453)
    J = check_rotation(N, D, [(0,A), (1,B)])
    assert J[A,0,0,0] == (0,B,0,0)
    print("3P: all nine images", J)
    witness(197, 92, 33, 34, 76, 79)
    witness(2293, 388, 129, 1743, 850, 954)
    print("Both recurring original and reflected planes verified")
