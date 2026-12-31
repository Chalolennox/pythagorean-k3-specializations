# Observed runtime about 0.02 s with assertions enabled (standard library).
"""Check the fixed normalized slopes on the rational circle. PR #93.
Python 3.10+, standard library. AI-assisted with ChatGPT.
"""
from math import isqrt

if not __debug__:
    raise RuntimeError("Enable assertions")


def prime(p):
    return p >= 2 and all(p % j for j in range(2, isqrt(p)+1))


def F(t):
    return t**6-30*t**4-24*t*t-1


def row(p, t, z):
    assert prime(p) and p % 3 == 1 and p != 23
    assert F(t) % p == 0 and (3*z*z+2*t*(1-t*t)) % p == 0
    assert z % p and (6*t**5-120*t**3-48*t) % p
    slopes = [9*t*pow((t*t-1)**2, -1, p), 3*pow(1-t, -1, p)] + list(range(1, 13))
    omega = next(j for j in range(2, p) if (j*j+j+1) % p == 0)
    log3 = {1: 0, omega: 1, omega*omega % p: 2}
    out = []
    for k in slopes:
        assert (1-k*k*z*z) % p
        ratio = (1+k*z)*pow(1-k*z, -1, p) % p
        out.append(log3[pow(ratio, (p-1)//3, p)])
    return out


def insert(v, basis):
    for i in range(len(v)):
        if v[i] == 0:
            continue
        if i not in basis:
            basis[i] = [x*v[i] % 3 for x in v]
            return True
        v = [(x-v[i]*y) % 3 for x, y in zip(v, basis[i], strict=True)]
    return False


WITNESSES = [
    (151, 14, 59), (163, 115, 44), (229, 177, 84), (241, 71, 115),
    (241, 170, 111), (307, 132, 56), (307, 160, 114), (307, 268, 151),
    (397, 99, 22), (397, 298, 195), (433, 170, 21), (433, 263, 138),
    (547, 284, 9), (601, 229, 77),
]


def check():
    basis = {}
    for triple in WITNESSES:
        assert insert(row(*triple), basis)
    assert len(basis) == 14
    print("Independent normalized readings:", len(basis))
    print("Denominator of the invisible fraction:", 3**len(basis))


if __name__ == "__main__":
    check()
