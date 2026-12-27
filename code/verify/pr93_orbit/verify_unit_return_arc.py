"""Unit perturbations on a return progression, Python 3.10+.
AI-assisted with ChatGPT. Standard library only. Run with assertions.
Allow about 2 seconds on a typical laptop.
"""
from itertools import product
from fractions import Fraction
from math import comb, gcd, prod, isqrt

if not __debug__:
    raise RuntimeError("Enable assertions")


def F(t):
    return t**6 - 30*t**4 - 24*t*t - 1


def square(a,p):
    c = pow(a,(p-1)//2,p)
    assert c in (1,p-1)
    return c == 1


def H(p,D,t):
    return 1 + 2*square(-D*t,p) + 2*square(D,p)*(1+2*square(-D,p))


def driver():
    p = 4241
    assert all(p % d for d in range(2,isqrt(p)+1))
    q = p*p
    x = y = 1
    for n in range(1,1029):
        assert (y*y-x**3+2*x*x-2*x) % q == 0
        if n == 2:
            t = 1-x
            assert (4*t-3) % q == 0
            assert F(t) % q == 2691*p
            D = 2*t*(1-t*t)
            assert square(D,p) and not square(1-2691,p)
            assert H(p,D,-1) == 9 and H(p,D,-1+2691) == 7
        if n == 1028:
            assert (x%p,y%p) == (1,p-1)
            break
        m = pow(2,-1,q) if n == 1 else (y-1)*pow(x-1,-1,q) % q
        x = (m*m+1-x) % q
        y = m*(1-x)-1
    assert 1029*p == 4363989
    assert F(-6) > 0 > F(-5)
    assert 6*25**2-120*25-48 > 0
    assert pow(7,7,29) == 1 and pow(9,7,29) == 28
    # Direct verification on both prime factors at 2P.
    N = 97543
    assert N == 23*p and 2*3*4*(4*4-3*3) == 168
    c = F(Fraction(3,4))/p
    assert gcd(c.denominator,N) == 1
    lam = (c.numerator*pow(c.denominator,-1,N)-1) % N
    assert gcd(lam,N) == 1
    counts = []
    for a in (-1,lam):
        total = 1
        for l in [23,p]:
            h = sum(1 for x in range(l) if x*(x*x-168) % l == 0
                    for y in range(l) if y*(y*y+a*168+(1-a)*x*x) % l == 0)
            assert h == H(l,168,a)
            total *= h
        counts.append(total)
    assert counts == [9,7]
    print("Order, quotient, counts at 2P:",1029,2691,counts)


def eligible_progression():
    # (prime, order, index, F(t_index)/p mod p)
    data = [(83, 39, 23, 52), (307, 163, 3, 226),
            (6907, 1151, 6, 873), (4241, 1029, 2, 2691)]
    residue, step = 1, 2
    for p, d, a, quotient in data:
        assert all(p % j for j in range(2, isqrt(p) + 1))
        q = p*p
        x = y = 1
        assert 1 < a < d - 1
        for j in range(1, d):
            assert (y*y - x**3 + 2*x*x - 2*x) % q == 0
            if j == a:
                t = 1 - x
                assert 0 < quotient < p and F(t) % q == p*quotient
                assert square(2*t*(1-t*t), p)
            if j == d - 1:
                assert (x % p, y % p) == (1, p-1)
                break
            if j == 1:
                m = pow(2, -1, q)
            else:
                assert (x-1) % p
                m = (y-1)*pow(x-1, -1, q) % q
            x = (m*m + 1 - x) % q
            y = (m*(1-x) - 1) % q
        # Generalized CRT. The orders 39 and 1029 share 3.
        g = gcd(step, d*p)
        assert (a-residue) % g == 0
        h = d*p//g
        residue += step * (((a-residue)//g)*pow(step//g, -1, h) % h)
        step *= h
        if p == 6907:
            assert (residue, step) == (1944848089488977, 2575511269786338)
            print("Three eligible primes:", residue, step)
    assert (residue, step) == (2125816069373383942487, 3746500950241203794094)
    assert residue % 2 and step % 2 == 0
    assert all((residue-a) % (d*p) == step % (d*p) == 0 for p, d, a, _ in data)
    print("With 4241:", residue, step)


def four_residues():
    # A negative quarter step has the distribution of a positive one
    # shifted by -1. Check every possible shift and both middle-type cases.
    for m in range(1, 65):
        counts = [sum(comb(m, j) for j in range(r, m+1, 4)) for r in range(4)]
        for negative in range(m+1):
            values = [counts[(r+negative) % 4] for r in range(4)]
            assert sum(values) == 2**m
            for r, c in enumerate(values):
                assert 2*(c + values[(r+2) % 4]) == 2**m
                error = abs(Fraction(c, 2**m) - Fraction(1, 4))
                assert error <= Fraction(1, 2**(1+(m+1)//2))
                if m >= 3:
                    assert 8*c >= 2**m
    print("Four-residue bounds through 64 quarter steps: PASS")


def table():
    # Types are ineligible, eligible split and eligible inert.
    factors = [(1,3),(9,7),(5,3)]
    for a,b in factors:
        print(a,b,pow(b*pow(a,-1,29),7,29))
    for types in product(range(3),repeat=3):
        results = {pow(prod(factors[t][j] for t,j in zip(types,bits)),7,29)
                   for bits in product(range(2),repeat=3)}
        assert {1,28} <= results
        if 1 not in types:
            assert results == {1, 12, 17, 28}
    checks = 0
    for p in range(3,101,2):
        if any(p % d == 0 for d in range(2,isqrt(p)+1)):
            continue
        for D in range(1,p):
            typ = 0 if not square(D,p) else (1 if p%4 == 1 else 2)
            for a in range(1,p):
                h = H(p,D,a)
                assert h == factors[typ][int(not square(-a,p))]
                assert h == sum(1 for x in range(p) if x*(x*x-D) % p == 0
                                for y in range(p) if y*(y*y+a*D+(1-a)*x*x) % p == 0)
                checks += 1
    print("Direct prime cases, triples:",checks,27)


if __name__ == "__main__":
    driver()
    table()
    eligible_progression()
    four_residues()
