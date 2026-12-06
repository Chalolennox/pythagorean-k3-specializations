#!/usr/bin/env python3
"""Independent check for PR #92 (four-state notes of 2026-12-06).

Written by Claude (a language model), independent of the PR author's scripts.
No human has checked it. Stdlib only (no sympy). Runtime: under 5 seconds.

Checks (exact integer arithmetic):
  1. U, V, C are read from notes/FOUR_STATE_FULL_ROOT_ATTEMPT_2026-12-06.md;
     gcd(U,V)=1, U = V mod 144, F(U,V) = -54*149*C with
     F = U^6-30U^4V^2-24U^2V^4-V^6.
  2. Jacobi(2UV(V^2-U^2), 149) = Jacobi(..., C) = +1; gcd(V^2-U^2,2UV,V^2+U^2)=2
     and (V^2+U^2)/2 = 1 mod 8.
  3. C has no prime factor below 10^6 and passes 40 Miller-Rabin rounds
     (a probable-prime test only, NOT a primality proof).
  4. Local data in FINITE_CUTOFF_INDUCTION_DISRUPTION and AUTONOMOUS_ONE_HOT notes:
     for (p,h) in (7,3),(149,20),(83,18),(197,34): D(h)=0 mod p and
     gamma(h)=2h(1-h^2) is a square mod p; for p=197,h=34, a=2h+1, b=-h gives
     R(1,h)=1, R(h,1)=1, R(1,1)=h mod p; D(1)=D(-1)=-54.
Does NOT check: the Magma primality proof, any root number, the sextic
factorisations of other rows, the elliptic-curve or Riemann-Hurwitz arguments,
or the CRT/real-valued trajectory. Evidence from Claude, not a Certified result.
"""
import re, random
from math import gcd
t = open('notes/FOUR_STATE_FULL_ROOT_ATTEMPT_2026-12-06.md').read()
g = lambda k: int(re.search(r'\n' + k + r'=(-?\d+)', t).group(1))
U, V, C = g('U'), g('V'), g('C')
ok = True
def chk(name, c):
    global ok
    ok &= bool(c); print(('PASS ' if c else 'FAIL ') + name)
def jac(a, n):
    a %= n; r = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5): r = -r
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3: r = -r
        a %= n
    return r if n == 1 else 0
F = U**6 - 30*U**4*V**2 - 24*U**2*V**4 - V**6
chk('gcd(U,V)=1', gcd(U, V) == 1)
chk('U = V mod 144, gcd(V,144)=1', (U - V) % 144 == 0 and gcd(V, 144) == 1)
chk('F(U,V) = -54*149*C', F == -54*149*C)
G = 2*U*V*(V*V - U*U)
chk('Jacobi(G,149)=+1', jac(G, 149) == 1)
chk('Jacobi(G,C)=+1', jac(G, C) == 1)
d = gcd(gcd(V*V - U*U, 2*U*V), V*V + U*U)
chk('gcd = 2 and c = 1 mod 8', d == 2 and ((V*V + U*U)//2) % 8 == 1)
sieve = bytearray([1]) * (10**6); sieve[0] = sieve[1] = 0
for i in range(2, 1000):
    if sieve[i]: sieve[i*i::i] = bytearray(len(sieve[i*i::i]))
chk('no prime factor of C below 10^6', all(C % p for p in range(2, 10**6) if sieve[p]))
def mr(n, k=40):
    d, s = n - 1, 0
    while d % 2 == 0: d //= 2; s += 1
    rnd = random.Random(1)
    for _ in range(k):
        y = pow(rnd.randrange(2, n - 1), d, n)
        if y in (1, n - 1): continue
        for _ in range(s - 1):
            y = y*y % n
            if y == n - 1: break
        else: return False
    return True
chk('C passes 40 Miller-Rabin rounds (probable prime only)', mr(C))
D = lambda x: x**6 - 30*x**4 - 24*x**2 - 1
sq = lambda x, p: x % p == 0 or pow(x, (p - 1)//2, p) == 1
for p, h in ((7, 3), (149, 20), (83, 18), (197, 34)):
    chk('p=%d h=%d: D(h)=0 mod p, gamma square' % (p, h), D(h) % p == 0 and sq(2*h*(1 - h*h), p))
p, h = 197, 34; a, b = 2*h + 1, -h
R = lambda s, x: ((a*x + b) * pow(x*x, -1, p) - s) % p
chk('197 three-cycle R(1,h)=1,R(h,1)=1,R(1,1)=h', (R(1, h), R(h, 1), R(1, 1)) == (1, 1, h))
chk('D(1)=D(-1)=-54', D(1) == -54 and D(-1) == -54)
print('ALL PASS' if ok else 'SOME FAIL')
