# Observed runtime about 4.2 s with assertions enabled (SymPy).
"""Unit and singular fibers of coupled reflection. Python 3.10+, SymPy.
AI-assisted with ChatGPT. Run with assertions.
"""
from fractions import Fraction
from itertools import combinations, product
from math import gcd, prod
from pathlib import Path
import json
from sympy import factorint, isprime
from sympy.ntheory.modular import crt

if not __debug__:
    raise RuntimeError("Enable assertions")


def chi(a, p):
    c = pow(a, (p-1)//2, p)
    assert c in (1, p-1)
    return 1 if c == 1 else -1


def local(p, j, D, t):
    # Truncate valuation at j. The leading unit is needed only below j.
    k = 0
    while k < j and t % p == 0:
        k += 1
        t //= p
    zero = p**min(k, 2*j//3)
    if k % 2 == 0 and 3*k < 2*j:
        zero *= 2 + chi(-t*D, p)
    return zero + (1 + chi(D, p))*(2 + chi(-D, p))


def tests(N, fs, D, H, t):
    assert H == prod(local(p, j, D, t) for p,j in fs.items())
    active = {p for p in fs if chi(D,p) == 1}
    W = (-1)**len(active)
    if gcd(N,t) == 1:
        u = prod(chi(-t,p) for p in fs)
        v = prod(chi(t,p) for p in active)
        assert H % 8 == (2-u)*(3-2*v) % 8
    if (t+1) % N == 0:
        assert pow(H,7,29) == W % 29
    if prod(fs) == N:
        w = prod(-1 for p in active if t % p == 0)
        u = prod(chi(-t,p) for p in fs if t % p)
        assert H % 4 == (w*u) % 4


def small():
    cases = neg = 0
    for N in [*range(1,102,2), 125, 243, 343, 729]:
        fs = {int(p):int(j) for p,j in factorint(N).items()}
        roots = [[x for x in range(N) if x*(x*x-d) % N == 0] for d in range(N)]
        for D in range(N):
            if gcd(N,D) != 1:
                continue
            counts = []
            for t in range(N):
                h = sum(len(roots[-(t*D+(1-t)*x*x) % N]) for x in roots[D])
                tests(N,fs,D,h,t)
                counts.append(h)
                cases += 1
            assert pow(counts[-1],7,29) == (-1)**((len(roots[D])-1)//2) % 29
            for m in range(N):
                g = gcd(N,m**3)
                sign = 1
                for p,j in fs.items():
                    if g % (p**j) == 0:
                        sign *= -chi(D,p) * chi(-1,p)**(2*j//3)
                assert counts[-m*m % N] % 4 == sign % 4
                neg += 1
    print("All parameters and negative squares:", cases, neg)


def archive(entries):
    table = {r["n"]:r for r in entries if r["orbit"] == "nP"}
    x = y = Fraction(1)
    for n in range(1,13):
        if n <= 9 or n == 12:
            u,v = (1-x).as_integer_ratio()
            D = 2*u*v*(v*v-u*u)
            N = abs(u**6-30*u**4*v*v-24*u*u*v**4-v**6)
            ps = [] if n == 1 else list(map(int,table[n]["primes"]))
            assert prod(ps) == N and len(set(ps)) == len(ps) and gcd(N,6*D) == 1
            s = sum(chi(D,p) == 1 and p % 4 == 1 for p in ps)
            r = sum(chi(D,p) == 1 and p % 4 == 3 for p in ps)
            h = 9**s*5**r
            for t in (-1,0,1,-307**2,-4241**2,-6907**2,-631**2):
                tests(N,dict.fromkeys(ps,1),D,prod(local(p,1,D,t) for p in ps),t)
            assert h == prod(local(p,1,D,-1) for p in ps)
            w = (-1)**(s+r)
            if n <= 9:
                assert w == (1 if n in (1,6,7,9) else -1)
            print(n,s,r,h,pow(h,7,29),w)
        m = Fraction(1,2) if n == 1 else (y-1)/(x-1)
        x = m*m + 1 - x
        y = m*(1-x) - 1


def minimal():
    # All these exponent pairs are realized with D=1, using distinct primes.
    for m in range(2,29):
        signs = [set(),set()]
        for s in range(4):
            for r in range(11):
                signs[(s+r)%2].add((9**s * 5**r) % m)
        assert signs[0] & signs[1]
    assert pow(9,7,29) == pow(5,7,29) == 28
    print("Least universal modulus for the -1 count: 29")


def progressions():
    # p, order of P mod p, index a, sextic divided by p mod p
    rows = [(307,163,3,226), (4241,1029,2,2691),
            (6907,1151,6,873), (631,338,67,533)]
    periods = []
    for p,d,a,b in rows:
        assert isprime(p)
        q = p*p
        x = y = 1
        for i in range(1,d):
            assert (y*y-x**3+2*x*x-2*x) % q == 0
            if i == a:
                t = 1-x
                assert (t**6-30*t**4-24*t*t-1) % q == p*b
                D = 2*t*(1-t*t)
                assert chi(D,p) == 1 and local(p,1,D,-p*p) % 4 == 3
            if i == d-1:
                assert (x % p, y % p) == (1,p-1)
                break
            m = pow(2,-1,q) if i == 1 else (y-1)*pow(x-1,-1,q) % q
            x = (m*m+1-x) % q
            y = (m*(1-x)-1) % q
        periods.append(d*p)
    assert all(gcd(r,s) == 1 for r,s in combinations(periods,2))
    starts = set()
    for target in product(*[(1,a) for p,d,a,b in rows]):
        n, modulus = map(int,crt(periods,target))
        assert modulus == prod(periods)
        assert tuple(n % m for m in periods) == target
        starts.add(n)
    assert len(starts) == 16
    print("Progressions:", len(starts), "common modulus:", prod(periods))


if __name__ == "__main__":
    minimal()
    small()
    progressions()
    path = Path(__file__).resolve().parents[3]/"data/factorizations.json"
    archive(json.loads(path.read_text())["entries"])
