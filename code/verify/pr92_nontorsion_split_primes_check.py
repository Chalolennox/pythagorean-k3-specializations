#!/usr/bin/env python3
"""Claude, 2026-12-04, stdlib only.  Checks used in notes/REVIEW_PRIMITIVE_GCD_LATTICE_2026-12-04.md.
(1) At p = 2621 and 93491 the sextic D has six roots t in F_p with y^2 = x(x^2-2x+2), x=1-t, a nonzero square,
    so all twelve targets Q are F_p-rational (p splits completely in the target field, p odd, good reduction).
    #J(F_p) = 2680 and 94022, gcd = 2.  A torsion point of J(K) reduces injectively (p unramified), so its order
    divides gcd = 2.  None of the 12 targets Q, none of the 24 points Q+-P has order <= 2 mod p, hence all are of
    infinite order -- with no use of Galois conjugacy of the twelve points.
(2) Proportion of g in GL2(F_l) with eigenvalue 1 (the sieve weight): (l^2-2)/((l-1)(l^2-1)) = 1/l + O(1/l^2)."""
import importlib.util
from fractions import Fraction
from math import gcd
spec = importlib.util.spec_from_file_location('m', 'code/verify/pr92_central_order_34_independent.py')
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
def count(p):
    n = 1
    for x in range(p):
        f = (x ** 3 - 2 * x * x + 2 * x) % p
        n += 1 if f == 0 else (2 if pow(f, (p - 1) // 2, p) == 1 else 0)
    return n
Ns = []
for p in (2621, 93491):
    N = count(p); Ns.append(N)
    roots = [t for t in range(p) if m.Dmod(t, p) == 0]
    pts = []
    for t in roots:
        x = (1 - t) % p
        ys = m.sqrt_mod(x * x * x - 2 * x * x + 2 * x, p)
        assert len(ys) == 2 and 0 not in ys
        pts += [(x, y) for y in ys]
    assert len(roots) == 6 and len(pts) == 12
    low = 0
    for Q in pts:
        if m.mul(2, Q, p) is None: low += 1
        for s in (-1, 1):
            V = m.add(Q, (1, s % p), p)
            if V is None or m.mul(2, V, p) is None: low += 1
    print('p=%d  #J=%d  roots of D: %d  rational targets: %d  points of order <=2 among 12 Q and 24 Q+-P: %d' % (p, N, len(roots), len(pts), low))
    assert low == 0
print('gcd(#J)=', gcd(*Ns), ' -> every target Q and every Q+-P has infinite order: PASS')
for l in (3, 5, 7, 11, 13):
    tot = ex = 0
    for a in range(l):
        for b in range(l):
            for c in range(l):
                for d in range(l):
                    if (a * d - b * c) % l == 0: continue
                    tot += 1
                    if ((1 - a) * (1 - d) - b * c) % l == 0: ex += 1
    assert Fraction(ex, tot) == Fraction(l * l - 2, (l - 1) * (l * l - 1))
    print('l=%d  P(eigenvalue 1)=%s=%.5f  l*P=%.4f' % (l, Fraction(ex, tot), ex / tot, ex / tot * l))
print('PASS')
