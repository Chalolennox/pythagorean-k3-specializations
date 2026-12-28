# Observed runtime about 3.5 s with assertions enabled (standard library).
"""Ideal-labelled mod-3 zeta law. Python 3.10+, assertions. AI-assisted.

Evaluate by integer Dirichlet convolution on the divisor lattice model.
No cubic data enter the recurrence. Small cubic checks are separate.
"""
from math import gcd, isqrt, prod
from pathlib import Path
import json

if not __debug__:
    raise RuntimeError("Enable assertions")


def jacobi(a, n):
    assert n > 0 and n % 2
    v = 1
    a %= n
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                v = -v
        if n % 4 == a % 4 == 3:
            v = -v
        a, n = n % a, a
    return v if n == 1 else 0


def conv(a, b):
    bound = len(a)-1
    out = [0]*(bound+1)
    for i, c in enumerate(a):
        if c:
            for j in range(1, bound//i+1):
                out[i*j] += c*b[j]
    return [x % 3 for x in out]


def dilate(a, k):
    b = [0]*len(a)
    for i in range(1, len(a)):
        if i**k >= len(a):
            break
        b[i**k] = a[i]
    return b


def recurrence(Z, T):
    # U U_2 A = U_3 B. Subtract all already known U_d times (U_2 A)_{m/d}.
    A = T
    for k in (2, 3, 4):
        A = conv(A, dilate(Z, k))
    B = conv(conv(Z, dilate(Z, 6)), dilate(T, 2))
    bound = len(Z)-1
    active = [0]*(bound+1)
    tail = [0]*(bound+1)
    out = [0]*(bound+1)
    out[1] = 1
    # active = U_2 A, tail = U_3 B minus processed U_d active_{m/d}.
    # Initialize d=1. When U_i arrives, handle new terms of active
    # paired with all U_d for d<i, then U_i paired with all current active.
    active[:] = A
    tail[:] = [b-a for a, b in zip(A, B)]
    for i in range(2, bound+1):
        c = out[i] = tail[i] % 3
        if not c:
            continue
        for j in range(1, bound//(i**3)+1):
            tail[j*i**3] += c*B[j]
        for j in range(1, bound//(i*i)+1):
            h = j*i*i
            active[h] += c*A[j]
            for d in range(1, min(i, bound//h+1)):
                tail[h*d] -= c*A[j]*out[d]
        for j in range(1, bound//i+1):
            tail[i*j] -= c*active[j]
    assert conv(conv(out, dilate(out, 2)), A) == conv(dilate(out, 3), B)
    return out


def table(D, bound):
    Z = [int(gcd(i, 6*D) == 1) for i in range(bound+1)]
    L = [jacobi(D, i) if ok else 0 for i, ok in enumerate(Z)]
    T = conv(Z, L)
    return recurrence(Z, T)


def test():
    bound = 100000
    counts = 0
    for D in (-6, -1, 1, 2, 5, 42, 168):
        U = table(D, bound)
        expected = [int(gcd(i, 6*D) == 1) for i in range(bound+1)]
        sieve = bytearray(bound+1)
        for p in range(2, bound+1):
            if not sieve[p]:
                j = jacobi(D, p) if p % 2 else 0
                for m in range(p, bound+1, p):
                    sieve[m] = 1
                    if j == 1:
                        expected[m] = -expected[m]
        assert U == [x % 3 for x in expected]
        for m in range(1, 601):
            if expected[m]:
                roots = sum((z*z-D)*z % m == 0 for z in range(m))
                assert U[m] == (1 if roots % 4 == 1 else 2)
                counts += 1
    print("Seven full tables through", bound, "and", counts, "direct cubic checks")
    # Second nP position, plus local raw and adjusted signs at 23^2.
    assert table(168, 97543)[97543] == 2
    assert table(-168, 97543)[97543] == 1
    assert table(99, 529)[529] == 1 and table(-99, 529)[529] == 2


def labels():
    from fractions import Fraction as Q
    x = y = Q(1)
    for n in range(1, 33):
        t = 1-x
        u, v = t.as_integer_ratio()
        D = 2*u*v*(v*v-u*u)
        N = abs((t**6-30*t**4-24*t**2-1).numerator)
        if n in (3, 23):
            assert N % 307 == 0
            assert u*pow(v, -1, 307) % 307 == (132 if n == 3 else 175)
            assert table(D, 307)[307] == (2 if n == 3 else 1)
        if n == 32:
            assert N % 529 == 0 and N % (23**3) != 0 and D % 529 == 99
        k = Q(1, 2) if n == 1 else (y-1)/(x-1)
        x = k*k+1-x
        y = k*(1-x)-1
    print("Opposite labels over 307 and depth two at 23 verified")


def archive(rows):
    # An independent short coefficient evaluation on squarefree archive rows.
    # Use subset convolution on labelled divisors, not a scan to N.
    from fractions import Fraction as Q
    archive = {r["n"]: list(map(int, r["primes"])) for r in rows
               if r["orbit"] == "nP" and 2 <= r["n"] <= 9}
    archive[1] = []
    x = y = Q(1)
    ans = []
    for n in range(1, 10):
        t = 1-x
        u, v = t.as_integer_ratio()
        D = 2*u*v*(v*v-u*u)
        N = abs((t**6-30*t**4-24*t**2-1).numerator)
        ps = archive[n]
        assert prod(ps) == N and len(ps) == len(set(ps))
        div = [1]
        for p in ps:
            div += [p*a for a in div]
        def coeff(d):
            # On squarefree divisors, U*T=Z. T=Z*L.
            T, U = [], []
            for i in range(len(div)):
                sub = [j for j in range(i+1) if j & i == j]
                T.append(sum(jacobi(d, div[j]) for j in sub) % 3)
                U.append((1-sum(U[j]*T[i ^ j] for j in sub[:-1])) % 3)
            assert U[-1] in (1, 2)
            return 1 if U[-1] == 1 else -1
        W, raw = coeff(D), coeff(-D)
        C = jacobi(-1, N)*W
        assert raw == C
        ans.append((W, C))
        k = Q(1, 2) if n == 1 else (y-1)/(x-1)
        x = k*k+1-x
        y = k*(1-x)-1
    assert ans == [(1,1),(-1,1),(-1,-1),(-1,1),(-1,-1),(1,-1),
                   (1,-1),(-1,1),(1,1)]
    print("Archived (W,C):", ans)


if __name__ == "__main__":
    test()
    labels()
    path = Path(__file__).resolve().parents[3]/"data/factorizations.json"
    archive(json.loads(path.read_text())["entries"])
