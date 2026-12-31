# Observed runtime about 0.82 s with assertions enabled (SymPy).
"""Companion Gaussian transfer on nP. Python 3.10+, SymPy, assertions on.
AI-assisted with ChatGPT. The first nine indices avoid the exceptional residue.
"""
import csv
import json
from fractions import Fraction as Q
from math import gcd, prod
from pathlib import Path

import sympy as s
from verify_gaussian_descent import check

if not __debug__:
    raise RuntimeError("Enable assertions")


def quantities(t):
    A, B = (1-t*t)/(1+t*t), 2*t/(1+t*t)
    X = 144-6*B/A
    d = X**3+4*A*X-8*B
    return d, 12*(144-9*B/A)


def identity():
    t = s.symbols("t")
    d, h = quantities(t)
    F = t**6-30*t**4-24*t*t-1
    assert s.cancel((d-h*h)*(t*t-1)**3*(1+t*t)+64*(9*t*t+t-9)*F) == 0


def residue(a, N):
    return a.numerator*pow(a.denominator, -1, N) % N


def rotations(a, b, e):
    # e = parity of the added transfer dimension
    return (a+e)%2 == 0, (a+b+e)%2 == 0, (a+e)%2 == b%2 == 0


def run(entries, rows):
    identity()
    archive = {r["n"]: r for r in entries if r["orbit"] == "nP"}
    known = {(int(r["n"]),r["q"]):int(r["Wq"]) for r in rows if r["branch"]=="0"}
    x = y = Q(1)
    results = []
    for n in range(1,10):
        t = 1-x
        u,v = t.numerator,t.denominator
        F = u**6-30*u**4*v**2-24*u**2*v**4-v**6
        N = abs(F)
        D = 2*u*v*(v*v-u*u)
        ps = [] if n == 1 else list(map(int,archive[n]["primes"]))
        assert prod(ps) == N and len(set(ps)) == len(ps)
        d,h = quantities(t)
        H = residue(h,N)
        assert gcd(H,N) == 1 and H*H % N == residue(d,N)
        Dt = D*residue(d,N) % N
        a,b = check(ps,D,N)
        assert check(ps,Dt,N) == (a,b)
        assert n % 47965488 not in (12930364,47965488-12930364)
        R = (-1)**(n+1)*(1 if d>0 else -1)
        m = abs(d.numerator)*d.denominator
        while m%2 == 0:
            m //= 2
        assert R == (1 if m%4 == 1 else -1)
        assert gcd(m,N) == 1
        W = (-1)**a
        G = (-1)**(a+b)
        assert G == (-1)**n*(1 if F>0 else -1)
        V, U = R*W, R*G
        if n > 1:
            assert (W,V) == (known[n,"base"],known[n,"octic"])
        flags = rotations(a,b,int(R<0))
        assert flags == (V==1,U==1,V==U==1)
        results.append((V,U))
        print(n,a,b,R,V,U,flags)
        if n <= 3:
            # Full CRT realization including the extra inert primes.
            factors = s.factorint(m)
            assert prod(p**e for p,e in factors.items()) == m
            assert all(p < 2**64 and s.isprime(p) for p in factors)
            S = sorted(int(p) for p,e in factors.items() if p%4==3 and e%2)
            assert S == [[], [3,7,19,1259,3511], [3,31]][n-1]
            M = prod(S)
            L = Dt + N*((1-Dt)*pow(N,-1,M) % M)
            assert (L-Dt)%N == (L-1)%M == 0
            assert check(ps+S,L,N*M) == (a+len(S),b)
        slope = Q(1,2) if n == 1 else (y-1)/(x-1)
        X = slope*slope+1-x
        x,y = X,slope*(x-X)-y
    assert results == [(1,1),(1,1),(-1,1),(1,1),(1,-1),(-1,1),(1,-1),(1,1),(1,1)]
    print("PASS: n=1..9, full transfer coordinates n=1..3")


if __name__ == "__main__":
    repo = Path(__file__).resolve().parents[3]
    entries = json.loads((repo/"data/factorizations.json").read_text())["entries"]
    with (repo/"notes/period9_global_signs.csv").open() as f:
        run(entries,list(csv.DictReader(f)))
