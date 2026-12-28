# Observed runtime about 5.8 s with assertions enabled (SymPy).
"""Second summation on the original orbit, PR #93. AI-assisted with ChatGPT.
Run with assertions, Python 3.10+ and SymPy.
"""
from collections import Counter
from math import gcd, prod
from sympy import Poly, resultant, symbols

from verify_summation_kernel import (ROWS, EXTRA, TYPES, FIELD, small_orbit, third,
                                     crt, encode, decode, prime, read, add)

# p, t, square root of 1-t, period, index
DATA = [tuple(map(int, line.split())) for line in """6653 3572 1485 3348 3023
24473 18455 11944 6071 4312
29387 15078 4579 14577 13190
42901 22866 17925 21352 16271
52691 34834 5795 26191 14313
52937 39055 15737 13283 8154
61723 51177 6015 30913 26908
82997 18283 9580 41296 5839
88771 7522 13676 44503 29972
102667 67433 7632 51397 35585
177211 163804 55254 88669 65813
180883 46172 66733 90263 75134
198349 91789 87848 98944 75615
219889 199906 50722 55181 30092
221077 151601 53666 110612 62155
254827 253467 5644 127273 72552
303143 165962 50165 151366 93113
329111 137510 63307 54734 40401
353767 99964 116571 176470 131529
372523 558 78322 186149 110733
373207 118243 167959 186178 114417
382649 167707 57862 31973 31011
385897 160097 80708 96643 71100
396919 321298 88288 198242 173175
398117 259572 151415 198932 37111
421633 89999 102139 105569 87183
426331 360633 204555 212969 110656""".splitlines()]
FACTORS = {4: [3833, 10712028617], 6: [642163, 8426106907],
           10: [617, 16493, 246359420221], 11: [23, 239, 5549017, 258162769]}


def units():
    t = symbols('t')
    F = t**6-30*t**4-24*t**2-1
    for k, primes in FACTORS.items():
        g = 1+6*k*k*t*(1+t)
        assert abs(resultant(F, g, t)) == prod(primes)
        for p in primes:
            assert prime(p)
            h = Poly(F, t, modulus=p).gcd(Poly(g, t, modulus=p)).monic()
            assert h.degree() == 1
            a = -int(h.nth(0)) % p
            assert any(pow(z, (p-1)//2, p) == p-1 for z in (1-a, 1+a*a))


def readings(p, t, w):
    m = 2*t*(1-t*t)*pow(3, -1, p) % p
    def C(k):
        return read((1, 3*k*pow(w, -1, p)), m, 1, p)
    def diff(x, y):
        return (x-y)*(1+3*x*y*pow(6*m, -1, p)) % p
    u, v = diff(C(4), C(6)), diff(C(10), C(11))
    assert all(z*(z*z-3*m) % p == 0 for z in (u, v))
    return u, v


def check_fibres():
    for p, t, w, _, _ in DATA[:3]:
        m = 2*t*(1-t*t)*pow(3, -1, p) % p
        h = p-(1 if pow(-m, (p-1)//2, p) == 1 else -1)
        counts = Counter()
        for k in range(p):
            b = 3*k*pow(w, -1, p) % p
            if (1+m*b*b) % p:
                counts[read((1, b), m, 1, p)] += 1
        assert len(counts) == 3 and counts[0] == h//3-1
        assert all(counts[y] == h//3 for y in counts if y)


def check():
    check_fibres()
    units()
    base = [(r, q) for _, q, r, _ in ROWS+EXTRA]+[(215, 426)]
    old = {p for p, *_ in ROWS+EXTRA} | {823}
    assert len({p for p, *_ in DATA} - old) == len(DATA) == 27
    rows = {}
    for p, t, w, d, r in DATA:
        assert 0 < r < d and small_orbit(p, d)[r] == t
        third(p, t, w, 0)
        u, v = readings(p, t, w)
        assert readings(p, t, -w) == (-u % p, -v % p)
        if p == 421633:
            assert (u, v) == (0, 0)
            assert (d, r) == (105569, 87183)
            m = 2*t*(1-t*t)*pow(3, -1, p) % p
            assert read((1, 6*pow(w, -1, p)), m, 1, p) != 0
            continue
        base.append((r, d))
        assert u or v
        h = pow(u or v, -1, p)
        rows[p] = tuple({0: 0, 1: 1, p-1: -1}[z*h % p] for z in (u, v))
        if p in (6653, 29387):
            print(p, (u, v), rows[p])
    assert all(gcd(105569, d) == 1 for _, d in base)
    off, on = [crt(base+[(r, 105569)]) for r in (0, 87183)]
    assert off[1] == on[1] and off[0] != on[0]
    print("starts:", off[0], on[0], "step:", on[1])
    assert Counter(rows.values()) == dict(zip(TYPES, (7, 6, 6, 7)))
    order = [p for kind in TYPES for p in sorted(rows) if rows[p] == kind]
    order[13], order[19] = order[19], order[13]
    pairs = list(zip(order[:13], order[13:], strict=True))
    # Choose the orthogonal coordinate rows for the first example.
    assert pairs[0] == (6653, 29387)
    assert rows[6653] == (1, 0) and rows[29387] == (0, 1)
    print("pairs:", pairs)
    matrices = [(rows[p], rows[q]) for p, q in pairs]
    def total(v):
        result = (0, 0)
        for M, y in zip(matrices, v, strict=True):
            result = add(result, decode(M, y))
        return result
    for x in FIELD:
        assert total([encode(M, x) for M in matrices]) == x
        for M in matrices:
            assert decode(M, encode(M, x)) == x
            for y in FIELD:
                assert encode(M, add(x, y)) == add(encode(M, x), encode(M, y))
    for j in range(1, 13):
        for x in [(1, 0), (0, 1)]:
            v = [(0, 0)]*13
            v[0], v[j] = encode(matrices[0], add(x, x)), encode(matrices[j], x)
            assert total(v) == (0, 0)
    print("selected roots:", 9**13, "kernel:", 9**12)


if __name__ == "__main__":
    check()
