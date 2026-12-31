"""Check rectangular sign-matrix completion and actual 10P example.

Run with assertions enabled. Pure Python; imports the certified 10P data.
The orbit-wide existence uses the pole lemma, not a finite experiment.
"""
from itertools import product
from random import Random

from verify_ten_full_transfer import (
    U, V, N, D, PRIMES, P39, leg, prime_certificate, verify
)
from fractions import Fraction


def gram(columns, k):
    return [[sum(c[i]*c[j] for c in columns) % 3
             for j in range(k)] for i in range(k)]


def complete(columns, k):
    """Append sign columns so CC^T = -I, preserving the old columns."""
    assert k >= 1
    assert all(len(c) == k and set(c) <= {-1, 1} for c in columns)
    old = list(columns)
    G = gram(old, k)
    B = [[(-int(i == j)-G[i][j]) % 3 for j in range(k)]
         for i in range(k)]
    lam = (-1-len(old)) % 3
    assert all(B[i][i] == lam for i in range(k))
    coeff = {(): lam}

    def add(key, v):
        coeff[key] = (coeff.get(key, 0)+v) % 3

    for i in range(k):
        for j in range(i+1, k):
            b = B[i][j]-lam
            add((i,j), b)
            add((i,), -b)
            add((j,), -b)
            add((), b)
    C = old + [tuple(-1 if i in key else 1 for i in range(k))
               for key, mult in coeff.items() for _ in range(mult)]
    assert len(C)-len(old) <= 2*(1+k+k*(k-1)//2)
    assert C[:len(old)] == old
    assert gram(C, k) == [[2*int(i == j) for j in range(k)]
                          for i in range(k)]
    return C


def valuation(n, p):
    assert n != 0
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e


def check_ten():
    verify(False)
    rows = [p for p in PRIMES if p % 4 == 3]
    assert rows == [547, P39]
    assert all(leg(D,p) == 1 and leg(-D,p) == -1 for p in rows)
    poles = [7, 79, 1831, 2351, 3271]
    for q in poles:
        assert q % 4 == 3 and prime_certificate(q)
        assert N % q
        e = valuation(U+V,q)-valuation(V,q)
        assert e > 0 and e % 2
        for t in (Fraction(U,V), -Fraction(U,V)):
            A, B = (1-t*t)/(1+t*t), 2*t/(1+t*t)
            x = 144-6*B/A
            d = x**3+4*A*x-8*B
            assert valuation(d.numerator,q)-valuation(d.denominator,q) == -3*e
    cols = [tuple(leg(p,q) for p in rows) for q in poles]
    assert cols == [(1,-1),(1,-1),(-1,-1),(1,-1),(1,-1)]
    assert gram(cols,2) == [[2,0],[0,2]]
    # Enumerate the full selected five-dimensional source: each of the
    # nine target vectors has 27 preimages; -C^T selects one canonically.
    def forward(x):
        return tuple(sum(c[i]*a for c,a in zip(cols,x))%3 for i in range(2))
    def reverse(y):
        return tuple(-sum(a*b for a,b in zip(c,y))%3 for c in cols)
    ys = list(product(range(3), repeat=2))
    assert all(forward(reverse(y)) == y for y in ys)
    counts = dict.fromkeys(ys,0)
    for x in product(range(3), repeat=5):
        counts[forward(x)] += 1
    assert set(counts.values()) == {27}
    print("10P: all inert axes covered by five actual common poles; 243 -> 9")


def main():
    assert __debug__
    count = 0
    for k in range(1,5):
        for m in range(4):
            for bits in product((-1,1), repeat=k*m):
                A=[tuple(bits[j*k:(j+1)*k]) for j in range(m)]
                complete(A,k)
                count += 1
    rng = Random(93)
    for k in (5,8,14,30,64):
        for m in (0,1,7,15):
            A=[tuple(rng.choice((-1,1)) for _ in range(k)) for _ in range(m)]
            complete(A,k)
            count += 1
    print("Exact Gram completion checks:",count)
    check_ten()


if __name__ == "__main__":
    main()
