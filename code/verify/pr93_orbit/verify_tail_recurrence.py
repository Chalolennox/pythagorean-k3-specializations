"""Private period factors for ordinary prime cutoffs on the odd orbit.
AI-assisted with ChatGPT (GPT-6). Python 3.10+, SymPy, assertions enabled.
"""
from fractions import Fraction
import csv
from math import gcd, isqrt, lcm, prod
from pathlib import Path
from sympy import primerange

from orbit_local import xcoord
from verify_dyadic_levels import walk, prime, F
from verify_ruler_isogeny import D, R, count, check_order

if not __debug__:
    raise RuntimeError('Assertions required')

# p, prime odd part of the order of P
ROWS = [(49109,6163), (52973,6599), (58477,7309), (61949,7727),
        (77029,9629), (107741,13469), (110261,13831), (117413,14747),
        (126173,15761), (134989,16931), (207869,25981), (208141,25997),
        (218717,27329), (224909,28069), (238373,29879)]
LIMIT = 316188


def poly_gcd(a,b):
    # Bit i is the coefficient of X^i over F_2.
    while b:
        if a.bit_length() < b.bit_length():
            a,b = b,a
        a ^= b << (a.bit_length()-b.bit_length())
        if not a:
            return b
    return a


def active(u, primes, include_inert=False):
    # A multiple of u in ord(P) implies a multiple of 2u in #J.
    # The Hasse interval has length < 2u for the whole scan.
    assert 4*isqrt(LIMIT)+4 < 2*u and LIMIT+1+isqrt(4*LIMIT) < 2*u*u
    candidates = {}
    for q in primes:
        d = isqrt(4*q)
        m = (q+1+d)//(2*u)
        if 2*u*m < q+1-d:
            continue
        if xcoord(2*u*m,q)[1] or not xcoord(2*m,q)[1]:
            continue
        r,H = walk(q)
        assert r%u == 0
        if any(H.values()) or (include_inert and q%4 == 3 and H):
            candidates[q] = (r, sorted(a for a in H if H[a]))
    return candidates


def check():
    primes = list(primerange(5,LIMIT+1))
    assert len(set(u for _,u in ROWS)) == len(ROWS) == 15
    path = Path(__file__).resolve().parents[3]/'notes/data/pr93_dyadic_levels.csv'
    with path.open() as f:
        L = lcm(*(int(row['odd_part']) for row in csv.DictReader(f)))
    assert gcd(68877947*L,prod(u for _,u in ROWS)) == 1
    p = 49109
    assert count(D,p) == 8*6163
    check_order(R,D,p,8*6163)
    roots = [t for t in range(p) if F(t)%p == 0]
    assert roots == [21796,27313]
    assert [pow((1-t)*(1+t*t),(p-1)//2,p) for t in roots] == [1,p-1]
    assert pow(2*21796*(1-21796**2),(p-1)//2,p) == 1
    i = next(x for x in range(p) if (x*x+1)%p == 0)
    assert [pow((1-21796-e)%p,(p-1)//2,p) for e in (0,1+i,1-i)] == [1,p-1,p-1]
    print('Seed 49109: two rational sextic roots, one with lifts, square tests +--')
    mean = Fraction(1)
    complexity = 0
    print('p, u, eligible residues, gap-two recurrence degree')
    for p,u in ROWS:
        assert prime(u) and prime(p) and p%8 == 5
        table = active(u,primes)
        assert list(table) == [p]
        r,H = table[p]
        assert r == 4*u and len(H) in (2,4)
        # For either start mod 4, check all attainable 30-slot masks.
        for a in (1,3):
            masks = {}
            for h in H:
                for slot in range(30):
                    if (h-a-2*slot)%4 == 0:
                        j = ((h-a-2*slot)//4)%u
                        masks[j] = masks.get(j,0) | (1<<slot)
            assert len(masks) == 30*(len(H)//2) < u
            assert set(masks.values()) == {1<<k for k in range(30)}
        mean *= 1-Fraction(2*len(H),u)
        # Gap-two bit on n=2j+1. Right or left cyclic shift gives the same gcd.
        bits = sum(1<<((h-1)//2) for h in H)
        g = poly_gcd(bits ^ (bits<<1), (1<<(2*u)) + 1)
        assert g == 5  # X^2+1
        complexity += 2*(u-1)
        print(p,u,H,2*(u-1))
    # On 30 vertices the two solutions for a 29-bit edge target are
    # complements. One needs at most 15 singleton changes from any background.
    assert all(min(w,30-w) <= len(ROWS) for w in range(31))
    assert complexity == 498812 and (1-mean)/2 > Fraction(30746,10**7)
    # A recurrence polynomial that kills a sum must retain each private factor.
    print('Private period divisor:',2*prod(u for p,u in ROWS))
    print('Sum of private recurrence degrees:',complexity)
    print('Minimum gap-two change frequency:', (1-mean)/2)
    print('All 29-bit gap-two patterns attainable. PASS')


if __name__ == '__main__':
    check()
