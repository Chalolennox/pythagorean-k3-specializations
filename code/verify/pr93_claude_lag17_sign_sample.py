#!/usr/bin/env python3
"""pr93_claude_lag17_sign_sample.py

Written by Claude (a language model), independent of the PR #93 author's scripts.
No human has checked it.  Stdlib only, exact Fraction/integer arithmetic.
Runtime: well under 5 seconds.

Checks (from notes/lag17_recurrent_exclusive_flip_blocks.md and
notes/full_circle_nodal_transfer.md, section 1 for the definitions):
  * J: y^2=x^3-2x^2+2x, P=(1,1), n*P by exact chord-tangent addition (on-curve check).
  * t_n = 1-x(nP); A=(1-t^2)/(1+t^2), B=2t/(1+t^2), x*=144-6B/A,
    d_n = x*^3+4A x*-8B; the sign of d_n for n=1..26 (and none of them 0 or a pole).
  * the transfer R_n=(-1)^(n+1) sign(d_n) * C_{p*,n} with C_{p*,n}=+1 whenever
    t_n is not congruent to t0=719407763 mod p*=767397887 (checked per n; if t_n
    is congruent, C is NOT evaluated here and the n is reported).
  * T_n(17)=R_n R_{n+17} for n=1..9, under the assumption C=+1 (verified residue-wise).
  * order of P modulo p*? NOT computed (not needed for the sample).
  * D(-10)=697599, D(0)=-1, D(1)=-54, D(i)=-8, hence Res(D,(1-t)(1+t^2))=-3456.
  * 767397887 is prime (trial division), =3 mod 4.
It does NOT check the root-number/Hilbert-symbol formula R_n = ... itself, the
exceptional correction beyond the residue test, the recurrence argument, or any
claim about all n.  Evidence from Claude only, not a Certified result.
"""
from fractions import Fraction as F
from math import isqrt

def add(P, Q):
    if P is None: return Q
    if Q is None: return P
    x1, y1 = P; x2, y2 = Q
    if x1 == x2:
        if y1 + y2 == 0: return None
        m = (3*x1*x1 - 4*x1 + 2) / (2*y1)
    else:
        m = (y2 - y1) / (x2 - x1)
    x3 = m*m + 2 - x1 - x2        # a2=-2  =>  x3 = m^2 - a2 - x1 - x2
    y3 = m*(x1 - x3) - y1
    return (x3, y3)

P = (F(1), F(1))
assert P[1]**2 == P[0]**3 - 2*P[0]**2 + 2*P[0]
pts = {1: P}
for n in range(2, 28):
    pts[n] = add(pts[n-1], P)
    x, y = pts[n]
    assert y*y == x**3 - 2*x*x + 2*x

pstar = 767397887
assert all(pstar % q for q in range(2, isqrt(pstar)+1)) and pstar % 4 == 3
t0 = 719407763

def dval(t):
    A = (1 - t*t)/(1 + t*t); B = 2*t/(1 + t*t)
    xs = 144 - 6*B/A
    return xs**3 + 4*A*xs - 8*B

sg = {}
for n in range(1, 28):
    t = 1 - pts[n][0]
    d = dval(t)
    assert d != 0
    sg[n] = 1 if d > 0 else -1
    res = (t.numerator * pow(t.denominator, -1, pstar)) % pstar
    print(f"n={n:2d} sign d_n={'+' if sg[n]>0 else '-'}  t_n mod p* ={res}{'  <-- EXCEPTIONAL RESIDUE' if res==t0 else ''}")
    assert res != t0

print("signs d_1..d_9  :", ''.join('+' if sg[n]>0 else '-' for n in range(1, 10)))
print("signs d_18..d_26:", ''.join('+' if sg[n]>0 else '-' for n in range(18, 27)))
R = {n: (-1)**(n+1) * sg[n] for n in range(1, 27)}
print("R_1..R_9  :", ''.join('+' if R[n]>0 else '-' for n in range(1, 10)))
print("R_18..R_26:", ''.join('+' if R[n]>0 else '-' for n in range(18, 27)))
print("T_n(17), n=1..9:", ''.join('+' if R[n]*R[n+17]>0 else '-' for n in range(1, 10)))
# search for smaller lags with all nine opposite
for s in range(1, 18):
    ok = all(R[n]*R[n+s] < 0 for n in range(1, 10)) if 9+s <= 26 else None
    print("lag", s, "all nine T=-1:", ok)

D = lambda t: t**6 - 30*t**4 - 24*t**2 - 1
print("D(-10), D(0), D(1), D(i):", D(-10), D(0), D(1), D(1j).real)
print("Res(D,(1-t)(1+t^2)) = (-1)^18*(-1)^6 * prod D(roots of g) =", D(1)*(-8)*(-8))
