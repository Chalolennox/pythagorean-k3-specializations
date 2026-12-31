# Observed runtime about 3.4 s with assertions enabled (SymPy).
"""Orbit summation kernel for PR #93. AI-assisted with ChatGPT.
Python 3.10+, SymPy (via the order verifier). Run with assertions.
"""
from collections import Counter
from itertools import product
from math import gcd

from verify_whole_action_returns import ROWS, orbit, eligible, prime
from verify_order_pair_rotation import values, read

if not __debug__:
    raise RuntimeError("Enable assertions")

EXTRA = [(307, 163, 3, 132), (1483, 761, 50, 846), (2131, 1031, 388, 1690)]
TYPES = [(1, 0), (1, 1), (1, -1), (0, 1)]
FIELD = list(product(range(3), repeat=2))


def small_orbit(p, d):
    # Check exact composite order by reaching -P for the first time at d-1.
    assert prime(p)
    x = y = 1
    ts = [None]
    for j in range(1, d):
        ts.append((1-x) % p)
        assert (y*y-x**3+2*x*x-2*x) % p == 0
        if j == d-1:
            assert (x, y) == (1, p-1)
            return ts
        assert j == 1 or x != 1
        m = (p+1)//2 if j == 1 else (y-1)*pow(x-1, -1, p) % p
        x = (m*m+1-x) % p
        y = (m*(1-x)-1) % p
    raise AssertionError("unexpected order")


def row(p, t):
    a, b = values(t, p)
    if not a:
        return (0, int(bool(b)))
    if not b:
        return (1, 0)
    assert a == b or (a+b) % p == 0
    return (1, 1 if a == b else -1)


def third(p, t, w, c):
    assert (w*w-1+t) % p == 0 and eligible(p, t)
    assert values(t, p) == (0, 0)
    m = 2*t*(1-t*t)*pow(3, -1, p) % p
    for sign in (-1, 1):
        z = read((1, 3*pow(sign*w, -1, p)), m, 1, p)
        assert z == sign*c % p and z*(z*z-3*m) % p == 0


def crt(conditions):
    a, step = 0, 1
    for r, d in conditions:
        g = gcd(step, d)
        assert (r-a) % g == 0
        k = (r-a)//g * pow(step//g, -1, d//g) % (d//g)
        a += step*k
        step *= d//g
    assert 0 < a < step and all(a % d == r and step % d == 0 for r, d in conditions)
    return a, step


def encode(M, z):
    x, y = z
    return tuple((a*x+b*y) % 3 for a, b in M)


def decode(M, v):
    (a, b), (c, d) = M
    h = pow(a*d-b*c, -1, 3)
    return encode(((h*d, -h*b), (-h*c, h*a)), v)


def add(z, w):
    return tuple((a+b) % 3 for a, b in zip(z, w, strict=True))


def check():
    rows = ROWS + EXTRA
    assert len(rows) == len({p for p, *_ in rows}) == len({q for _, q, _, _ in rows}) == 51
    types = {}
    conditions = []
    for p, q, r, t in rows:
        assert 0 < r < q and orbit(p, q)[r] == t and eligible(p, t)
        types[p] = row(p, t)
        conditions.append((r, q))
    assert Counter(types.values()) == dict(zip(TYPES+[(0, 0)], [13, 17, 13, 7, 1]))
    assert (61681, 15413, 15349, 20322) in rows
    assert small_orbit(823, 426)[215] == 816
    third(823, 816, 255, 669)
    third(61681, 20322, 321, 33531)
    ts = small_orbit(6653, 3348)
    assert ts[3023] == 3572 and not eligible(6653, ts[5])
    third(6653, 3572, 1485, 0)
    conditions.append((215, 426))
    off, on = [crt(conditions+[(r, 3348)]) for r in (5, 3023)]
    assert off[1] == on[1] and off[0] != on[0]
    print("6653 absent from eligible support / present:", off[0], on[0])
    print("step:", on[1])

    order = [p for kind in TYPES for p in sorted(types) if types[p] == kind]
    pairs = list(zip(order[:25], order[25:], strict=True)) + [(823, 61681)]
    for p in pairs[-1]:
        types[p] = (1, 0) if p % 4 == 3 else (0, 1)
    assert len({p for pair in pairs for p in pair}) == 52
    matrices = [(types[p], types[q]) for p, q in pairs]
    for M in matrices:
        for z in FIELD:
            assert decode(M, encode(M, z)) == z
            for w in FIELD:
                assert encode(M, add(z, w)) == add(encode(M, z), encode(M, w))

    def total(v):
        s = (0, 0)
        for M, x in zip(matrices, v, strict=True):
            s = add(s, decode(M, x))
        return s

    m = len(pairs)
    assert m == 26
    for z in FIELD:
        assert total([encode(M, z) for M in matrices]) == add(z, z)
    assert Counter(add(z, w) for z in FIELD for w in FIELD) == {z: 9 for z in FIELD}
    # On deleting the first block these columns are an invertible block diagonal matrix.
    for j in range(1, m):
        for z in [(1, 0), (0, 1)]:
            v = [(0, 0)]*m
            v[0] = encode(matrices[0], add(z, z))
            v[j] = encode(matrices[j], z)
            assert total(v) == (0, 0)
    print("pairs:", m, "kernel size:", 9**(m-1), "selected roots:", 9**m)


if __name__ == "__main__":
    check()
