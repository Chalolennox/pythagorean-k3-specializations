# Observed runtime about 0.37 s with assertions enabled (standard library).
"""Exact finite checks for the degree expansion in reciprocity_degree_sum.md.
AI-assisted with ChatGPT. Python 3.10+ standard library, assertions enabled.
"""
from fractions import Fraction as Q
from math import comb, gcd, isqrt

if not __debug__:
    raise RuntimeError("Assertions required")


def prime(n):
    return n > 1 and all(n % d for d in range(2, isqrt(n) + 1))


def valuation(n, p):
    assert n
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e


def points(n):
    x = y = Q(1)
    for j in range(1, n + 1):
        yield x, y
        slope = Q(1, 2) if j == 1 else (y - 1) / (x - 1)
        new_x = slope**2 + 1 - x
        x, y = new_x, slope * (x - new_x) - y


def sign(n):
    assert n
    return 1 if n > 0 else -1


def doubling_check():
    xs = [None] + [x for x, _ in points(131)]
    samples = 0
    for l in range(5, 62):
        if not prime(l):
            continue
        x = xs[l]
        a, b = x.numerator, x.denominator
        z = a*a - 2*b*b
        assert z % 24 == 23
        assert gcd(z, 4*a*b*(a*a - 2*a*b + 2*b*b)) == 1
        assert xs[2*l] == Q(z*z, 4*a*b*(a*a - 2*a*b + 2*b*b))
        samples += 1
    print("Prime-index duplication and congruences:", samples)
    for l, p in [(13, 191), (61, 11777)]:
        assert prime(p) and pow(-6, (p - 1)//2, p) == p - 1
        x = xs[l]
        e = valuation(x.numerator**2 - 2*x.denominator**2, p)
        assert e % 2
        for j in [2*l - 1, 2*l + 1]:
            x = xs[j]
            assert valuation(x.numerator - 2*x.denominator, p) == e
        print("V witness:", l, p, e)
    # Further odd multipliers of 13 in the V witness at 191.
    for j in [25, 27, 77, 79, 129, 131]:
        x = xs[j]
        assert valuation(x.numerator - 2*x.denominator, 191) == 1


def cubic_check():
    xs = [None] + [x for x, _ in points(101)]
    checked = 0
    for n in range(3, 84, 2):
        eps = 1 if n % 4 == 1 else -1
        j = valuation(n-eps, 2)
        other = n + 2**(j+1)
        if other > 101:
            continue
        def odd_unit(k):
            u = xs[k].denominator - xs[k].numerator
            assert valuation(u, 2) == j+1
            return (u // 2**(j+1)) % 4
        assert (odd_unit(n) + odd_unit(other)) % 4 == 0
        checked += 1
    print("Cubic dyadic switches:", checked)


def product_check():
    # Complete small sample at n=3. All listed factors are checked by trial division.
    u, v = -40, 9
    f = u**6 - 30*u**4*v**2 - 24*u*u*v**4 - v**6
    U, V = v - 2*u, -v - u
    primes = [307, 7743563, 89, 31]
    assert all(prime(p) for p in primes)
    assert -f == 307*7743563 and U == 89 and V == 31
    eligible = sum(pow(2*u*v*(v*v-u*u), (p-1)//2, p) == 1 for p in primes[:2])
    inert = sum(p % 4 == 3 for p in primes[:2])
    k = sum((pow(2*u*v*(v*v-u*u), (p-1)//2, p) == 1) != (p % 4 == 3)
            for p in primes[:2])
    m = k + (pow(-7, 44, 89) == 88) + (pow(-6, 15, 31) == 30)
    fitted = -sign(U*V)
    assert fitted * (-1)**m == (-1)**(eligible+inert)
    print("n=3 residual count:", m, "actual sign:", (-1)**eligible)
    for m in range(101):
        partial = 0
        for j in range(m + 1):
            partial += (-2)**j * comb(m, j)
            assert sign(partial) == (-1)**j
        assert partial == (-1)**m
        for z in [Q(1, 3), Q(2, 3), Q(9, 10)]:
            lhs = (1-z)*sum((-z)**j for j in range(m)) + (-z)**m
            assert lhs == (1-z+2*z*(-z)**m)/(1+z)
    print("PASS: partial signs, exact sum, geometric average for m=0..100")


if __name__ == "__main__":
    doubling_check()
    cubic_check()
    product_check()
