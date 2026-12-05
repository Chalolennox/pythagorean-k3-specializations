#!/usr/bin/env python3
"""Claude, 2026-12-05, stdlib only (no SymPy).  Independent replay of the relaxed-eligibility scan of
notes/HIGHER_RANK_RELAXED_ELIGIBILITY_COEFFICIENTS_2026-12-05.md section 2 and the q-window of section 3.
For each of the 5123 accessible primes (notes/data/pr92_accessible_classes_1e6.txt.gz): all F_p-rational targets (roots t of D,
y^2 = (1-t)(1+t^2) a nonzero square); for each target Q: cyclic (Q in <P>), eligible (cyclic and (2t(1-t^2)/p)=1), c*Q in <P> (c=2,6,12),
x a square, r*Q = O.  Counts of DISTINCT x-coordinates (both signs of y give one).  Usage: part nparts  (writes a pickle-free text file)."""
import sys, gzip, importlib.util
from math import isqrt
spec = importlib.util.spec_from_file_location('m', 'code/verify/pr92_central_order_34_independent.py')
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
add, mul, neg, legendre, sqrt_mod = m.add, m.mul, m.neg, m.legendre, m.sqrt_mod
part, nparts = int(sys.argv[1]), int(sys.argv[2])
rows = []
for l in gzip.open('notes/data/pr92_accessible_classes_1e6.txt.gz', 'rt'):
    t = l.split(None, 3); rows.append((int(t[1]), int(t[2]), [int(x) for x in t[3].strip()[1:-1].split(',')]))
rows.sort()
names = ('eligible', 'cyclic', 'c2', 'c6', 'c12', 'rational', 'squarex', 'annihilated')
out = open('/tmp/relaxed_part%d.txt' % part, 'w')
for idx, (r, p, A) in enumerate(rows):
    if idx % nparts != part: continue
    P = (1, 1); b = isqrt(r - 1) + 1
    tab = {}; U = None
    for j in range(b):
        tab.setdefault(U, j); U = add(U, P, p)
    step = neg(U, p) if U is not None else None
    def inP(Q):
        for i in range((r + b - 1) // b):
            j = tab.get(Q)
            if j is not None and i * b + j < r: return True
            Q = add(Q, step, p)
        return False
    # roots of D(t) in F_p
    D = [(-1) % p, 0, (-24) % p, 0, (-30) % p, 0, 1]
    roots = m.linear_roots(D, p)
    C = dict.fromkeys(names, 0); elig_cls = []
    for t in roots:
        x = (1 - t) % p
        ys = sqrt_mod(x * (x * x - 2 * x + 2) % p, p)
        if not ys or ys[0] == 0: continue
        Q = (x, ys[0])
        C['rational'] += 1
        C['squarex'] += legendre(x, p) == 1
        C['annihilated'] += mul(r, Q, p) is None
        cyc = inP(Q)
        if cyc:
            C['cyclic'] += 1
            if legendre(2 * t * (1 - t * t) % p, p) == 1: C['eligible'] += 1
        for nm, c in (('c2', 2), ('c6', 6), ('c12', 12)):
            C[nm] += inP(mul(c, Q, p))
    assert C['eligible'] * 2 == len(A), (p, C['eligible'], A)
    out.write('%d %d %s\n' % (r, p, ' '.join(str(C[k]) for k in names))); out.flush()
