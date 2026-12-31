"""Replay the two-prime link to the first odd-branch correction bit.

AI-assisted with ChatGPT (GPT-6). Python 3.10+, assertions enabled.
Uses an affine walk independent of the projective x-coordinate check.
"""
from fractions import Fraction
from math import isqrt, lcm
from orbit64 import add64, M
from orbit_local import xcoord

if not __debug__:
    raise RuntimeError('Run with assertions enabled')


def walk(p, r):
    assert p % 4 == 1 and all(p % j for j in range(2, isqrt(p)+1))
    x, y = 1, 1
    hits = []
    for n in range(1, r):
        assert (y*y - x*(x*x - 2*x + 2)) % p == 0
        X, Z = xcoord(n, p)
        assert Z and X == x*Z % p
        t = (1-x) % p
        if (t**6 - 30*t**4 - 24*t**2 - 1) % p == 0:
            symbol = pow(2*t*(1-t*t), (p-1)//2, p)
            assert symbol in (1, p-1)
            hits.append((n, t, 1 if symbol == 1 else -1))
        if n == r-1:
            assert (x, y) == (1, p-1)
            assert xcoord(r, p)[1] == 0
        else:
            slope = (p+1)//2 if n == 1 else (y-1)*pow(x-1, -1, p) % p
            x = (slope*slope + 1 - x) % p
            y = (slope*(1-x) - 1) % p
    print(p, 'period', r, 'sextic hits (index, t, symbol)', hits)
    return hits


def check():
    hits = walk(1229, 616)
    other = walk(9749, 1624)
    assert hits == [(137,39,1), (287,176,-1), (329,176,-1), (479,39,1)]
    assert other == [(83,1156,1), (1541,1156,1)]
    A = {n for n, _, e in hits if e == 1}
    B = {n for n, _, e in other if e == 1}
    length = lcm(616, 1624)
    assert length == 17864
    sums = [0, 0]
    counts = [0, 0]
    pairs = []
    q = pow(5, -1, M)
    phi = 0
    for n in range(1, length+1):
        phi = add64(phi, q)
        if n % 2 == 0:
            continue
        d = (phi - q*n) % 128
        assert d in (0, 64)
        bit = d // 64
        assert (-1)**bit == (-1)**(((n*n-1)//8) % 2)
        a, b = n % 616 in A, n % 1624 in B
        assert not (a and b)
        assert a == (bit == 0 and n % 308 in {137,171})
        assert b == (bit == 1 and n % 812 in {83,729})
        counts[bit] += 1
        sums[bit] += (-1)**(a+b)
        if (a and (n+2) % 1624 in B) or (b and (n+2) % 616 in A):
            pairs.append(n)
        if n % 8932 == 4141:
            k = (n-4141)//8932
            assert a == ((n+2) % 1624 in B) == (k % 2 == 1)
            assert not b and (n+2) % 616 not in A
            assert bit == 1-k%2
            assert ((n+2) % 8 in (3,5)) == (k % 2 == 1)
    assert pairs == [4789, 13073]
    means = [Fraction(s, c) for s, c in zip(sums, counts)]
    coeff = Fraction(sums[0]-sums[1], sum(counts))
    assert counts == [4466,4466] and means == [Fraction(75,77), Fraction(201,203)]
    assert coeff == Fraction(-18,2233)
    print('Conditional means:', *means, 'character coefficient:', coeff)
    print('Both primes at adjacent odd slots, either order, starts mod', length, pairs)
    print('At n = 4141 + 8932*k both designated signs equal (-1)^k.')
    print('PASS')


if __name__ == '__main__':
    check()
