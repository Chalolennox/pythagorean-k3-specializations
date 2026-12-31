# Observed runtime about 1.0 s with assertions enabled (SymPy).
"""Gaussian cubic descent. Python 3.10+, SymPy, assertions on. AI-assisted."""
import json
from fractions import Fraction as Q
from itertools import product
from math import prod
from pathlib import Path
from sympy import sqrt_mod

if not __debug__:
    raise RuntimeError("Enable assertions")


def neg(z, N):
    return (-z[0] % N, -z[1] % N)


def conj(z, N):
    return z[0], -z[1] % N


def coords(primes, D, N):
    """One coordinate per eligible prime, as a supported root modulo N."""
    basis = []
    for p in primes:
        if pow(D, (p-1)//2, p) == 1:
            a = int(sqrt_mod(D, p))
            m = N//p
            basis.append(a*m*pow(m, -1, p) % N)
    return basis


def check(primes, D, N):
    assert prod(primes) == N and len(primes) == len(set(primes))
    assert all(D % p for p in primes)
    P, M = coords(primes, D, N), coords(primes, -D, N)
    a, b = len(P), len(M)
    assert a+b == sum((1 if p % 4 == 3 else 2*int(pow(D, (p-1)//2, p) == 1))
                      for p in primes)
    h = 3*pow(2*D, -1, N) % N
    # Embed x and iy via x (+) iy in the Gaussian cubic.
    points = {}
    for v in product((-1, 0, 1), repeat=a+b):
        x = sum(c*d for c, d in zip(P, v)) % N
        y = sum(c*d for c, d in zip(M, v[a:])) % N
        z = ((x+h*x*y*y) % N, (y-h*x*x*y) % N)
        A, B = z
        assert (A*(A*A-3*B*B-D)) % N == (B*(3*A*A-B*B-D)) % N == 0
        assert (B == 0) == (y == 0)
        points[v] = z
    assert len(set(points.values())) == 3**(a+b)
    for v, z in points.items():
        assert points[v[:a]+tuple(-i for i in v[a:])] == conj(z, N)
        assert points[tuple(-i for i in v)] == neg(z, N)
    # Rotate k pairs across eigenspaces. Pair all remaining axes internally.
    for k in range(a % 2, min(a,b)+1, 2):
        if (b-k) % 2:
            continue
        pairs = [(j,a+j) for j in range(k)]
        pairs += [(j,j+1) for j in range(k,a,2)]
        pairs += [(j,j+1) for j in range(a+k,a+b,2)]
        R = {}
        for v, z in points.items():
            w = list(v)
            for i,j in pairs:
                w[i], w[j] = -v[j], v[i]
            R[z] = points[tuple(w)]
        assert all(R[R[z]] == neg(z,N) for z in R)
        assert all(R[conj(z,N)] == conj(R[z],N) for z in R) == (k == 0)
        stayed = sum(z[1] == R[z][1] == 0 for z in R)
        assert stayed == 3**(a-k)
    return a,b


def obstruction():
    p = 307
    x = y = 1
    for n in range(1,163):
        if n == 3:
            t = (1-x) % p
            assert (t**6-30*t**4-24*t*t-1) % p == 0
            assert pow(2*t*(1-t*t), (p-1)//2, p) == 1
        if n == 162:
            assert (x,y) == (1,p-1)
            break
        slope = pow(2,-1,p) if n == 1 else (y-1)*pow(x-1,-1,p) % p
        x = (slope*slope+1-x) % p
        y = (slope*(1-x)-1) % p


def small():
    # Direct enumeration, including nonsquarefree moduli.
    for N, D in [(5, 1), (7, 1), (7, -1), (25, 1), (49, 2), (35, 1), (77, 3)]:
        Y = {(x,y) for x in range(N) for y in range(N)
             if x*(x*x-3*y*y-D) % N == y*(3*x*x-y*y-D) % N == 0}
        h = 3*pow(2*D, -1, N)
        plus = [x for x in range(N) if x*(x*x-D) % N == 0]
        minus = [y for y in range(N) if y*(y*y+D) % N == 0]
        assert Y == {((x+h*x*y*y) % N, (y-h*x*x*y) % N) for x in plus for y in minus}
        assert len(Y) == len(plus)*len(minus)
        assert all((-y % N,x) not in Y for x,y in Y if (x,y) != (0,0))


def run(rows):
    small()
    obstruction()
    rows = {(r["orbit"], r["n"]): r for r in rows}
    x = y = Q(1)
    values = []
    for n in range(1,10):
        line = []
        for orbit,t in (("nP",1-x),("nP+T",1-2/x)):
            u, v = t.numerator, t.denominator
            N = abs(u**6-30*u**4*v*v-24*u*u*v**4-v**6)
            for p in (2,3):
                while N % p == 0:
                    N //= p
            primes = [] if n == 1 else list(map(int, rows[orbit,n]["primes"]))
            line.append(check(primes, 2*u*v*(v*v-u*u), N))
        values.append(line)
        print(n, *line)
        slope = Q(1,2) if n == 1 else (y-1)/(x-1)
        X = slope*slope+1-x
        x,y = X, slope*(x-X)-y
    assert [r[0] for r in values] == [(0,0),(1,2),(1,1),(1,2),(1,3),
                                       (2,3),(2,3),(1,2),(0,4)]
    assert values[6][1] == (2,2)
    print("PASS: both branches through 9 and seven direct checks")


if __name__ == "__main__":
    path = Path(__file__).resolve().parents[3]/"data/factorizations.json"
    run(json.loads(path.read_text())["entries"])
