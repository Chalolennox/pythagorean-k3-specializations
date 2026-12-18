"""Independent re-check of the exact finite inputs of notes/original_transfer_frequency_rank_four.md.

Written by Claude (a language model), independent of the PR author's script
code/verify/pr93_frequency_rank.py (which needs SymPy; this one is stdlib only).
No human has checked this script or its output.

Checks (exact integer/rational arithmetic only):
  1. Res(N, (1-t)(1+t^2)) = 1123200 via an exact Sylvester determinant; 13 || it; 13 does not divide 46647.
  2. For p = 13, 19, 29, 43: N mod p has degree 8, is squarefree, and its irreducible-factor degree
     pattern (distinct-degree factorisation over F_p) is the one claimed.
  3. N(5) = 0 mod 13, N(1), N(8) nonzero mod 13.
  4. For (p, root r, claimed order) in (17,0,20), (19,15,22): N(r)=0 mod p, N'(r) != 0 mod p, the point
     (z,y) lies on y^2 = z(z^2-2z+2) mod p, and the naive point count of that curve over F_p is the claimed order.
  5. det of the 4x4 integer matrix in the PR script is -8 (exact Fraction elimination).
Does NOT check: the Galois-group deduction from cycle types, the 13-adic/Galois-orbit argument,
the Wuestholz subgroup-theorem argument, End(J)=Z, or the linear-independence conclusion.
Runtime: well under 1 second.
"""
from fractions import Fraction as F

N = [-46665, 11665, 92376, -11640, -54, -11634, -92304, 11663, 46647]  # coefficients of t^0..t^8
M = [1, -1, 1, -1]  # (1-t)(1+t^2) = 1 - t + t^2 - t^3

def det(A):
    A = [[F(x) for x in r] for r in A]; n = len(A); d = F(1)
    for i in range(n):
        piv = next((r for r in range(i, n) if A[r][i] != 0), None)
        if piv is None: return F(0)
        if piv != i: A[i], A[piv] = A[piv], A[i]; d = -d
        d *= A[i][i]
        for r in range(i + 1, n):
            f = A[r][i] / A[i][i]
            for c in range(i, n): A[r][c] -= f * A[i][c]
    return d

def resultant(a, b):  # coefficient lists low->high
    m, n = len(a) - 1, len(b) - 1
    A, B = a[::-1], b[::-1]
    S = []
    for i in range(n): S.append([0]*i + A + [0]*(n - 1 - i))
    for i in range(m): S.append([0]*i + B + [0]*(m - 1 - i))
    return det(S)

R = resultant(N, M)
print("resultant", R)
assert abs(R) == 1123200 and R % 13 == 0 and R % 169 != 0 and N[8] % 13 != 0
# p-adic: 1123200 = 2^7 * 3^3 * 5^2 * 13 * 1 ... just print
ev = lambda c, x: sum(ci * x**i for i, ci in enumerate(c))
assert ev(N, 5) % 13 == 0 and ev(N, 1) % 13 and ev(N, 8) % 13

def trim(a):
    while a and a[-1] == 0: a.pop()
    return a
def pmod(a, b, p):
    a = a[:]; inv = pow(b[-1], -1, p)
    while len(a) >= len(b):
        f = a[-1] * inv % p
        for i in range(len(b)): a[len(a) - len(b) + i] = (a[len(a) - len(b) + i] - f * b[i]) % p
        trim(a)
        if not a: break
    return a
def pgcd(a, b, p):
    a, b = trim(a[:]), trim(b[:])
    while b: a, b = b, pmod(a, b, p)
    return a
def pmul(a, b, p):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): r[i + j] = (r[i + j] + x * y) % p
    return r
def ppow(base, e, mod, p):
    r = [1]
    while e:
        if e & 1: r = pmod(pmul(r, base, p), mod, p)
        base = pmod(pmul(base, base, p), mod, p); e >>= 1
    return r

def pattern(c, p):
    f = trim([x % p for x in c]); assert len(f) - 1 == 8
    df = trim([(i * f[i]) % p for i in range(1, len(f))])
    assert len(pgcd(f, df, p)) - 1 == 0, "not squarefree"
    out = {}; g = f; xp = [0, 1]
    for d in range(1, 9):
        xp = ppow(xp, p, f, p)  # x^(p^d) mod f
        h = xp[:] + [0] * (2 - len(xp)); h[1] = (h[1] - 1) % p
        gd = pgcd(f, trim(h), p)
        k = (len(gd) - 1) // d
        # gd contains all irreducible factors of degree dividing d; count degree exactly d
        sub = sum(out.get(e, 0) * e for e in out)
        k = (len(gd) - 1 - sub_div(out, d)) // d
        if k: out[d] = k
    return out
def sub_div(out, d): return sum(e * k for e, k in out.items() if d % e == 0)

for p, typ in [(13, [1,1,1,2,3]), (19, [1,7]), (29, [1,2,5]), (43, [8])]:
    pat = pattern(N, p)
    got = sorted(d for d, k in pat.items() for _ in range(k))
    print(p, "degrees", got)
    assert got == typ, (p, got, typ)

for p, r, order in [(17, 0, 20), (19, 15, 22)]:
    z = (1 - r) % p; d = ((1 - r) * (1 + r*r)) % p
    y = next(y for y in range(1, p) if (y*y - d) % p == 0)
    dN = [i * c for i, c in enumerate(N)][1:]
    assert ev(N, r) % p == 0 and ev(dN, r) % p != 0
    assert (y*y - z*(z*z - 2*z + 2)) % p == 0
    cnt = 1 + sum(1 if (g := x*(x*x - 2*x + 2) % p) == 0 else 2 if pow(g, (p-1)//2, p) == 1 else 0 for x in range(p))
    assert cnt == order, (p, cnt)
    print("reduction", p, "root", r, "point", (z, y), "#J", cnt, "trace", p + 1 - cnt)

a = [[-2,0,-2,10],[1,-2,0,-2],[10,2,-2,-32],[-8,0,2,24]]
print("det", det(a)); assert det(a) == -8
print("PASS")
