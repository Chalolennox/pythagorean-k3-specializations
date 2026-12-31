"""Reflected companion transfer. Python 3.10+, SymPy, assertions.
AI-assisted with ChatGPT. Run from the repository with Python.
"""
from fractions import Fraction as Q
from math import gcd, prod
import sympy as sp
from orbit_local import combine, xcoord
from verify_both_norm_ranks import prime
from verify_reciprocity_rotation import SPLIT, INERT, POLES, leg, pair, progression

if not __debug__:
    raise RuntimeError("Enable assertions")


def twist(s):
    A, B = (1-s*s)/(1+s*s), 2*s/(1+s*s)
    return (144-6*B/A)**3 + 4*A*(144-6*B/A) - 8*B, 12*(144-9*B/A)


def exception():
    s = sp.Symbol("s")
    F = s**6-30*s**4-24*s*s-1
    d, h = twist(s)
    assert sp.cancel(d-h*h+64*(9*s*s+s-9)*F/((s*s-1)**3*(1+s*s))) == 0
    p, c = 767397887, 719407763
    assert prime(p) and sp.resultant(F, 8*s*s+s-8, s) == p
    assert sp.gcd(sp.Poly(F, s, modulus=p),
                  sp.Poly(8*s*s+s-8, s, modulus=p)).monic() == sp.Poly(s-c, s, modulus=p)
    assert leg((1+c)*(1+c*c), p) == -1


def seven():
    x = y = Q(1)
    for n in range(2, 8):
        m = Q(1, 2) if n == 2 else (y-1)/(x-1)
        x = m*m+1-x
        y = m*(1-x)-1
    t = 1-x
    assert t == Q(-1471207920, 119924401)
    d, h = twist(-t)
    u, v = t.as_integer_ratio()
    D = 2*u*v*(v*v-u*u)
    N = abs(u**6-30*u**4*v*v-24*u*u*v**4-v**6)
    p, r = 346414885467478394713, 1504836637469463028067
    ps = [2479847, 6272027, p, r]
    assert prod(ps) == N and all(prime(l) for l in ps)
    assert [l for l in ps if leg(D, l) == 1] == [p, r]
    assert [l for l in ps if leg(-D, l) == 1] == ps[:3]
    assert prime(2239) and d.numerator % 3 == 0 and d.numerator % 9
    assert d.denominator % 2239**3 == 0 and d.denominator % 2239**4
    M = sp.Matrix([[leg(3, l), leg(l, 2239)] for l in (p, r)])
    assert M == sp.Matrix([[1, 1], [1, -1]])
    assert len({tuple((M*sp.Matrix([a,b])) % 3) for a in range(3) for b in range(3)}) == 9
    assert gcd(h.numerator*h.denominator*d.denominator, N) == 1
    assert (d-h*h).numerator % N == 0
    print("7P: two transfer axes generate all nine original roots")


def extension():
    progression()
    a = 107439365595469773753563006328866980588364524132565245835065862956203617366969205975270083601618454806366801159006751
    m = 2527043641890319346969761838551253470258898305138082679106330052040293288825874207461415845788137524210316793271492055574117476307604599467543813755643299415674100
    for h, r in [(59, 92), (3, 163), (155, 248)]:
        a, m = combine(a, m, h, r)
    for p, r, h in SPLIT + INERT + [(197, 92, 59), (307, 163, 3)]:
        assert prime(p) and xcoord(r, p)[1] == 0 and m % r == 0 and a % r == h
        x, v = xcoord(a, p)
        u = v-x
        assert v % p and (u**6-30*u**4*v*v-24*u*u*v**4-v**6) % p == 0
        assert leg(2*u*v*(v*v-u*u), p) == 1
        if p == 197:
            assert u*pow(v, -1, p) % p == 34 and leg(110, p) == -1
    assert xcoord(8, 31)[1] == 0 and a % 248 == 155 and m % 248 == 0
    assert xcoord(155, 31**2) == (312, 249)
    qs = [q for q,k in POLES] + [31]
    for q in qs:
        assert prime(q) and q % 4 == 3
        x,v = xcoord(a, q*q)
        assert v % q and (x-2*v) % q == 0 and (x-2*v) % (q*q)
    ps = [p for p,r,h in SPLIT]+[197]+[p for p,r,h in INERT]+[307]
    assert len(set(ps+qs)) == 42
    M = pair(ps, qs)
    assert M[:14,:14].det() == 385024 and M[:14,14:].det() == -106496
    assert M.det() % 3
    print("28 directions. Start", a % m, "step", m)


if __name__ == "__main__":
    exception()
    seven()
    extension()
