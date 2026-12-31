"""Sign versus rank for reflection. SymPy, Python 3.10+, assertions.
AI-assisted with ChatGPT. The n=12 row is separately labelled conditional.
"""
from fractions import Fraction as Q
from math import prod
from pathlib import Path
import json
import sympy as sp
from verify_both_norm_ranks import prime
from verify_ten_full_transfer import prime_certificate as prime10, verify as verify10

if not __debug__:
    raise RuntimeError("Enable assertions")


def twist(s):
    A = (1-s*s)/(1+s*s)
    B = 2*s/(1+s*s)
    z = 144-6*B/A
    return z**3+4*A*z-8*B


def leg(a,p):
    r = pow(a,(p-1)//2,p)
    assert r in (1,p-1)
    return 1 if r == 1 else -1


def spaces(t, ps):
    u,v = t.as_integer_ratio()
    D = 2*u*v*(v*v-u*u)
    F = u**6-30*u**4*v*v-24*u*u*v**4-v**6
    assert prod(ps) == abs(F) and len(ps) == len(set(ps))
    assert F % 2 and F % 3 and F % 767397887
    return [p for p in ps if leg(D,p)==1], [p for p in ps if leg(-D,p)==1], F


def factor_sign(x):
    return 1 if x > 0 else -1


def orbit(entries):
    rows = {row["n"]:row for row in entries if row["orbit"] == "nP"}
    x = y = Q(1)
    for n in range(1,13):
        if n > 1:
            m = Q(1,2) if n == 2 else (y-1)/(x-1)
            x = m*m+1-x
            y = m*(1-x)-1
        if n == 11:
            assert rows[n]["status"] != "complete"
            continue
        t = 1-x
        ps = [] if n == 1 else list(map(int,rows[n]["primes"]))
        for p in ps:
            if n == 10:
                assert prime10(p)
            elif n == 12 and p > 10**100:
                assert sp.isprime(p)  # screening only
            else:
                assert prime(p)
        X,Y,F = spaces(t,ps)
        u,v = t.as_integer_ratio()
        assert (u % 8 == 0 if n%2 else v%4 == 0) and u*v%3 == 0
        assert F%4 == (-1)**n % 4
        w = (-1)**len(X)
        r = (-1)**(n+1)*factor_sign(twist(t))
        rs = (-1)**(n+1)*factor_sign(twist(-t))
        vs = (-1)**len(Y)*rs
        assert w*vs == -factor_sign(F*twist(-t))
        assert (w == 1) == (n in (1,6,7,9,10))
        assert (r == 1) == (n in (1,3,7,9))
        assert (rs == 1) == (n in (1,3,5,7,9))
        assert (w*vs == 1) == (n not in (7,10))
        I = [p for p in X if p%4 == 3]
        assert set(X)-set(I) == set(X).intersection(Y)
        if n == 10:
            assert len(I) == 2 and len(X) == 4 and len(Y) == 2
            assert verify10(verbose=False)
        elif I:
            q = {3:31,6:23,7:2239,12:79}[n]
            den = twist(-t).denominator
            assert prime(q) and q%4 == 3 and den % q**3 == 0 and den % q**4
            assert len(I) == 1 and leg(I[0],q) in (-1,1)
        if n == 6:
            assert X == [6907,42860533277935211047396357]
            assert [leg(p,23) for p in X[::-1]] == [1,-1]
        print(n, "conditional" if n==12 else "certified", "R,R-,cross,W,V-",
              r, rs, w*vs, w, vs, "rank",len(X))


def circle():
    rows = [
        (Q(24,29), [3,381347], [[-1,1],[1,-1]]),
        (Q(-24,29), [3,195474635742587], [[-1,-1],[1,-1]]),
        (Q(16,9), [3,7], [[-1,1],[-1,1]]),
        (Q(16,27), [11,43], [[-1,-1],[1,-1]])]
    for t,qs,mat in rows:
        u,v = t.as_integer_ratio()
        assert u%8 == 0 and u*v%3 == 0
        assert twist(t)>0 and twist(-t)>0
        N = abs((t**6-30*t**4-24*t*t-1).numerator)
        ps = sorted(sp.factorint(N))
        assert all(prime(p) for p in ps)
        X,Y,_ = spaces(t,ps)
        assert len(X) == 2 and len(Y) == (2 if abs(u)==24 else 0)
        assert all(p%4==3 for p in X+Y)
        T = []
        d = twist(-t)
        for z,sign in [(d.numerator,1),(d.denominator,-1)]:
            f = sp.factorint(z)
            assert prod(p**e for p,e in f.items()) == z and all(prime(p) for p in f)
            T.extend((p,sign) for p,e in sorted(f.items()) if p%4==3 and e%2)
        assert [q for q,sign in T] == qs
        L = sp.Matrix([[leg(q,p) if sign>0 else leg(p,q) for q,sign in T] for p in X])
        assert L == sp.Matrix(mat)
        image = {tuple((L*sp.Matrix([a,b]))%3) for a in range(3) for b in range(3)}
        assert len(image) == (3 if t in (Q(24,29), Q(16,9)) else 9)
        if t == Q(24,29):
            C = sp.Matrix([[leg(j,p) for j in Y] for p in X])
            E = sp.Matrix([[leg(p,j) for p in X] for j in Y])
            assert C == sp.Matrix([[-1,-1],[1,-1]]) and E == -C.T
            assert (C*E)%3 == (E*C)%3 == sp.eye(2)
        print(t, "image",len(image))


if __name__ == "__main__":
    path = Path(__file__).resolve().parents[3]/"data/factorizations.json"
    orbit(json.loads(path.read_text())["entries"])
    circle()
