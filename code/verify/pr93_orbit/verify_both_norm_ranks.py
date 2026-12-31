# Observed runtime about 1.2 s with assertions enabled (SymPy).
"""Both original branches, n=1..9. Python 3.10+, SymPy. AI-assisted.
Run with assertions. Inputs: the archived factors and the paper's local formula.
"""
import json
from fractions import Fraction as Q
from math import gcd, prod
from pathlib import Path
from functools import cache
import sympy as s

if not __debug__:
    raise RuntimeError("Enable assertions")


def F(t):
    return t**6-30*t**4-24*t**2-1


def fields():
    x, z = s.symbols("x z")
    poly = s.Poly(F(x), x)
    assert poly.is_irreducible and poly.count_roots(-s.oo, s.oo) == 2
    assert poly.discriminant() == 2**6*3**18*23**2
    assert s.expand(F(x)-(x-5)*(x+5)*(x*x+9)**2).as_poly(x, modulus=23).is_zero
    fixed = x*x-2*x-1
    assert abs(s.resultant(F(x), fixed, x)) == 8*7*103
    for p, t0 in ((7, 4), (103, 66)):
        assert [a for a in range(p) if F(a) % p == (a*a-2*a-1) % p == 0] == [t0]
        assert pow(1+t0*t0, (p-1)//2, p) == p-1
    for g in (-6*x, 2*x*(1-x*x)):
        h = s.Poly(s.resultant(F(x), z*z-g, x), z)
        assert h.degree() == 12 and h.is_irreducible and h.count_roots(-s.oo, s.oo) == 2
    cubic = lambda a: a**3-30*a*a-24*a-1
    assert [i for i in range(1, 16, 2) if cubic(i) % 16 == 0] == [7]
    assert s.expand(cubic(1+3*(z-1))) == 27*(z**3-12*z*z+12*z-3)


def symbol(a, p):
    x = pow(a, (p-1)//2, p)
    assert x in (1, p-1)
    return 1 if x == 1 else -1


@cache
def prime(p):
    # Factorization only proposes candidates. Verify each by recursion.
    if p < 1000:
        return p >= 2 and all(p % d for d in range(2, p) if d*d <= p)
    assert p % 2 == 1
    remainder = p-1
    factors = []
    for q in (555919622231, 116143780390992231533):
        if remainder % q == 0:
            remainder //= q
            factors.append(q)
    for q, e in s.factorint(remainder, limit=100000).items():
        factors.extend([int(q)]*e)
    assert prod(factors) == p-1
    for q in set(factors):
        assert 1 < q < p and prime(q)
        assert any(pow(a, p-1, p) == 1 and gcd(pow(a, (p-1)//q, p)-1, p) == 1
                   for a in range(2, 200)), (p, q)
    return True


def replay(entries):
    data = {(r["orbit"], r["n"]): r for r in entries}
    all_ps = set()
    x = y = Q(1)
    outcomes = []
    for n in range(1, 10):
        pair = []
        for j, t in enumerate((1-x, 1-2/x)):
            u, v = t.numerator, t.denominator
            N = abs(F(t).numerator)
            e2 = e3 = 0
            while N % 2 == 0:
                e2 += 1
                N //= 2
            while N % 3 == 0:
                e3 += 1
                N //= 3
            assert (e2, e3) == ((1, 3+int(n in (4, 5))) if j else (0, 0))
            ps = []
            if n > 1:
                row = data[("nP+T" if j else "nP", n)]
                assert row["status"] == "complete" and int(row["N"]) == N
                ps = list(map(int, row["primes"]))
            assert prod(ps) == N and len(ps) == len(set(ps))
            assert all(p >= 5 and prime(p) for p in ps)
            all_ps.update(ps)
            old = [symbol(-6*u*v, p) for p in ps]
            gamma = [symbol(2*u*v*(v*v-u*u), p) for p in ps]
            assert gamma == [a*symbol(2, p)**j for a, p in zip(old, ps)]
            r6 = 3+j+old.count(1)
            r = 3+gamma.count(1)
            A, B = (1-t*t)/(1+t*t), 2*t/(1+t*t)
            def residues(m):
                return tuple(c.numerator*pow(c.denominator, -1, m) % m for c in (A, B))
            s2 = {(0,1),(1,0),(4,9),(8,1),(9,4),(12,9),(15,0),(15,8)}
            w2 = -1 if residues(16) in s2 else 1
            w3 = -1 if residues(9) == (3,8) else 1
            a, b, c = (v*v-u*u)//(1+j), 2*u*v//(1+j), (v*v+u*u)//(1+j)
            assert gcd(gcd(a,b),c) == 1 and c % 8 == 1
            assert gamma == [int(s.jacobi_symbol(a*b, p)) for p in ps]
            f = -w2*w3
            assert f == ((-1)**(n+int(n in (2,7))) if j else 1)
            W = f*(-1)**(r-3)
            assert W == f*(-1)**(r6-3-j)*int(s.jacobi_symbol(2, N))**j
            pair.extend([r6, r, W])
        outcomes.append(tuple(pair))
        print(n, *pair)
        slope = Q(1,2) if n == 1 else (y-1)/(x-1)
        X = slope*slope+1-x
        x, y = X, slope*(x-X)-y
        assert y*y == x**3-2*x*x+2*x
    assert outcomes == [(3,3,1,4,3,-1), (4,4,-1,5,4,1), (4,4,-1,6,3,-1),
                        (4,4,-1,4,4,-1), (4,4,-1,5,5,-1), (5,5,1,7,4,-1),
                        (5,5,1,6,5,1), (4,4,-1,5,4,-1), (3,3,1,7,6,1)]
    print("Distinct archived primes:", len(all_ps))


if __name__ == "__main__":
    fields()
    path = Path(__file__).resolve().parents[3]/"data/factorizations.json"
    replay(json.loads(path.read_text())["entries"])
