#!/usr/bin/env python3
"""Claude (a language model), 2026-12-06; no human review.  Stdlib only.  Independent test of the 'exact local reflection balance' of
notes/LOCAL_REFLECTION_BALANCE_2026-12-05.md: for p = 7 mod 12 with #J(F_p)/ord(P) = 2 the number e_p of index classes n mod ord(P) with
D(t_n)=0 and chi_p = +1 equals the number j_p with chi_p = -1.  Own point counting (naive), own orders, own enumeration; primes 5 <= p <= Y.
Also tabulates e_p - j_p for the other residue classes mod 12 / indices, to show the scope of the theorem."""
import sys
from collections import Counter, defaultdict
Y = int(sys.argv[1]) if len(sys.argv) > 1 else 20000
def primes(n):
    s = bytearray([1]) * (n + 1); s[0] = s[1] = 0
    for i in range(2, int(n ** .5) + 1):
        if s[i]: s[i*i::i] = bytearray(len(s[i*i::i]))
    return [i for i in range(n + 1) if s[i]]
def fac(n):
    f = {}; d = 2
    while d * d <= n:
        while n % d == 0: f[d] = f.get(d, 0) + 1; n //= d
        d += 1
    if n > 1: f[n] = f.get(n, 0) + 1
    return f
stat = defaultdict(lambda: [0, 0, 0, 0])   # key -> [primes, with e=j, with e!=j, with e+j>0]
viol = []
for p in primes(Y):
    if p < 5: continue
    inv = lambda a: pow(a % p, -1, p)
    def add(A, B):
        if A is None: return B
        if B is None: return A
        (x, y), (z, w) = A, B
        if x == z:
            if (y + w) % p == 0: return None
            k = (3 * x * x - 4 * x + 2) * inv(2 * y) % p
        else: k = (w - y) * inv(z - x) % p
        X = (k * k + 2 - x - z) % p
        return X, (k * (x - X) - y) % p
    cnt = 1
    for x in range(p):
        r_ = (x ** 3 - 2 * x * x + 2 * x) % p
        cnt += 1 if r_ == 0 else (2 if pow(r_, (p - 1) // 2, p) == 1 else 0)
    N = cnt
    # order of P by walking (r <= N): walk until O
    R = (1, 1); r = 1; pts = [None, R]
    while True:
        R = add(R, (1, 1))
        if R is None: break
        r += 1; pts.append(R)
    r += 1   # order of P (the walk stopped at the first n with nP = O)
    assert N % r == 0
    e = j = 0
    for n in range(1, r):
        t = (1 - pts[n][0]) % p
        if (t ** 6 - 30 * t ** 4 - 24 * t * t - 1) % p == 0:
            c = 2 * t * (1 - t * t) % p
            if pow(c, (p - 1) // 2, p) == 1: e += 1
            else: j += 1
    key = (p % 12, "I=2" if N // r == 2 else "I!=2")
    stat[key][0] += 1
    if e + j > 0: stat[key][3] += 1
    if e == j: stat[key][1] += 1
    else:
        stat[key][2] += 1
        if key == (7, "I=2"): viol.append((p, e, j))
print("Y =", Y)
for k in sorted(stat): print("p mod 12 = %2d  %-5s primes %4d   e_p = j_p: %4d   e_p != j_p: %4d   (primes with e_p+j_p > 0: %d)" % (k[0], k[1], *stat[k]))
print("violations of the theorem (p = 7 mod 12, I = 2, e != j):", viol)
