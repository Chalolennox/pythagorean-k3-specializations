"""Exact checks of the eight archived rational compression witnesses.

No dependencies beyond Python 3. Does not certify their prime signatures.
"""
from fractions import Fraction as F
from math import isqrt

ROWS = [
    (3, 0, 3, 7, False),
    (3, 1, 0, 1, True),
    (5, 0, -158, 67, False),
    (8, 1, -9417101, 27690688, False),
    (9, 0, 0, 1, True),
    (9, 1, 185617946390673, 25519736877200, False),
    (11, 1, 1204428626154394, 1055121342626271, False),
    (12, 0, -1070722119633, 909200136899, False),
]


def square(q):
    return (q >= 0 and isqrt(q.numerator)**2 == q.numerator
            and isqrt(q.denominator)**2 == q.denominator)


def invariant(s, t):
    return s*s*t*t - 2*s*t + 4*(s+t)


def step(s, t):
    return (2*t-4)/(t*t)-s


def main():
    good = 0
    for n, branch, a, b, expected in ROWS:
        t = F(a, b)
        d = (1-t)*(1+t*t)
        actual = square(d)
        assert actual == expected
        if actual:
            good += 1
            assert t == 0 and d == 1
            # At t=0 the invariant relation is linear, not quadratic.
            assert invariant(t, F(3, 4)) == 3
        print(f'{n}P'+('+T' if branch else '')+f' t={t} d={d} square={actual}')
    assert good == 2
    # Check the regular recurrence on known adjacent parameters.
    s, t = F(0), F(3, 4)
    assert invariant(s, t) == 3
    u = step(s, t)
    assert u == F(-40, 9) and invariant(t, u) == 3
    assert step(u, t) == s
    # A single coordinate replacement has precisely the two Vieta roots.
    assert t*t*(s+u) == 2*t-4
    print('PASS: 8/8 square tests; 2 compatible, both t=0; 0/6 nonempty archived witnesses compatible.')
    print('PASS: regular recurrence and Vieta reversal on 0, 3/4, -40/9.')


if __name__ == '__main__':
    main()
