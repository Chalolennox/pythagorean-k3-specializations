#!/usr/bin/env python3
"""Empirical weighted tail R(X,S)/pi(X) = (1/pi(X)) * sum_{p<=X} k_p * I_p * 1[I_p > S] on primes <= 1e7
(k_p = number of accessible coordinates, I_p = #J(F_p)/ord_p(P)), against the rate 1/S of Addendum 48."""
import math
rows = []
for l in open('notes/data/pr92_active_order_eligible_primes_1e7.tsv'):
    t = l.split()
    if len(t) >= 5 and t[0].isdigit():
        p, d, k, N, n = map(int, t[:5])
        if k >= 1: rows.append((p, d, k, N))
# pi(1e7) = 664579
pi = 664579
tot = sum(k * (N // d) for p, d, k, N in rows)
print("mean weight sum k_p I_p / pi(1e7) =", round(tot / pi, 4))
for S in (1, 2, 4, 8, 16, 32, 64, 128, 256, 1024, 4096, 16384, 65536):
    R = sum(k * (N // d) for p, d, k, N in rows if N // d > S)
    print(f"S={S:6d}: R/pi = {R/pi:.6f}   S*R/pi = {S*R/pi:.4f}")
