# Observed runtime about 18.3 s with assertions enabled (SymPy).
"""Chord reciprocity. Python 3.10+, SymPy, assertions. AI-assisted."""
from fractions import Fraction as Fr
from math import gcd, prod
from pathlib import Path
import json
import sympy as sp
from verify_gaussian_zeta import jacobi

if not __debug__:
    raise RuntimeError("Enable assertions")

P0 = 13085561


def F(t):
    return t**6-30*t**4-24*t**2-1


def chord(a, b):
    A, B, C = b*b, a*a-b*b, b*(2*a+b)
    V = B**4-3*A*B**2*C+A**2*C**2-30*A**2*(B**2-A*C)-24*A**4
    s = -C*V-A**5
    r = -B*(B**4-4*A*B**2*C+3*A**2*C**2-30*A**2*(B**2-2*A*C)-24*A**4)
    return A, B, C, r, s


def symbolic():
    a, b, t = sp.symbols("a b t")
    A, B, C, r, s = chord(a, b)
    q = A*t*t+B*t+C
    assert sp.expand(sp.prem(F(t), q, t)-r*t-s) == 0
    M = sp.resultant(q, F(t), t)
    assert sp.expand(A**5*M-A*s*s+B*r*s-C*r*r) == 0
    R, S = r.subs(b, 1), s.subs(b, 1)
    assert abs(sp.resultant(R, S, a)) == 2**6*3**13*113*P0
    for p, k, sign in [(113, 1, -1), (P0, -3806996, 1)]:
        assert all(p % j for j in range(2, 1+int(sp.sqrt(p))))
        assert sp.gcd(sp.Poly(R, a, modulus=p), sp.Poly(S, a, modulus=p)).monic() == sp.Poly(a-k, a, modulus=p)
        assert jacobi(2*k+1, p) == sign and jacobi(6, p) == -1
    assert jacobi(-3, 113) == -1
    assert all(chord(i, 2)[4] for i in (-3, -1, 1, 3))
    assert all((jacobi(6, i) == 1) == (i in (1, 5, 19, 23))
               for i in range(1, 24, 2) if i % 3)
    print("Pseudo-division, binary norm and exceptional primes passed")


def check(a, b):
    assert b > 0 and b % 2 == 0 and gcd(a, b) == 1
    A, B, C, r, s = chord(a, b)
    M, e = divmod(A*s*s-B*r*s+C*r*r, A**5)
    assert e == 0 and M % 8 == 7
    if M % 3 == 0:
        return None
    delta = gcd(r, s)
    assert (113*P0) % delta == 0 and M % (delta**2) == 0
    N, R, S = abs(M)//delta**2, r//delta, s//delta
    assert gcd(N, 6*R*S) == 1
    eta = -1 if delta % 113 == 0 else 1
    assert jacobi(R, N) == (-1 if M > 0 else 1)
    assert jacobi(S, N) == eta*jacobi(R, N)
    assert jacobi(6*R*S, N) == eta*(-1 if b % 3 else 1)
    return M, delta, N, R, S


def slopes():
    count = 0
    hits = set()
    for b in range(2, 202, 2):
        for a in range(-400, 401):
            if gcd(a, b) == 1:
                row = check(a, b)
                if row is not None:
                    count += 1
                    hits.add(row[1])
    for k in range(1, 20, 2):
        row = check(-2*3806996+k*P0, 2)
        if row:
            hits.add(row[1])
    a0 = 2+113*((-2*3806996-2)*pow(113, -1, P0) % P0)
    for k in range(6):
        a = a0+113*P0*k
        if a % 2:
            row = check(a, 2)
            if row:
                hits.add(row[1])
    assert hits == {1, 113, P0, 113*P0}
    print("Rational slopes in box:", count, "contents with extra tests:", sorted(hits))


def orbit(rows):
    archive = {r["n"]: list(map(int, r["primes"])) for r in rows
               if r["orbit"] == "nP" and 2 <= r["n"] <= 9}
    archive[1] = []
    W = [None, 1, -1, -1, -1, -1, 1, 1, -1, 1]
    C = [None, 1, 1, -1, 1, -1, -1, -1, 1, 1]
    x = y = Fr(1)
    for n in range(1, 66):
        t = 1-x
        slope = Fr(1, 2) if n == 1 else (y-1)/(x-1)
        a, b = (-slope).as_integer_ratio()
        M, delta, N, R, S = check(a, b)
        x = slope**2+1-x
        y = slope*(1-x)-1
        assert M == F(t).numerator*F(1-x).numerator
        assert delta in (1, P0) and (b % 3 != 0) == (n % 3 == 1)
        assert jacobi(R*S, N) == 1 and jacobi(6*R*S, N) == (-1)**(n % 3 == 1)
        if n < 9:
            ps = archive[n]+archive[n+1]
            assert len(ps) == len(set(ps)) and prod(ps) == N
            step = prod(-jacobi(6, p) for p in ps)
            assert W[n]*W[n+1] == step == (-1)**len(ps)*jacobi(6, N)
            assert C[n]*C[n+1] == jacobi(-1, N)*step
        if n == 31:
            assert N % 529 == 0 and N % (23**3) != 0
            assert jacobi(R*S, 23) == -1 and jacobi(6, 23) == 1
    print("65 orbit chords, eight archived sign transitions and 23^2 passed")


if __name__ == "__main__":
    symbolic()
    slopes()
    path = Path(__file__).resolve().parents[3]/"data/factorizations.json"
    orbit(json.loads(path.read_text())["entries"])
