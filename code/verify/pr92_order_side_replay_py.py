#!/usr/bin/env python3
"""Independent pure-Python (big-int) replay of the order-side exact sieve of
notes/ORDER_SIDE_EXACT_SIEVE_2026-12-04.md.  No GMP, no sympy.

J: y^2 = x^3 - 2x^2 + 2x, P = (1,1), w_n = psi_n(P).  For each r <= R: W_r = |w_r| with factors 2,3
stripped and with every w_{r/q} (q | r prime) divided out repeatedly; then for 2 <= a <= r/2 print
gcd(W_r, Phi(U_a, V_a)) when != 1, with U_a = w_{a-1} w_{a+1}, V_a = w_a^2,
Phi(U,V) = U^6 - 30 U^4 V^2 - 24 U^2 V^4 - V^6.
Output rows 'GCD r a g' comparable to notes/data/pr92_order_side_gcd450.txt.
Usage: python3 pr92_order_side_replay_py.py R [rmin rmax step_offset step]   (parallel split by r)
"""
import sys
from math import gcd

R = int(sys.argv[1])
b2, b4, b6, b8 = -8, 4, 0, -4
x = 1
psi = {0: 0, 1: 1, 2: 2,
       3: 3 * x**4 + b2 * x**3 + 3 * b4 * x**2 + 3 * b6 * x + b8,
       4: 2 * (2 * x**6 + b2 * x**5 + 5 * b4 * x**4 + 10 * b6 * x**3 + 10 * b8 * x**2
               + (b2 * b8 - b4 * b6) * x + (b4 * b8 - b6**2))}
assert psi[3] == 3 and psi[4] == -20
def get(n):
    if n in psi: return psi[n]
    k = n // 2
    if n % 2:  # psi_{2k+1} = psi_{k+2} psi_k^3 - psi_{k-1} psi_{k+1}^3
        v = get(k + 2) * get(k)**3 - get(k - 1) * get(k + 1)**3
    else:      # psi_{2k} = psi_k (psi_{k+2} psi_{k-1}^2 - psi_{k-2} psi_{k+1}^2) / psi_2
        num = get(k) * (get(k + 2) * get(k - 1)**2 - get(k - 2) * get(k + 1)**2)
        assert num % 2 == 0
        v = num // 2
    psi[n] = v
    return v
for n in range(R + 2): get(n)
# sanity: elliptic divisibility sequence, w_n | w_{kn}
for n in (2, 3, 5, 7, 9, 12):
    assert psi[6 * n] % psi[n] == 0 if 6 * n <= R + 1 else True

def primes_of(n):
    f = []; d = 2
    while d * d <= n:
        if n % d == 0:
            f.append(d)
            while n % d == 0: n //= d
        d += 1
    if n > 1: f.append(n)
    return f

def strip(W, m):
    if m in (0, 1, -1): return W
    while True:
        g = gcd(W, m)
        if g == 1: return W
        W //= g
        # keep dividing while still shares factors
def Phi(U, V):
    U2 = U * U; V2 = V * V
    return U2 * U2 * U2 - 30 * U2 * U2 * V2 - 24 * U2 * V2 * V2 - V2 * V2 * V2

lo, hi, off, step = 2, R, 0, 1
if len(sys.argv) > 2:
    lo, hi, off, step = map(int, sys.argv[2:6])
for r in range(lo, hi + 1):
    if (r - lo) % step != off: continue
    W = abs(psi[r])
    for m in (2, 3):
        while W % m == 0: W //= m
    for q in primes_of(r):
        W = strip(W, abs(psi[r // q]))
    if W == 1:
        continue
    for a in range(2, r // 2 + 1):
        w1, w0, w2 = psi[a - 1] % W, psi[a] % W, psi[a + 1] % W
        U = w1 * w2 % W; V = w0 * w0 % W
        g = gcd(W, Phi(U, V) % W)
        if g != 1:
            print('GCD', r, a, g, flush=True)
