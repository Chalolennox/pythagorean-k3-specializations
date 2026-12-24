#!/usr/bin/env python3
"""pr93_claude_hnorm_resultant.py

Written by Claude (a language model), independent of the PR #93 author's scripts.
No human has checked it.  Stdlib only, exact Fraction/integer arithmetic.
Runtime: well under 1 second.

Checks (for notes/private_transfer_generating_expanding_window.md section 1):
  * H = primitive octic quoted in notes/conjugated_arithmetic_zeta_relative_hecke_spectrum.md
    (-46647 t^8 - 11663 t^7 + 92304 t^6 + 11634 t^5 + 54 t^4 + 11640 t^3
     - 92376 t^2 - 11665 t + 46665), g = (1-t)(1+t^2).
  * Res(H,g) by an exact Sylvester determinant, and Norm_{Q(theta)/Q} g(theta)
    = Res(H,g)/lc(H)^3, reduced to lowest terms; compared with the note's value
    41600/3759303514149 = 2^7*5^2*13/(3^3*71^3*73^3).
  * that this rational number is not a square (so g(theta) is not a square in Q(theta)).
It does NOT check irreducibility of H (so "degree 8" is taken from the note), the
sign/Sturm root counts, the 3-torsion/arc argument, or anything in section 2-3.
Evidence from Claude only, not a Certified result.
"""
from fractions import Fraction as F
from math import isqrt

H = [-46647, -11663, 92304, 11634, 54, 11640, -92376, -11665, 46665]  # t^8 .. t^0
g = [-1, 1, -1, 1]                                                    # -t^3+t^2-t+1
m, n = 8, 3
N = m + n
M = [[F(0)] * N for _ in range(N)]
for i in range(n):
    for j, c in enumerate(H): M[i][i + j] = F(c)
for i in range(m):
    for j, c in enumerate(g): M[n + i][i + j] = F(c)

def det(M):
    M = [r[:] for r in M]; d = F(1)
    for c in range(N):
        p = next((r for r in range(c, N) if M[r][c] != 0), None)
        if p is None: return F(0)
        if p != c: M[c], M[p] = M[p], M[c]; d = -d
        d *= M[c][c]
        for r in range(c + 1, N):
            f = M[r][c] / M[c][c]
            for k in range(c, N): M[r][k] -= f * M[c][k]
    return d

R = det(M)
norm = R / F(H[0]) ** 3
print("Res(H,g) =", R)
print("Norm g(theta) =", norm, "  matches note:", norm == F(41600, 3759303514149))
def factor(k):
    out = {}; p = 2
    while p * p <= k:
        while k % p == 0: out[p] = out.get(p, 0) + 1; k //= p
        p += 1
    if k > 1: out[k] = out.get(k, 0) + 1
    return out
print("numerator factors:", factor(norm.numerator), " denominator factors:", factor(norm.denominator))
sq = lambda k: isqrt(k) ** 2 == k
print("numerator square?", sq(norm.numerator), " denominator square?", sq(norm.denominator))
print("norm is a rational square?", sq(norm.numerator) and sq(norm.denominator))
