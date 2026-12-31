"""Fixed determinant returns, PR #93. AI-assisted with ChatGPT.
Python 3.10+ and SymPy. Use assertions.
"""
from math import gcd
from verify_root_parameter_transport import certify
from verify_indefinite_transport import W1, W2, SEED, M, F, D, PSTAR, RSTAR

if not __debug__:
    raise RuntimeError("Enable assertions")


def advance(a, b, k):
    c = tuple(k*y-x for x, y in zip(a, b))
    assert b[1]*c[0]-b[0]*c[1] == M and gcd(*c) == 1
    return c


def check_point(pt, factors, eligible):
    u, v = pt
    # Direct Lucas certificates for all listed primes, then exact division.
    rem = abs(F(u, v))
    for p in factors:
        certify(p)
        assert rem % p == 0
        while rem % p == 0:
            rem //= p
    assert rem == 1 and all(p >= 5 for p in factors)
    assert [p for p in factors if pow(D(u, v), (p-1)//2, p) == 1] == eligible
    assert gcd(u, v) == 1 and 0 < 4*u < 3*v
    assert u*v % 3 == 0 and (u-RSTAR*v) % PSTAR
    assert (u % 8 == 0 and v % 2 == 1) or (v % 4 == 2 and u % 2 == 1)
    print(pt, "eligible", eligible)


def vector(r):
    b, a = r
    return tuple(a*x+b*y for x, y in zip(W1, W2))


def check():
    b3 = advance(W1, W2, 48)
    b4 = advance(W2, b3, 48)
    b5 = advance(b3, b4, 48)
    b6 = advance(b4, b5, 48)
    alt = advance(b3, b4, 240)
    check_point(b5, [19, 197, 1072415173, 108047721966079651411,
                     41293291696659013549199729], [19, 197, 108047721966079651411])
    check_point(b6, [19, 197, 10427, 30509, 342733151,
                     535340771696555590854585214671814841195138404409],
                [19, 197, 30509])
    p = 2110888372278396850448195464301769345827899447076795333
    check_point(alt, [19, 197, 35491, p], [19, 197, 35491, p])
    assert alt == (11142971664, 15266537609)
    assert [gcd(*vector(r)) for r in [(217, 1), (218, 1), (435, 2)]] == [19, 197, 1]
    path = [(0, 1), (-1, 84), (-14, 1177), (-253, 21270), (-773, 64987), (-1293, 108704)]
    assert vector(path[0]) == W1 and vector(path[-1]) == SEED
    assert all(gcd(*vector(r)) == 1 for r in path)
    for r, s in zip(path, path[1:]):
        assert abs(r[0]*s[1]-r[1]*s[0]) == 1
        x, y = vector(r), vector(s)
        assert abs(x[0]*y[1]-x[1]*y[0]) == M
    print("Primitive bridge verified", list(map(vector, path)))


if __name__ == "__main__":
    check()
