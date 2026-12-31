# Observed runtime about 1.4 s with assertions enabled (SymPy).
"""Opposite-pair spacing for the original cubic. Python 3.10+, SymPy.
AI-assisted with ChatGPT. Run with assertions.
"""
from itertools import product
from math import gcd, prod
from pathlib import Path
from fractions import Fraction as Q
import json
import sympy as sp
from verify_both_norm_ranks import prime

if not __debug__:
    raise RuntimeError("Enable assertions")


def width(pair_reps):
    assert len(pair_reps) % 2 == 0
    return max((b-a for a,b in zip(pair_reps[::2],pair_reps[1::2])), default=0)


def local_bound(m, d):
    # d is the smaller positive square root, or 0 for an inactive component.
    if not d:
        return m
    return max(d, min(2*d, m-2*d))


def bound(D, active, inactive):
    # After removing the inactive part, the local roots scale by its inverse.
    assert len(active) >= 2
    bounds = []
    for m in active:
        r = int(sp.sqrt_mod(D * pow(inactive, -2, m), m))
        d = min(r, m-r)
        bounds.append(max(d, m-2*d))
    assert max(bounds) >= (max(active)+2)//3
    return inactive * max(bounds)


def small():
    assert all((u**6-30*u**4*v*v-24*u*u*v**4-v**6)%5
               for u in range(5) for v in range(5) if u or v)
    cases = matches = 0
    for n in range(5, 401, 2):
        if n % 3 == 0:
            continue
        powers = [int(p**e) for p,e in sp.factorint(n).items()]
        for D in range(1,n):
            if gcd(n,D) != 1:
                continue
            cases += 1
            hits, misses = [], []
            for x in range(1,(n+1)//2):
                (hits if x*(x*x-D)%n == 0 else misses).append(x)
            assert len(hits)+len(misses) == (n-1)//2
            if len(misses)%2 == 0:
                assert width(misses) <= 3
            if hits and len(hits)%2 == 0:
                matches += 1
                active = []
                for m in powers:
                    d = next((i for i in range(1,(m+1)//2) if (i*i-D)%m == 0), 0)
                    if d:
                        active.append(m)
                    assert width(hits) >= local_bound(m,d)
                if n%5:
                    assert width(hits) >= bound(D, active, n//prod(active))
            if (n,D) == (35,29):
                assert hits == [7,8,13,15] and width(hits) == 2
    n,D = 1301671,2640
    hits = [x for x in range(1,(n+1)//2) if x*(x*x-D)%n == 0]
    assert hits == [156066,342019,401793,557859]
    assert width(hits) == 185953
    print("Small unit cases, nonempty matchable cases:",cases,matches)


def archive(entries):
    table = {r["n"]:r for r in entries if r["orbit"]=="nP"}
    x = y = Q(1)
    for n in range(1,10):
        u,v = (1-x).as_integer_ratio()
        N = abs(u**6-30*u**4*v*v-24*u*u*v**4-v**6)
        D = 2*u*v*(v*v-u*u)
        ps = [] if n == 1 else list(map(int,table[n]["primes"]))
        assert prod(ps) == N and len(set(ps)) == len(ps) and all(prime(p) for p in ps)
        terms = []
        active = []
        bounds = []
        for p in ps:
            r = sp.sqrt_mod(D,p)
            d = 0 if r is None else min(int(r),p-int(r))
            assert (not d and pow(D,(p-1)//2,p)==p-1) or (d and (d*d-D)%p==0)
            if d:
                active.append(p)
            bounds.append(local_bound(p,d))
            e = (N//p)*pow(N//p,-1,p)
            terms.append([0,e*d,-e*d] if d else [0])
        roots = {sum(t)%N for t in product(*terms)}
        assert all(z*(z*z-D)%N == 0 for z in roots)
        assert len(roots) == prod(map(len,terms))
        hits = sorted(z for z in roots if 0<2*z<N)
        W,G,C = [(-1)**k for k in [len(hits),(N-1)//2,(N-len(roots))//2]]
        assert W*G == C
        assert W == (1 if n in (1,6,7,9) else -1)
        if hits and W == 1:
            assert width(hits) >= max(bounds)
            B = bound(D, active, N//prod(active))
            assert N%5 and width(hits) >= B
            print("n, width, bound:", n, width(hits), B)
        print(n,len(roots),G,W,C)
        s = Q(1,2) if n==1 else (y-1)/(x-1)
        x = s*s+1-x
        y = s*(1-x)-1


if __name__ == "__main__":
    small()
    path = Path(__file__).resolve().parents[3]/"data/factorizations.json"
    archive(json.loads(path.read_text())["entries"])
