#!/usr/bin/env python3
"""Claude (a language model), 2026-12-06; no human review.  Stdlib only.  Independent replay of the finite inputs of
notes/ROOT_PARITY_UNIT_RANK_DYNAMICS_2026-12-06.md: (1) the classes a = 1-t, delta = (1-t)(1+t^2), gamma = 2t(1-t^2), 2 are independent in K*/K*^2
(binary rank of their Legendre symbols at the degree-one places (p,t) = (7,3),(7,4),(19,2),(19,17)); (2) the seed n = 7 on the translated branch:
t(7P+T) = 1 - 2/x(7P) (T = (0,0), x(Q+T) = 2/x(Q)), the factorisation of F, primality of the four good primes, and their gamma symbols."""
from fractions import Fraction as F
from math import isqrt
def leg(a, p):
    a %= p
    return 0 if a == 0 else (1 if pow(a, (p - 1) // 2, p) == 1 else -1)
cols = [(7, 3), (7, 4), (19, 2), (19, 17)]
print("D(t) = 0 at the four places:", [(t ** 6 - 30 * t ** 4 - 24 * t * t - 1) % p == 0 for p, t in cols])
rows = []
for name, fn in (("a", lambda t, p: 1 - t), ("delta", lambda t, p: (1 - t) * (1 + t * t)), ("gamma", lambda t, p: 2 * t * (1 - t * t)), ("2", lambda t, p: 2)):
    rows.append([0 if leg(fn(t, p), p) == 1 else 1 for p, t in cols])
def rank(M):
    M = [r[:] for r in M]; rk = 0
    for c in range(len(M[0])):
        piv = next((i for i in range(rk, len(M)) if M[i][c]), None)
        if piv is None: continue
        M[rk], M[piv] = M[piv], M[rk]
        for i in range(len(M)):
            if i != rk and M[i][c]: M[i] = [x ^ y for x, y in zip(M[i], M[rk])]
        rk += 1
    return rk
print("bit rows (a, delta, gamma, 2):", rows, " binary rank:", rank(rows))
assert rank(rows) == 4
def add(A, B):
    (x, y), (z, w) = A, B
    t = (3 * x * x - 4 * x + 2) / (2 * y) if x == z else (w - y) / (z - x)
    v = t * t + 2 - x - z
    return v, t * (x - v) - y
P = (F(1), F(1)); R = P
for n in range(2, 8): R = add(R, P)
x7 = R[0]
assert isqrt(x7.numerator) ** 2 == x7.numerator and isqrt(x7.denominator) ** 2 == x7.denominator
t = 1 - 2 / x7
print("t(7P+T) =", t, "; claimed 1351283519/1591132321:", t == F(1351283519, 1591132321))
u, v = t.numerator, t.denominator
N = abs(u ** 6 - 30 * u ** 4 * v ** 2 - 24 * u ** 2 * v ** 4 - v ** 6)
claimed = [62653, 238858259, 138886167672809043791, 210834378622780780591]
def mr(n):
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0: return n == p
    d = n - 1; s = 0
    while d % 2 == 0: d //= 2; s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x in (1, n - 1): continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1: break
        else: return False
    return True
m = N
for q in claimed:
    assert m % q == 0; m //= q
e = 0
while m % 23 == 0: m //= 23; e += 1
print("|F| = (the four primes) * 23^%d * %d  (%d = 2*3^3, the part dividing 6 that the note discards)" % (e, m, m))
print("Miller-Rabin, 12 bases (deterministic below 3.18e23):", [mr(q) for q in claimed])
c = 2 * t * (1 - t * t)
for q in claimed:
    cm = c.numerator * pow(c.denominator, -1, q) % q
    print("p = %d: gamma symbol %+d (%s), valuation of F exactly one: %s" % (q, leg(cm, q), "eligible" if leg(cm, q) == 1 else "ineligible", (N // q) % q != 0))
