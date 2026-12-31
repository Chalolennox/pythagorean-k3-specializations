# Observed runtime about 0.52 s with assertions enabled (SymPy).
"""Replay the 6+7 cubic-space transport. Python 3.10+, SymPy.
AI-assisted with ChatGPT. Run with assertions enabled.
"""
from fractions import Fraction
from itertools import product
import json
from math import gcd, prod
from pathlib import Path
from sympy import jacobi_symbol
from verify_order_pair_rotation import orbit, values, sextic, prime


def label(t, p):
    a, b = values(t, p)
    if not a:
        return 0
    if not b:
        return 2
    if (a+b) % p == 0:
        return 3
    assert a == b
    return 4 if p % 9 in (1, 8) else 1


def original(entries):
    archive = {e["n"]: e for e in entries if e["orbit"] == "nP"}
    x = y = Fraction(1)
    moduli = {}
    for n in range(1, 14):
        u, v = (1-x).as_integer_ratio()
        N = abs(int(v**6 * sextic(1-x)))
        D = 2*u*v*(v*v-u*u)
        moduli[n] = N
        if n in (6, 7):
            ps = list(map(int, archive[n]["primes"]))
            assert prod(ps) == N and len(ps) == len(set(ps))
            assert all(prime(p) for p in ps)
            axes = [(p, label(u*pow(v, -1, p) % p, p)) for p in sorted(ps)
                    if pow(D, (p-1)//2, p) == 1]
            expected = {6: [(6907, 1), (42860533277935211047396357, 2)],
                        7: [(346414885467478394713, 3), (1504836637469463028067, 4)]}
            assert axes == expected[n]
            print(n, axes)
        if n == 13:
            break
        slope = Fraction(1, 2) if n == 1 else (y-1)/(x-1)
        x = slope*slope+1-x
        y = slope*(1-x)-1
    assert gcd(moduli[6], moduli[7]) == gcd(moduli[6]*moduli[7], N) == 1
    ps = (2131, 1067500141, 750866994169)
    assert all(prime(p) and pow(D, (p-1)//2, p) == p-1 for p in ps)
    R, rem = divmod(N, prod(ps))
    assert rem == 0 and gcd(R, prod(ps)) == 1
    assert len(str(R)) == 166 and pow(2, R-1, R) != 1 and jacobi_symbol(D, R) == -1
    print("13P coprimality and three ineligible divisors verified")


def witnesses(start, step, rows):
    for s, j, p, d, r, t in rows:
        assert s*start % d == r and s*step % d == 0
        assert orbit(p, d, r) == t and label(t, p) == j
    print("Verified", len(rows), "witnesses for", start, "+", step, "j")


def rotation(c):
    x, y, z, w = c
    return tuple(a % 3 for a in (-x-y, -x+y, -w, z))


def check():
    small = [(1, 1, 6907, 1151, 1145, 2893),
             (1, 2, 83, 39, 16, 51),
             (1, 3, 149, 84, 16, 20),
             (1, 4, 307, 163, 3, 132)]
    rows = [(6, 1, 6271, 1556, 1378, 1880),
            (6, 2, 83, 39, 12, 33),
            (7, 3, 2551, 1250, 1051, 1827),
            (7, 4, 307, 163, 160, 132),
            (13, 1, 3541, 1780, 439, 844),
            (13, 2, 1483, 761, 711, 846),
            (13, 3, 2393, 595, 379, 1544),
            (13, 4, 5851, 2865, 364, 5022)]
    witnesses(319972, 204873396, small)
    witnesses(153958425441043, 9516928653032482500, rows)
    assert rotation((1, 1, 1, 1)) == (1, 0, 2, 1)
    def project(c, block):
        return tuple(c[j-1] for s, j, *_ in block)
    images = set()
    for c in product(range(3), repeat=4):
        assert rotation(rotation(c)) == tuple(-a % 3 for a in c)
        assert project(c, rows[:4]) == project(c, rows[4:]) == project(c, small) == c
        images.add(project(c, rows[4:]))
    assert len(images) == 81
    print("81 distinct projections and rotation verified")


if __name__ == "__main__":
    path = Path(__file__).resolve().parents[3]/"data/factorizations.json"
    original(json.loads(path.read_text())["entries"])
    check()
