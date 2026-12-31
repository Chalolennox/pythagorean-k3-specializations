"""Witnesses for dyadic levels 3 through 14 on the original odd orbit.
AI-assisted with ChatGPT (GPT-6). Python 3.10+, assertions enabled.
Run verify_dyadic_levels.py first to regenerate and compare the base census.
"""
import csv
from math import gcd, isqrt, lcm
from pathlib import Path

from orbit_local import xcoord

if not __debug__:
    raise RuntimeError("Assertions required")

# p, order, odd eligible index, readout offset
ROWS = [
    (1229, 616, 137, 0),
    (4021, 2064, 1507, 2),
    (7349, 3616, 2421, 14468),
    (16381, 8256, 3331, 1826),
    (74101, 37248, 2185, 24584),
    (78277, 13056, 5037, 10732),
    (458981, 229888, 41119, 134750),
    (2564053, 1283072, 152319, 11446206),
    (20357, 10240, 1481, 20616),
    (727541, 364544, 123691, 598506),
    (14043973, 7020544, 693417, 15645544),
    (360637, 180224, 15189, 766484),
]


def prime(n):
    return n >= 2 and all(n % i for i in range(2, isqrt(n)+1))


def factors(n):
    for i in range(2, isqrt(n)+1):
        if n % i == 0:
            yield i
            while n % i == 0:
                n //= i
    if n > 1:
        yield n


def hit(n, p):
    x, v = xcoord(n, p)
    if not v:
        return 0
    t = (1-x*pow(v, -1, p)) % p
    if (t**6 - 30*t**4 - 24*t**2 - 1) % p:
        return 0
    e = pow(2*t*(1-t*t), (p-1)//2, p)
    assert e in (1, p-1)
    return 1 if e == 1 else -1


def check():
    base = {}
    path = Path(__file__).resolve().parents[3]/'notes/data/pr93_dyadic_levels.csv'
    with path.open() as f:
        for row in csv.DictReader(f):
            residues = row['eligible_residues']+' '+row['ineligible_residues']
            base[int(row['p'])] = (int(row['r']), set(map(int, residues.split())))
    assert len(base) == 97
    L = lcm(*(r//(r & -r) for r, _ in base.values()))
    U = lcm(L, *(r//(r & -r) for _, r, _, _ in ROWS))
    A = 7438520765 - 4*L
    assert U//L == 68877947
    print('Odd multiplier U/L:', U//L)
    print('s, prime, order, eligible residue, offset')
    for s, (p, r, a, offset) in enumerate(ROWS, 3):
        assert prime(p) and p%4 == 1 and a%2 and offset%2 == 0
        assert (r & -r) == 1 << s
        assert xcoord(r, p)[1] == 0
        assert all(xcoord(r//q, p)[1] != 0 for q in factors(r))
        assert hit(a, p) == 1 and hit((a+r//2)%r, p) == 0
        print(s, p, r, a, offset)

    def potential(offset):
        # At each p the complete reachable set is one coset mod gcd(4U,r).
        results = []
        for p, (r, H) in base.items():
            g = gcd(4*U, r)
            for h in H:
                if (A+offset-h)%g == 0:
                    assert hit(h,p) == 1
                    results.append((p,r,h))
        for p,r,_,_ in ROWS[3:]:
            g = gcd(4*U, r)
            for h in range((A+offset)%g, r, g):
                flag = hit(h,p)
                if flag:
                    assert flag == 1
                    results.append((p,r,h))
        return results

    for p,r,a,offset in ROWS:
        assert potential(offset) == [(p,r,a)]
    assert potential(4) == [(7349,3616,2421), (360637,180224,15189)]
    words = {}
    for j in range(1,4097):
        n = A+4*U*j
        assert n > 0 and n%2
        height = (j & -j).bit_length()-1
        bits = tuple((n+offset)%r == a for p,r,a,offset in ROWS)
        assert bits == (height >= 1, height >= 2) + tuple(height == t for t in range(2,12))
        assert ((n+4)%3616 == 2421) == (height == 2)
        assert ((n+4)%180224 == 15189) == (j%4096 == 1588)
        assert words.setdefault(bits, height) == height
    assert len(words) == 13
    print('13 heights distinguished. All 4096 phases checked.')
    print('Extra hit at offset 4 exactly at j = 1588 mod 4096.')
    print('PASS')


if __name__ == '__main__':
    check()
