"""Recompute the finite sample from the branch's archived factor data."""
import json
import sys
from pathlib import Path
from fractions import Fraction as Q
from orbit64 import P, rational_add, encode, add64, multiple

root = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(root / 'scripts'))
from verify_horizontal_original_sign_replay import signs, F

entries = {entry['n']: entry for entry in
           json.loads((root / 'data/factorizations.json').read_text())['entries']
           if entry['orbit'] == 'nP'}


def points(stop):
    q = None
    for _ in range(stop):
        q = rational_add(q, P)
        yield q


def original(n):
    # t=0 gives the CM fiber y^2=x^3+4x, sign +1
    # by the same local formula with empty prime support.
    t = 1 - list(points(n))[-1][0]
    entry = entries[n] if n != 1 else dict(status='complete', N='1', primes=[])
    return signs(t, entry)[0]


def check():
    print('Sample using archived factor lists, large primalities assumed')
    print('n  phi4  phi5  original  control  correction')
    for n, point in enumerate(points(12), 1):
        phi = encode(point)
        control = (-1)**n * (1 if F(1-point[0]) > 0 else -1)
        if n in (10, 11):
            print(n, format(phi%16,'04b'), format(phi%32,'05b'), '?', control, '?')
        else:
            w = original(n)
            print(n, format(phi%16,'04b'), format(phi%32,'05b'), w, control, w*control)
    assert [original(i) for i in range(1,10)] == [1,-1,-1,-1,-1,1,1,-1,1]
    twelfth = list(points(12))[-1]
    x, y = rational_add(twelfth, twelfth)
    q = -x/(2*y)
    assert (q.numerator%16, q.denominator%16) == (12,1)
    assert 1-twelfth[0] == Q(715261479620720863226721359, 772197012066820054261251600)
    assert encode(twelfth)%16 == 12 and encode(twelfth)%32 == 28
    assert original(12) == -1
    print('t_12', 1-twelfth[0])
    for a in range(32):
        for b in range(32):
            assert add64(a,b)%32 == (a+b+8*a*b*(a+b))%32
    for n in range(-128,129):
        assert multiple(n)%16 == 13*n%16
        assert multiple(n)%32 == (13*n+16*(n%4==2))%32
    assert add64(13,13)%32 == 10
    same = []
    for n, point in enumerate(points(49), 1):
        if n % 16 == 1:
            t = 1-point[0]
            A, B = (1-t*t)/(1+t*t), 2*t/(1+t*t)
            X = 144-6*B/A
            d = X**3+4*A*X-8*B
            assert encode(point)%16 == 13 and d
            g = 1 if F(t)<0 else -1
            same.append((n,g,g if d>0 else -g))
    assert same == [(1,1,1),(17,-1,-1),(33,1,1),(49,1,-1)]
    print('Control pairs at state 1101:',same)
    print('PASS')


if __name__ == '__main__':
    check()
