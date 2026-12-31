# Observed runtime about 0.33 s with assertions enabled (python-flint).
"""12P and its reflection. PR #93, AI-assisted with ChatGPT.
Run with Python 3.10+ and python-flint (tested with 0.9.0).
Proof by exact checks, independent review pending.

The hypothetical prediction in paper F.33 is superseded by F.38.
We verify the full prime product with FLINT is_prime, then compute both
signs using the local formula in code/root_number_formula.py and separately
count cubic roots. For t_12, three axes give 27 roots and sign -1.
For -t_12, four axes give 81 roots and sign +1. Reflection here means
changing t to -t, which is different from replacing 12P by 12P+T.
"""
from fractions import Fraction
import json
from math import gcd, prod
from pathlib import Path
from flint import fmpz

if not __debug__:
    raise RuntimeError("Enable assertions")


def audit(records):
    # Double the driver point 6P after computing it from P.
    x = y = Fraction(1)
    for i in range(1, 6):
        slope = Fraction(1, 2) if i == 1 else (y-1)/(x-1)
        x = slope**2+1-x
        y = slope*(1-x)-1
    slope = (3*x*x-4*x+2)/(2*y)
    t = 1-(slope**2+2-2*x)
    u, v = t.as_integer_ratio()
    assert (u, v) == (715261479620720863226721359, 772197012066820054261251600)
    rec = next(r for r in records if r["orbit"] == "nP" and r["n"] == 12)
    ps = sorted(map(int, rec["primes"]))
    F = u**6-30*u**4*v**2-24*u**2*v**4-v**6
    assert len(ps) == len(set(ps)) == 7 and min(ps) >= 5
    assert prod(ps) == int(rec["N"]) == -F
    assert all(fmpz(p).is_prime() for p in ps)
    print("Seven distinct primes verified. t_12 =", t)

    for sign in (1, -1):
        a, b, c = v*v-u*u, sign*2*u*v, v*v+u*u
        assert gcd(a, b) == 1 and a*a+b*b == c*c
        assert 4*a**3+27*b*b*c == -4*F
        def chart(m):
            return (a*pow(c, -1, m) % m, b*pow(c, -1, m) % m)
        print("A,B at 16 and 9:", chart(16), chart(9))
        assert chart(16) in {(0,1),(1,0),(4,9),(8,1),(9,4),(12,9),(15,0),(15,8)}
        assert chart(9) != (3,8) and c % 8 in (1,7)
        w2, w3, two_c = -1, 1, 1
        D = a*b
        assert gcd(D, -F) == 1
        jacobi = int(fmpz(D).jacobi(fmpz(-F)))
        W = -w2*w3*two_c*(-1)**len(ps)*jacobi
        # Each eligible prime supplies two nonzero roots plus zero.
        axes = [p for p in ps if pow(D, (p-1)//2, p) == 1]
        expected = ([83,18397,3022285517285783321] if sign == 1
                    else [23,18397,3022285517285783321,ps[-1]])
        assert axes == expected
        count = 3**len(axes)
        assert count % 4 == W % 4 and W == -sign
        print("parameter", sign*t, "axes", axes, "count", count, "W", W)


if __name__ == "__main__":
    path = Path(__file__).resolve().parents[3]/"data/factorizations.json"
    audit(json.loads(path.read_text())["entries"])
