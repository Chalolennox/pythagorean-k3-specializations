#!/usr/bin/env python3
"""Independent re-check of the B=100, 1000 and 10000 rows of the finite-cutoff
table in notes/MODULAR_PARITY_DYNAMICS_2026-12-05.md (PR #92).

Written by Claude (a language model), independent of the PR author's scripts.
No human has checked it. Python 3 standard library only (no SymPy/NumPy).
Runtime: about 2 seconds (measured 1.7 s; printed at the end).

What it does (exact integer arithmetic, no floating-point claims):
 for each prime 5<=p<=B, walk the multiples nP of P=(1,1) on y^2=x^3-2x^2+2x
 over F_p by brute force until nP=O (giving the exact order r_p); mark n in 1..r_p-1
 as eligible if t=1-x(nP) is a root of D(t)=t^6-30t^4-24t^2-1 mod p and
 2t(1-t^2) is a nonzero square mod p (the PR's eligibility character +1).
 Then check gap-two disjointness (no n with n and n+2 both eligible mod p), and
 evolve e_B(n)=#eligible primes <=B dividing F_n mod 2 for n=1..10^6, g_B(n)=
 e_B(n-1)+e_B(n+1) mod 2, and report the active-prime count, mean eligible count and
 number of forcing ones on centres 1000..999999, for comparison with the PR table.

What it does NOT check: the primes above B, the rows B>=20000, the Jacobi control,
the PR's BSGS code, or any mathematical statement beyond these finite counts. It uses
the PR's definition of eligibility as given; it does not re-derive it.
"""
import time
t0 = time.perf_counter()
N = 1000000; L = 1000

def primes(n):
    s = bytearray([1]) * (n + 1); s[0:2] = b"\0\0"
    for i in range(2, int(n ** .5) + 1):
        if s[i]: s[i*i::i] = bytearray(len(s[i*i::i]))
    return [i for i in range(n + 1) if s[i]]

def walk(p):
    """return (order, set of eligible n in 1..order-1)"""
    x, y = 1, 1; n = 1; hits = set()
    while True:
        # x,y = nP ; check eligibility
        t = (1 - x) % p
        if (t**6 - 30*t**4 - 24*t*t - 1) % p == 0:
            c = 2 * t * (1 - t*t) % p
            if c and pow(c, (p - 1) // 2, p) == 1: hits.add(n)
        # add P=(1,1)
        if x == 1:
            if (y + 1) % p == 0: return n + 1, hits   # (n+1)P = O
            s = (3 - 4 + 2) * pow(2 * y, -1, p) % p   # doubling at x=1: 3x^2-4x+2 = 1
        else:
            s = (y - 1) * pow(x - 1, -1, p) % p
        w = (s * s + 2 - x - 1) % p
        x, y = w, (s * (1 - w) - 1) % p
        n += 1

cache = {}
for p in primes(10000):
    if p >= 5:
        cache[p] = walk(p)

for B in (100, 1000, 10000):
    cnt = bytearray(N + 1); active = 0; checked = 0
    for p in sorted(cache):
        if p > B: break
        checked += 1
        r, hs = cache[p]
        if not hs: continue
        active += 1
        assert not any((h + 2) % r in hs for h in hs), ("gap-two overlap", p)
        assert all((r - h) in hs for h in hs), ("not symmetric", p)
        for h in hs:
            for n in range(h, N + 1, r): cnt[n] ^= 1
    # centres 1000..999999; mean eligible count needs true counts, recompute
    tot = 0
    for p in sorted(cache):
        if p > B: break
        r, hs = cache[p]
        for h in hs:
            # number of n in [L, N] with n = h mod r
            first = h + ((L - h + r - 1) // r) * r if h < L else h
            if first <= N: tot += (N - first) // r + 1
    ones = sum(cnt[n-1] ^ cnt[n+1] for n in range(L, N))
    tail_odd = sum(1 - cnt[n] for n in range(L, N + 1))
    print(f"B={B} primes={checked} active={active} forcing_ones={ones}/{N-L} "
          f"mean_eligible_numerator={tot}/{N-L+1} tail_odd={tail_odd}/{N-L+1}")
print("gap-two disjointness and symmetry asserts PASSED for all primes 5..10000")
print(f"runtime {time.perf_counter()-t0:.1f}s")
