#!/usr/bin/env python3
"""pr93_claude_sextic_control_resultants.py

Written by Claude (a language model), independent of the PR #93 author's scripts.
No human has checked it.  Stdlib only, exact integer arithmetic.
Runtime: well under 1 second.

Checks (for notes/constant_sextic_control_vertical_transfer.md, "Exact common-support computations"):
  * D = t^6-30t^4-24t^2-1, G+ = 27t^6+16, G- = 1323t^6+38416 (v=1).
  * Res(D,G+) and Res(D,G-) by exact Sylvester determinants (Bareiss, integers);
    compared with the note's values 4657^2*14083^2 and 7^12*101^4*46838347^2.
  * primality of 4657, 14083, 101, 46838347 (trial division).
  * gcd(D,G-) over F_101 (monic Euclid) equals t^2+32, and t^2+32 has no root mod 101
    (so it is irreducible over F_101).
It does NOT check irreducibility of D over Q, the real-root count of D, the claim that
the local sign formula w_p = (-1/p)^v_p(G), nor anything about the Mordell-curve
families or the density/dichotomy arguments.  Note it verifies only that the
resultant is what the note says, not that a prime outside the resultant cannot divide both
values at coprime (u,v) (that is standard: a common prime p with p not | v divides Res).
Evidence from Claude only, not a Certified result.
"""
def sylvester(a, b):
    m, n = len(a) - 1, len(b) - 1; N = m + n
    M = [[0] * N for _ in range(N)]
    for i in range(n):
        for j, c in enumerate(a): M[i][i + j] = c
    for i in range(m):
        for j, c in enumerate(b): M[n + i][i + j] = c
    return M

def bareiss(M):
    M = [r[:] for r in M]; n = len(M); sign = 1; prev = 1
    for k in range(n - 1):
        if M[k][k] == 0:
            s = next((r for r in range(k + 1, n) if M[r][k] != 0), None)
            if s is None: return 0
            M[k], M[s] = M[s], M[k]; sign = -sign
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                M[i][j] = (M[i][j] * M[k][k] - M[i][k] * M[k][j]) // prev
        prev = M[k][k]
    return sign * M[n - 1][n - 1]

D  = [1, 0, -30, 0, -24, 0, -1]          # t^6 ... t^0
Gp = [27, 0, 0, 0, 0, 0, 16]
Gm = [1323, 0, 0, 0, 0, 0, 38416]
rp, rm = bareiss(sylvester(D, Gp)), bareiss(sylvester(D, Gm))
print("Res(D,G+) =", rp, " note value:", 4657**2 * 14083**2, " match:", abs(rp) == 4657**2 * 14083**2, " sign:", 1 if rp > 0 else -1)
print("Res(D,G-) =", rm, " note value:", 7**12 * 101**4 * 46838347**2, " match:", abs(rm) == 7**12 * 101**4 * 46838347**2, " sign:", 1 if rm > 0 else -1)
def isprime(k):
    if k < 2: return False
    p = 2
    while p * p <= k:
        if k % p == 0: return False
        p += 1
    return True
print("primes 4657,14083,101,7,46838347:", [isprime(x) for x in (4657, 14083, 101, 7, 46838347)])

# gcd over F_101
P = 101
def trim(a):
    while a and a[-1] % P == 0: a.pop()
    return a
def pmod(a, b):  # polys as low->high lists
    a = [x % P for x in a]; trim(a); inv = pow(b[-1], -1, P)
    while len(a) >= len(b):
        c = a[-1] * inv % P; s = len(a) - len(b)
        for i, y in enumerate(b): a[s + i] = (a[s + i] - c * y) % P
        trim(a)
    return a
def gcd(a, b):
    a = trim([x % P for x in a]); b = trim([x % P for x in b])
    while b: a, b = b, pmod(a, b)
    inv = pow(a[-1], -1, P); return [x * inv % P for x in a]
lo = lambda hi: hi[::-1]
g = gcd(lo(D), lo(Gm))
print("gcd(D,G-) mod 101 (low->high coeffs):", g, " equals t^2+32:", g == [32, 0, 1])
print("t^2+32 has root mod 101?", any((x * x + 32) % 101 == 0 for x in range(101)))
print("gcd(D,G+) mod 101:", gcd(lo(D), lo(Gp)))
