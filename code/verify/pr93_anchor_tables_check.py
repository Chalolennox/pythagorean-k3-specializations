"""Independent check of the anchor four-vector tables of PR #93.

Written by Claude (a language model), independent of the PR author's scripts.
No human has checked it. Stdlib only, exact integer/Fraction arithmetic.
Runtime: under 1 second. Run from the repository root:
    python3 code/verify/pr93_anchor_tables_check.py

Checks (n=3..9) on J: y^2=x^3-2x^2+2x, P=(1,1), T=(0,0), t=1-x(R)=u/v:
  * for R=nP+T: q=sqrt(v), r=sqrt((v-u)/2), h=sqrt((u^2+v^2)/2), a=r/3, l=(u+v)/16,
    q^2=9a^2+8l, h^2=81a^4+64l^2 (notes/translated_anchor_four_vectors_through9.md);
  * for R=nP: r0=sqrt(v-u), b0=u+v, q0=sqrt(v), h0=sqrt(u^2+v^2), 2q0^2=r0^2+b0,
    2h0^2=r0^4+b0^2, and the T-translation t->(t+1)/(t-1) gives u'=-b0, v'=r0^2
    (notes/anchor_four_vector_branch_translation_through9.md);
  * sign of F=u^6-30u^4v^2-24u^2v^4-v^6 on both orbits;
  * |F| with 2,3 removed equals N in data/factorizations.json and the listed primes multiply to N.
Does NOT check: primality of the listed primes, valuations/squarefreeness beyond the product,
the W / nodal V signs, or any infinitude / root-number claim.
"""
import json
from fractions import Fraction as Fr
from math import isqrt


def add(P, Q):
    if P is None: return Q
    if Q is None: return P
    (x1, y1), (x2, y2) = P, Q
    if x1 == x2 and y1 == -y2: return None
    l = (3*x1*x1 - 4*x1 + 2)/(2*y1) if P == Q else (y2 - y1)/(x2 - x1)
    x3 = l*l + 2 - x1 - x2
    return (x3, l*(x1 - x3) - y1)


def rt(n):
    assert n >= 0
    r = isqrt(n); assert r*r == n; return r


def Fval(u, v): return u**6 - 30*u**4*v**2 - 24*u**2*v**4 - v**6


def strip(n):
    n = abs(n)
    for p in (2, 3):
        while n % p == 0: n //= p
    return n


ents = {(e['orbit'], e['n']): e for e in json.load(open('data/factorizations.json'))['entries']}
P = (Fr(1), Fr(1)); T = (Fr(0), Fr(0)); Q = None
for n in range(1, 10):
    Q = add(Q, P)
    if n < 3: continue
    t = 1 - add(Q, T)[0]; u, v = t.numerator, t.denominator
    q = rt(v); r = rt((v - u)//2); assert (v - u) % 2 == 0
    assert (u*u + v*v) % 2 == 0; h = rt((u*u + v*v)//2)
    a = Fr(r, 3); l = Fr(u + v, 16)
    assert q*q == 9*a*a + 8*l and h*h == 81*a**4 + 64*l*l
    sT = '+' if Fval(u, v) > 0 else '-'
    ok1 = strip(Fval(u, v)) == int(ents[('nP+T', n)]['N'])
    t0 = 1 - Q[0]; u0, v0 = t0.numerator, t0.denominator
    r0 = rt(v0 - u0); b0 = u0 + v0; q0 = rt(v0); h0 = rt(u0*u0 + v0*v0)
    assert 2*q0*q0 == r0*r0 + b0 and 2*h0*h0 == r0**4 + b0*b0
    tt = (t0 + 1)/(t0 - 1)
    assert (tt.numerator, tt.denominator) == (-b0, r0*r0)
    assert q == r0 and r == q0 and h == h0
    s0 = '+' if Fval(u0, v0) > 0 else '-'
    ok2 = strip(Fval(u0, v0)) == int(ents[('nP', n)]['N'])
    for o in ('nP', 'nP+T'):
        pr = 1
        for p in ents[(o, n)]['primes']: pr *= int(p)
        assert pr == int(ents[(o, n)]['N'])
    assert ok1 and ok2
    print(f"n={n} nP+T: a={a} l={l} q={q} h={h} signF={sT} | nP: r0={r0} b0={b0} q0={q0} h0={h0} signF={s0} | N match OK")
print("ALL CHECKS PASSED")
