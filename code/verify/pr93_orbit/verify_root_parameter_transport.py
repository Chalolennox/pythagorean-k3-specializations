"""Root-supported changes of rational circle parameter for PR #93.
Python 3.10+, SymPy. AI-assisted with ChatGPT. Run with assertions.
"""
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import gcd, prod
from sympy import factorint

if not __debug__:
    raise RuntimeError("Enable assertions")


@cache
def certify(p):
    if p == 2:
        return
    assert p > 2 and p % 2
    factors = proven_factors(p-1)
    # Lucas criterion with a full certified factorization of p-1.
    for a in range(2, min(p, 1000)):
        if pow(a, p-1, p) == 1 and all(
                gcd(pow(a, (p-1)//q, p)-1, p) == 1 for q in factors):
            return
    raise AssertionError(p)


def proven_factors(n):
    f = {int(p): int(e) for p, e in factorint(n).items()}
    assert n > 0 and prod(p**e for p, e in f.items()) == n
    for p in f:
        certify(p)
    return f


def add(x, y, D, N):
    return (x+y)*(1-3*x*y*pow(2*D, -1, N)) % N


def data(u, v):
    assert gcd(u, v) == 1 and v > 0
    N = abs(u**6-30*u**4*v**2-24*u**2*v**4-v**6)
    D = 2*u*v*(v*v-u*u)
    assert gcd(6*D, N) == 1
    f = proven_factors(N)
    eligible = sorted(p for p in f if pow(D, (p-1)//2, p) == 1)
    assert all(e == 1 for e in f.values())
    A, B = Q(v*v-u*u, v*v+u*u), Q(2*u*v, v*v+u*u)
    s = 144-6*B/A
    d = s**3+4*A*s-8*B
    assert d > 0 and gcd(N, d.numerator*d.denominator) == 1
    g = proven_factors(d.numerator*d.denominator)
    transfer = sorted(p for p, e in g.items() if p % 4 == 3 and e % 2)
    # Small-place charts for the original and relative signs.
    assert u*v % 3 == 0 and (u-719407763*v) % 767397887
    assert (u+v) % 2 == 1
    c = u*u+v*v
    a, b = (v*v-u*u)*pow(c, -1, 16) % 16, 2*u*v*pow(c, -1, 16) % 16
    if v % 2:
        assert u % 8 == 0 and (a, b) == (1, 0) and c % 8 == 1
    else:
        assert v*pow(u, -1, 8) % 8 in (2, 6)
        assert (a, b) in ((7, 4), (7, 12)) and c % 8 == 5
    print(Q(u, v), f, eligible, transfer)
    return N, D, eligible, transfer


def transport(x, source, target, M):
    u, v = source
    a, b = target
    N = abs(a**6-30*a**4*b**2-24*a**2*b**4-b**6)
    assert (a*v-b*u) % M == 0 and N % M == 0 and gcd(M, N//M) == 1
    scale = pow(b*pow(v, -1, M), 2, M)
    return x*scale*(N//M)*pow(N//M, -1, M) % N


def check():
    p0, p1 = (-7, 6), (240, 329)
    p2 = tuple(84*y-x for x, y in zip(p0, p1))
    bad = tuple(y-24*x for x, y in zip(p0, p1))
    assert p2 == (20167, 27630) and bad == (408, 185)
    N, D, _, _ = data(*p0)
    A, B = 1490699, 431319
    z = add(A, B, D, N)
    M = N//gcd(N, z)
    assert z == 1922018 and M == 19*197
    assert p0[0]*pow(p0[1], -1, 19) % 19 == 2
    assert pow((1-2)*(1+2**2), 9, 19) == 18
    assert p1[0]*6+7*p1[1] == p2[0]*p1[1]-p1[0]*p2[1] == M
    labels = list(product(range(3), repeat=2))
    roots = {(r, s): ((0, 1, -1)[r]*A+(0, 1, -1)[s]*B) % N for r, s in labels}
    for pt, extra, h in [(p0, [], 2), (p1, [], 2), (p2, [], 4), (bad, [7], 2)]:
        n, d, ps, ts = data(*pt)
        assert ps == sorted([19, 197]+extra) and len(ts) == h
        image = {k: transport(x, p0, pt, M) for k, x in roots.items()}
        assert len(set(image.values())) == 9
        if pt == p0:
            assert image == roots
        for (r, s), x in image.items():
            assert (x**3-d*x) % n == 0
            assert transport(transport(roots[r, s], p0, p1, M), p1, pt, M) == x
            for (i, j), y in image.items():
                assert add(x, y, d, n) == image[(r+i) % 3, (s+j) % 3]
        print("1, i, 1+i:", image[1, 0], image[0, 1], image[1, 1])


if __name__ == "__main__":
    check()
