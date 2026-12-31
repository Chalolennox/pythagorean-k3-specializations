# Observed runtime about 2.9 s with assertions enabled (SymPy).
"""Relative quadratic order model for the original cubic count.
Python 3.10+, SymPy. AI-assisted with ChatGPT. Enable assertions.
"""
from fractions import Fraction
from itertools import product
from math import gcd, isqrt, prod
from pathlib import Path
import json
import sympy as sp
from sympy.ntheory.modular import crt

if not __debug__:
    raise RuntimeError("Enable assertions")


def reduce_form(A, B, C):
    # Replace X by X+kY and apply the determinant-one swap as needed.
    while True:
        k = (A-B)//(2*A)
        B, C = B+2*k*A, C+k*B+k*k*A
        if A > C or (A == C and B < 0):
            A, B, C = C, -B, A
        else:
            return A, B, C


def form(m,N,r):
    q = reduce_form(1+m*r*r, 2*m*r*N, m*N*N)
    A,B,C = q
    assert gcd(A,B,C) == 1 and B*B-4*A*C == -4*m*N*N
    assert -A < B <= A <= C and (A != C or B >= 0)
    return q


def check_slopes(m,N,slopes):
    assert len(slopes) == len({form(m,N,r) for r in slopes})
    for r in slopes:
        assert gcd(1+m*r*r,N) == 1
        assert r*(3-m*r*r) % N == 0
        for s in slopes:
            den = (1-m*r*s) % N
            z = (r+s)*pow(den,-1,N) % N
            assert z in slopes
            if r == s:
                assert z == -r % N


def small():
    count = 0
    for N in [*range(5,100), 125, 175, 343]:
        for m in range(2,31):
            if gcd(6*m,N) != 1:
                continue
            slopes = {r for r in range(N) if r*(3-m*r*r) % N == 0}
            check_slopes(m,N,slopes)
            # Check that every projective unit killed by 3 admits the chart.
            for a in range(N):
                for b in range(N):
                    if gcd(a*a+m*b*b,N) != 1 or b*(3*a*a-m*b*b) % N:
                        continue
                    assert gcd(a,N) == 1 and b*pow(a,-1,N) % N in slopes
            count += 1
    print("Small order cases:", count)


def class_number(m):
    # Count primitive reduced forms [A,2k,C] of discriminant -4m.
    h = 0
    for k in range(isqrt(m//3)+1):
        for A in range(max(1,2*k), isqrt(m+k*k)+1):
            C,r = divmod(m+k*k,A)
            if not r and gcd(A,2*k,C) == 1:
                h += 1 + int(0 < 2*k < A < C)
    return h


def archive(entries):
    table = {r["n"]:r for r in entries if r["orbit"] == "nP"}
    x = y = Fraction(1)
    base = {2:8, 3:8, 4:16, 6:2432}
    for n in range(1,10):
        u,v = (1-x).as_integer_ratio()
        a,b,c = map(isqrt,(v-u,v,u*u+v*v))
        assert (a*a,b*b,c*c) == (v-u,v,u*u+v*v)
        if n > 1:
            X = u*u-v*v
            N = abs(X**3-27*(u*v*c)**2)
            D = -2*u*v*X
            ps = list(map(int, table[n]["primes"]))
            assert prod(ps) == N and len(ps) == len(set(ps))
            assert gcd(6*D,N) == 1
            L1 = X*X*pow(9*u*b*c,-1,N) % N
            L2 = a*b*pow(3,-1,N) % N
            M1,M2 = -2*u,6*u*(v+u)
            assert (3*M1*L1**2-D) % N == (3*M2*L2**2-D) % N == 0
            m,L = (M1,L1) if u < 0 else (M2,L2)
            if n in base:
                assert class_number(m) == base[n]
            choices, parts = [], []
            for p in ps:
                roots = list(map(int,sp.sqrt_mod(D,p,all_roots=True)))
                choices.append([0]+roots)
                q = p-(1 if pow(-m,(p-1)//2,p)==1 else -1)
                part = 1
                while q%3 == 0:
                    part *= 3
                    q //= 3
                if part > 1:
                    parts.append(part)
                assert bool(roots) == (part > 1)
            slopes = set()
            for z in product(*choices):
                w = int(crt(ps,z)[0])
                assert w*(w*w-D) % N == 0
                slopes.add(w*pow(m*L,-1,N) % N)
            assert len(slopes) == 3**len(parts)
            check_slopes(m,N,slopes)
            assert (-1)**len(parts) == (1 if n in (6,7,9) else -1)
            if M1 > 1 and M2 > 1:
                f = L1*pow(L2,-1,N) % N
                assert (f*f*M1-M2) % N == 0
                check_slopes(M2,N,{s*pow(f,-1,N)%N for s in slopes})
            print(n,m,sorted(parts),len(slopes),(-1)**len(parts))
        l = Fraction(1,2) if n == 1 else (y-1)/(x-1)
        x = l*l+1-x
        y = l*(1-x)-1


if __name__ == "__main__":
    small()
    path = Path(__file__).resolve().parents[3]/"data/factorizations.json"
    archive(json.loads(path.read_text())["entries"])
