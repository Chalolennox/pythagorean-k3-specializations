#!/usr/bin/env python3
"""Claude, 2026-12-05, stdlib only.  Deterministic primality proof (Pocklington) of the 42-digit factor of N_9, or report failure.
n = 949422469729513196700385704989772978754361.  Factors n-1 partially (trial division + Pollard rho within a time budget) and
applies Pocklington: if F | n-1 is fully factored with F > sqrt(n) and for each prime q | F there is a with a^(n-1)=1 mod n and
gcd(a^((n-1)/q)-1, n)=1, then n is prime."""
import random, time
from math import gcd, isqrt
n = 949422469729513196700385704989772978754361
def is_sp(n, bases=(2,3,5,7,11,13,17,19,23,29,31,37)):  # deterministic only for n < 3.18e23
    if n < 2: return False
    for q in bases:
        if n % q == 0: return n == q
    d, s = n - 1, 0
    while d % 2 == 0: d //= 2; s += 1
    for a in bases:
        x = pow(a, d, n)
        if x in (1, n - 1): continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1: break
        else: return False
    return True
def rho(m, deadline):
    if m % 2 == 0: return 2
    while time.time() < deadline:
        c = random.randrange(1, m); x = y = random.randrange(m); d = 1
        f = lambda v: (v * v + c) % m
        while d == 1:
            x = f(x); y = f(f(y)); d = gcd(abs(x - y), m)
            if time.time() > deadline: return None
        if d != m: return d
    return None
def factor(m, deadline, out):
    if m == 1: return
    if is_sp(m): out[m] = out.get(m, 0) + 1; return
    d = rho(m, deadline)
    if d is None: out['rest'] = out.get('rest', 1) * m; return
    factor(d, deadline, out); factor(m // d, deadline, out)
random.seed(7)
DET = 318665857834031151167461      # first 12 prime bases are deterministic below this bound
def prove(n, depth=0):
    """True if n is proved prime (deterministic MR below DET, otherwise recursive Pocklington)."""
    if n < DET: return is_sp(n)
    m = n - 1; out = {}
    for q in range(2, 10 ** 5):
        while m % q == 0: out[q] = out.get(q, 0) + 1; m //= q
    factor(m, time.time() + 120, out)
    rest = out.pop('rest', 1); F = 1
    for q, e in out.items(): F *= q ** e
    if F * F <= n: return False
    for q in out:
        if not prove(q, depth + 1): return False
        for a in range(2, 300):
            if pow(a, n - 1, n) == 1 and gcd(pow(a, (n - 1) // q, n) - 1, n) == 1: break
        else: return False
    print('  ' * depth + 'proved prime: %d  (n-1 = %s%s)' % (n, ' * '.join('%d^%d' % (q, e) if e > 1 else str(q) for q, e in sorted(out.items())), ' * ?' if rest > 1 else ''))
    return True
m = n - 1; out = {}
for q in range(2, 10 ** 6):
    while m % q == 0: out[q] = out.get(q, 0) + 1; m //= q
print('after trial division by primes < 10^6, cofactor has %d digits' % len(str(m)))
factor(m, time.time() + 240, out)
rest = out.pop('rest', 1)
print('n-1 =', ' * '.join('%d^%d' % (q, e) if e > 1 else str(q) for q, e in sorted(out.items())), '* (unfactored %d)' % rest if rest > 1 else '')
F = 1
for q, e in out.items(): F *= q ** e
print('factored part F has %d digits; F > sqrt(n)?' % len(str(F)), F * F > n)
print('PROVED PRIME (recursive Pocklington, every prime factor of F itself proved):', prove(n))
