"""Two continuations on the rational circle. PR #93. AI-assisted with ChatGPT.
Python 3.10+, SymPy, assertions. The infinite statements use the accompanying proof.
"""
from math import gcd, prod
from verify_root_parameter_transport import certify, data, proven_factors, transport, add

if not __debug__:
    raise RuntimeError("Enable assertions")

PSTAR, RSTAR = 767397887, 719407763
M = 19*197
W1, W2, SEED = (240, 329), (20167, 27630), (13029, 38026)


def F(u, v):
    return u**6-30*u**4*v**2-24*u*u*v**4-v**6


def D(u, v):
    return 2*u*v*(v*v-u*u)


def hit(u, v, p, positive):
    certify(p)
    assert v % p and F(u, v) % p == 0 and F(u, v) % (p*p) != 0
    assert pow(D(u, v), (p-1)//2, p) == (1 if positive else p-1)


def check_seed():
    u, v = SEED
    assert 0 < 2*u < v and gcd(u, v) == 1
    assert u*W2[1]-v*W2[0] == -108704*M
    n, d, ps, ts = data(*SEED)
    assert ps == [19, 197, 275159, 539798498779742369]
    assert ts == [3, 7, 467, 3571, 10211, 69239, 277547, 781999]
    assert n == 23*prod(ps)
    for p in ps:
        hit(u, v, p, True)
    hit(u, v, 23, False)
    hit(38, 1, 47, False)
    assert all(p % 4 == 3 for p in (19, 23, 275159, 47))
    assert all(p % 4 == 1 for p in (197, ps[-1]))
    assert gcd(n*47, prod(ts)*PSTAR) == 1
    base = (-7, 6)
    x, y = 1490699, 431319
    roots = set()
    for a in (-1, 0, 1):
        for b in (-1, 0, 1):
            z = a*x+b*y
            z2 = transport(z, base, W2, M)
            z3 = transport(z2, W2, SEED, M)
            assert z3 == transport(z, base, SEED, M)
            assert (z3**3-d*z3) % n == 0
            roots.add(z3)
    assert len(roots) == 9
    assert all(add(a, b, d, n) in roots for a in roots for b in roots)


def check_fixed():
    det = lambda x, y: x[1]*y[0]-x[0]*y[1]
    assert det(W1, W2) == M
    for p, linear, target in [
            (19, lambda u, v: v, 2), (197, lambda u, v: v, 3),
            (PSTAR, lambda u, v: u-RSTAR*v, 453097337)]:
        certify(p)
        a, b = linear(*W1), linear(*W2)
        assert (a*a+b*b-48*a*b) % p == target
        assert pow(target, (p-1)//2, p) == p-1
    assert W1[0] % 24 == 0 and W1[1] % 2 == 1
    assert W2[0] % 2 == 1 and W2[1] % 6 == 0 and W2[1] % 4 == 2
    assert 0 < 3*W2[1]-4*W2[0] and 0 < 3*W1[1]-4*W1[0]
    assert 3*W2[1]-4*W2[0] > 3*W1[1]-4*W1[0]
    a, b = W1, W2
    for expected in ([19, 197, 2969, 7349, 240701, 7393102361], [19, 197, 257]):
        c = tuple(48*y-x for x, y in zip(a, b))
        assert det(b, c) == M
        f = proven_factors(abs(F(*c)))
        ps = sorted(p for p in f if pow(D(*c), (p-1)//2, p) == 1)
        assert ps == expected
        print("Fixed determinant", c, ps)
        a, b = b, c


if __name__ == "__main__":
    check_seed()
    check_fixed()
