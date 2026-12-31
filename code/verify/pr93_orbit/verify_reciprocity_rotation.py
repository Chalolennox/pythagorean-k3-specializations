# Observed runtime about 0.82 s with assertions enabled (SymPy).
"""Two quadratic reciprocity readings of companion transfer primes.
Python 3.10+, SymPy, assertions. AI-assisted with ChatGPT.
"""
from fractions import Fraction as Q
from pathlib import Path
from math import gcd, prod
import json

import sympy as sp
from orbit_local import combine, xcoord
from verify_both_norm_ranks import prime

if not __debug__:
    raise RuntimeError("Enable assertions")

# (eligible prime, period of P or a multiple, hit residue)
SPLIT = [(20873,5171,1749), (22993,5749,3939), (38993,9733,8826),
         (40193,1997,1470), (40841,10247,4507), (41057,10273,2050),
         (47657,11927,5069), (49697,12473,11245), (57089,14249,4891),
         (61681,15413,15349), (66457,3307,298), (79193,19759,9518),
         (131561,32999,7003)]
INERT = [(1483,761,50), (2131,1031,388), (4003,2003,222),
         (4463,547,18), (5227,2633,1178), (5779,2903,1617),
         (7907,3967,2096), (10987,5477,1605), (11003,5501,382),
         (13763,6959,240), (17387,8641,4631), (3539,1787,1447),
         (6907,1151,1145)]
# (transfer prime q, k with kP at depth one from (0,0))
POLES = [(127,14), (191,26), (1087,14), (2239,6), (3391,430),
         (5503,694), (6079,766), (6143,110), (6271,778), (7103,302),
         (10687,450), (11839,486), (12479,514)]


def leg(a, p):
    h = pow(a, (p-1)//2, p)
    assert h in (1, p-1)
    return 1 if h == 1 else -1


def pair(ps, qs):
    A = sp.Matrix([[leg(q, p) for p in ps] for q in qs])
    B = sp.Matrix([[leg(p, q) for p in ps] for q in qs])
    assert B == A*sp.diag(*[leg(-1, p) for p in ps])
    return A.col_join(B)


def turn(M):
    n = M.rows//2
    J = sp.zeros(n).row_join(-sp.eye(n)).col_join(sp.eye(n).row_join(sp.zeros(n)))
    H = (M.inv_mod(3)*J*M) % 3
    assert (H*H+sp.eye(2*n)) % 3 == sp.zeros(2*n)
    return H


def examples(entries):
    archive = {r['n']: r for r in entries if r['orbit'] == 'nP'}
    x = y = Q(1)
    for n in range(1, 10):
        t = 1-x
        A = (1-t*t)/(1+t*t)
        B = 2*t/(1+t*t)
        z = 144-6*B/A
        d = z**3+4*A*z-8*B
        if (-1)**(n+1)*d > 0:
            assert n in (1,3,7,9)
            u,v = t.as_integer_ratio()
            ps = [] if n == 1 else list(map(int,archive[n]["primes"]))
            assert len(set(ps)) == len(ps) and all(prime(p) for p in ps)
            assert prod(ps) == abs((t**6-30*t**4-24*t*t-1).numerator)
            X = [p for p in ps if leg(2*u*v*(v*v-u*u),p) == 1]
            if n in (1,9):
                assert X == []
            if n == 3:
                assert X == [307] and d.denominator % (31**3) == 0
                assert d.denominator % (31**4) and pair(X,[31]) == sp.Matrix([-1,1])
            if n == 7:
                assert d.denominator % (2239**3) == 0 and d.denominator % (2239**4)
                M = pair(X,[2239])
                assert M == sp.Matrix([[1,1],[1,-1]])
                assert turn(M) == sp.Matrix([[0,1],[2,0]])
            print("R positive:", n, X)
        m = Q(1,2) if n == 1 else (y-1)/(x-1)
        x = m*m+1-x
        y = m*(1-x)-1


def progression():
    ps = [p for p,_,_ in SPLIT+INERT]
    qs = [q for q,_ in POLES]
    assert len(set(ps+qs)) == 39
    assert all(prime(p) for p in ps+qs)
    a,m = 3,4
    for p,r,h in SPLIT+INERT:
        assert xcoord(r,p)[1] == 0
        x,v = xcoord(h,p)
        u = v-x
        assert v % p and (u**6-30*u**4*v*v-24*u*u*v**4-v**6)%p == 0
        assert leg(2*u*v*(v*v-u*u),p) == 1
        assert (p%4 == 1) == ((p,r,h) in SPLIT)
        a,m = combine(a,m,h,r)
    for q,k in POLES:
        assert q%4 == 3
        x,v = xcoord(k,q**3)
        assert x%(q*q) == 0 and x%(q**3) and v%q
        a,m = combine(a,m,1+k,2*k)
    for q,k in POLES:
        assert gcd(q,m) == 1
        if ((a-1)//k)%q == 0:
            a += m
        m *= q
    a %= m
    for q,k in POLES:
        assert m % (2*q*k) == 0 and (a-1)%k == 0 and gcd((a-1)//k, 2*q)==1
        x,v = xcoord(a,q*q)
        assert v%q and (x-2*v)%q == 0 and (x-2*v)%(q*q)
    for p,r,h in SPLIT+INERT:
        assert (a-h)%r == 0 and m%r == 0
    assert a%4 == 3 and m%4 == 0
    assert a == 107439365595469773753563006328866980588364524132565245835065862956203617366969205975270083601618454806366801159006751
    assert m == 2527043641890319346969761838551253470258898305138082679106330052040293288825874207461415845788137524210316793271492055574117476307604599467543813755643299415674100
    M = pair(ps,qs)
    assert M[:13,:13].det() == -69632 and M[:13,13:].det() == -77824
    turn(M)
    print("start",a,"step",m)
    print("reciprocity rank 26; square of the induced operator is -I")
    # A compatible extra eligible axis gives an actual kernel witness.
    u,v = combine(a,m,3,163)
    assert xcoord(163,307)[1] == 0
    x,z = xcoord(3,307)
    t = z-x
    assert (t**6-30*t**4*z*z-24*t*t*z**4-z**6)%307 == 0
    assert leg(2*t*z*(z*z-t*t),307) == 1
    w = pair([307],qs)
    assert (M*(-M.inv_mod(3)*w)+w) % 3 == sp.zeros(26,1)
    print("extra axis at 307:",u,v)


if __name__ == "__main__":
    path = Path(__file__).resolve().parents[3]/"data/factorizations.json"
    examples(json.loads(path.read_text())["entries"])
    progression()
