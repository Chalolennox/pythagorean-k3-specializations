"""Translated branch at m=864k+3. AI-assisted, PR #93.
Python 3.10+, standard library. Run with assertions enabled. About 0.3 seconds.
"""
from fractions import Fraction as Q
from math import gcd, isqrt

if not __debug__:
    raise RuntimeError("Enable assertions")


def F(u, v=1):
    return u**6 - 30*u**4*v**2 - 24*u**2*v**4 - v**6


def translated(k, modulus):
    # Adjacent multiples, starting at O,P. Difference P has x=1.
    a, b, c, d = 1, 0, 1, 1
    for j in bin(864*k+3)[2:]:
        u, v = (a*c-2*b*d)**2 % modulus, (a*d-b*c)**2 % modulus
        if j == "1":
            a, b = c, d
        x = (a*a-2*b*b)**2 % modulus
        y = 4*a*b*(a*a-2*a*b+2*b*b) % modulus
        a, b, c, d = (x, y, u, v) if j == "0" else (u, v, x, y)
        assert gcd(a, b, modulus) == gcd(c, d, modulus) == 1
    return a-2*b, a


def lift():
    p, modulus = 83, 83**2

    def red(x):
        return x.numerator*pow(x.denominator, -1, modulus) % modulus

    x = y = Q(1)
    points = {}
    for n in range(1, 40):
        points[n] = x, y
        if n == 39:
            break
        m = Q(1, 2) if n == 1 else (y-1)/(x-1)
        x = m*m + 1 - x
        y = m*(1-x) - 1
    z = red(-x/y)
    assert z == 7*p
    assert [h for h in range(13) if F(*translated(h, p)) % p == 0] == [0, 1, 11, 12]
    for h, raw, expected in [(0, (6225,415), (40,10,79)),
                             (1, (3901,2407), (35,29,36)),
                             (11, (4067,3154), (33,54,4)),
                             (12, (2241,4731), (25,73,44))]:
        q, r = divmod(864*h+3, 39)
        x, y = points[r]
        assert tuple(F(*translated(h+13*j, modulus)) % modulus for j in (0,1)) == raw
        A, B, hit = expected
        for j in range(p):
            u, v = translated(h+13*j, modulus)
            t = u*pow(v, -1, modulus) % modulus
            # Independent tangent expansion in the local coordinate -x/y at O.
            assert t % p == (18 if h in (1,11) else 65)
            assert (6*t**5 - 120*t**3 - 48*t) % p == (5 if h in (1,11) else 78)
            assert t == red(1 - 2/x + (4*y/x**2)*z*(q+288*j))
            assert pow(2*t*(1-t*t), 41, p) == (1 if h in (1,11) else p-1)
            assert F(t) % modulus == p*((A+B*j) % p)
            assert (F(t) % modulus == 0) == (j == hit)
        print("h, A, B, square digit:", h, A, B, hit)


def clocks():
    # Walk nP to -P using affine addition. Translate by T via x -> 2/x.
    active = {}
    for p in range(5, 1001, 2):
        if any(p % j == 0 for j in range(2, isqrt(p)+1)):
            continue
        x = y = n = 1
        hits = set()
        while True:
            if x:
                t = (1-2*pow(x, -1, p)) % p
                if F(t) % p == 0 and pow(2*t*(1-t*t), (p-1)//2, p) == 1:
                    hits.add(n)
            if (x,y) == (1,p-1):
                break
            m = pow(2,-1,p) if n == 1 else (y-1)*pow(x-1,-1,p) % p
            x = (m*m+1-x) % p
            y = (m*(1-x)-1) % p
            n += 1
            assert n <= 2*p+1
        r = n+1
        d = r//gcd(r,864)
        residues = {j for j in range(d) if (864*j+3) % r in hits}
        if residues:
            active[p] = d, residues
    assert set(active) == {83,397,491,617,673,811,907}
    assert [[p for p,(d,H) in active.items() if k%d in H]
            for k in (326,327,328)] == [[83],[],[397]]
    counts = [1] + [0]*7
    period = 1
    for group in [(83,673),(397,),(491,),(617,),(811,),(907,)]:
        length = max(active[p][0] for p in group)
        assert gcd(period,length) == 1 and all(length % active[p][0] == 0 for p in group)
        period *= length
        hist = [0]*8
        for k in range(length):
            mask = 0
            for p in group:
                d, hits = active[p]
                for j in range(3):
                    if (k+j) % d in hits:
                        mask ^= 1 << j
            hist[mask] += 1
        print(group, hist)
        counts = [sum(counts[j]*hist[i^j] for j in range(8)) for i in range(8)]
    assert sum(counts) == period == 58087565190655
    assert Q(counts[5],period) == Q(870154334756,58087565190655)
    assert Q(counts[2],period) == Q(103975256557,754383963515)
    print("W_X (+,-,+)", Q(counts[5], period))
    print("W_X (-,+,-)", Q(counts[2], period))


if __name__ == "__main__":
    lift()
    clocks()
