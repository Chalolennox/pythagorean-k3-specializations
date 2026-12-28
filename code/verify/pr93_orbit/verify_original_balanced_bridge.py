# Observed runtime about 1.7 s with assertions enabled (SymPy).
"""PR93 balanced comparison with the original family. AI-assisted.
Run with Python 3.10+, SymPy and assertions. Published local signs are inputs.
"""
from fractions import Fraction as Q
from math import gcd, prod
from pathlib import Path
import json
import sympy as s
from verify_balanced_congruent_twists import root, unit, sign

if not __debug__:
    raise RuntimeError("Enable assertions")


def identities():
    t, r, h, slope, z, X, Y, A, B = s.symbols("t r h slope z X Y A B")
    F = t**6-30*t**4-24*t**2-1
    J = t*(1-2*t)*(-1-t)
    assert s.resultant(F, J, t) == -2*3**7*7
    assert s.expand(2*t*(1-t*t)*J + 2*t**2*(1-t)*(1+t)**2*(1-2*t)) == 0
    # Tangent through the flex of y^2=x^3+4x.
    psi = 3*r**4 + 24*r**2 - 16
    assert s.expand(12*r*(r**3+4*r)-(3*r**2+4)**2) == psi
    x = 4*X+r
    y = 8*Y+4*slope*X+z
    equation = s.expand((y*y-x**3-4*A*x+8*B)/64)
    expected = (Y**2+slope*X*Y+z*Y/4-X**3 + (slope**2-3*r)*X**2/4
                + (2*slope*z-3*r**2-4*A)*X/16
                + (z*z-r**3-4*A*r+8*B)/64)
    assert s.expand(equation-expected) == 0
    for e in (0,1):
        pairs = {(root(w*2**e),root(w*2**(e+1))) for w in (1,3,5,7)}
        assert len(pairs) == 4


def orbit():
    path = Path(__file__).resolve().parents[3]/"data/factorizations.json"
    rows = {r["n"]: r for r in json.loads(path.read_text())["entries"]
            if r["orbit"] == "nP" and r["status"] == "complete"}
    x = y = Q(1)
    tested = 0
    for n in range(1,98):
        if n > 1 and n % 2:
            t = 1-x
            u,v = t.numerator, t.denominator
            F = t**6-30*t**4-24*t**2-1
            N = abs(F)*v**6
            assert N.denominator == 1
            N = int(N)
            J = t*(1-2*t)*(-1-t)
            H = F*J
            assert gcd(N,6*v*J.numerator*J.denominator) == 1
            A, B = (1-t*t)/(1+t*t), 2*t/(1+t*t)
            assert unit(A-1)[0] >= 7 and unit(B)[0] >= 4
            seed = 144-6*B/A
            d = seed**3+4*A*seed-8*B
            assert unit(d) == (6,1)
            Z = []
            for a in (1,2):
                q = (2*J/9)**2-a*H
                assert unit(q/(-a*H)) == (0,1)
                assert gcd(q.numerator*q.denominator,N) == 1
                assert (q-(2*J/9)**2).numerator % N == 0
                assert root(q*d) == sign(d)*root(q)
                if F > 0 or abs(t) < 1:
                    assert root(q) == root(a*H)
                Z.append(root(q))
            if n in (3,5,7,9):
                ps = list(map(int,rows[n]["primes"]))
                assert N == prod(ps) and len(ps) == len(set(ps))
                c = 2*u*v*(v*v-u*u)
                assert gcd(c,N) == 1
                W = prod((1 if pow(c,(p-1)//2,p)==p-1 else -1) for p in ps)
                assert W == {3:-1,5:-1,7:1,9:1}[n]
                print("n, W, balanced H, W(q1), W(q2):",n,W,root(H),W*Z[0],W*Z[1])
            tested += 1
        m = Q(1,2) if n == 1 else (y-1)/(x-1)
        X = m*m+1-x
        x,y = X,m*(x-X)-y
    print("PASS: symbolic identities and",tested,"odd points")


if __name__ == "__main__":
    identities()
    orbit()
