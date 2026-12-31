"""Exact finite checks for the weaker primitive-point window criterion.
AI-assisted with ChatGPT (GPT-6). Python 3.10+, no dependencies.
"""
from itertools import product
from math import gcd, isqrt

if not __debug__:
    raise RuntimeError('Run with assertions enabled')


def counts(q):
    # Direct check on the affine group. A linear matrix with a
    # one-dimensional fixed space fails precisely for translations in im(I-A).
    total = fails = 0
    for a,b,c,d in product(range(q), repeat=4):
        if (a*d-b*c) % q == 0:
            continue
        total += q*q
        if (a,b,c,d) == (1,0,0,1):
            fails += q*q
        elif ((1-a)*(1-d)-b*c) % q == 0:
            fails += len({(((1-a)*x-b*y)%q, ((1-d)*y-c*x)%q)
                          for x,y in product(range(q),repeat=2)})
    assert total == q*q*(q*q-1)*(q*q-q)
    assert fails == q*(q**3-q-1)


def bounds(limit, scale):
    sieve = bytearray([1])*(limit+1)
    for p in range(2, isqrt(limit)+1):
        if sieve[p]:
            sieve[p*p::p] = bytes((limit-p*p)//p+1)
    lo = hi = scale
    count = 0
    for q in range(17, limit+1):
        if not sieve[q] or q == 23:
            continue
        count += 1
        den = q*q*(q*q-1)*(q-1)
        fail = q**3-q-1
        assert fail*q*(q-1) < den
        good = den-fail
        lo = lo*good//den
        hi = (hi*good+den-1)//den
    # Tail union bound over all integers larger than limit.
    return count, lo, hi, lo*(limit-1)//limit


def check():
    for q in (3,5,7,11):
        counts(q)
    # Height inequalities on small primitive inputs. General proof in note.
    for a,b in product(range(1,101),repeat=2):
        if gcd(a,b) != 1:
            continue
        u = (a*a-2*b*b)**2
        v = 4*a*b*(a*a-2*a*b+2*b*b)
        H = max(a,b)
        assert gcd(u,v) in (1,4)
        assert H**4 <= 16*(max(u,v)//gcd(u,v)) <= 128*H**4
    assert 16**9 * 8 < 3**27
    scale = 10**18
    count, lo, hi, lower = bounds(10**6, scale)
    assert count == 78491
    assert 984899*scale < 10**6*lower <= 10**6*hi < 984901*scale
    print('Local counts checked at 3, 5, 7, 11. Height bounds checked through 100.')
    print('Factors through 1000000:',count)
    print('Finite product enclosure, units of 1e-18:',lo,hi)
    print('Infinite product lower bound, units of 1e-18:',lower)
    print('PASS. This is a finite-test limit, not the density of primitive primes.')


if __name__ == '__main__':
    check()
