#!/usr/bin/env python3
"""Claude, 2026-12-05, stdlib only.  Aggregates /tmp/relaxed_part0.txt (from pr92_relaxed_scan_independent.py 0 1) into the histograms of
section 2 of HIGHER_RANK_RELAXED_ELIGIBILITY_COEFFICIENTS_2026-12-05.md and runs the q-window scan of section 3 (own point counts)."""
import sys, importlib.util
from collections import Counter
from math import isqrt
spec = importlib.util.spec_from_file_location('m', 'code/verify/pr92_central_order_34_independent.py')
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
import gzip
names = ('eligible', 'cyclic', 'c2', 'c6', 'c12', 'rational', 'squarex', 'annihilated')
cls = {}
for l in gzip.open('notes/data/pr92_accessible_classes_1e6.txt.gz', 'rt'):
    t = l.split(None, 3); cls[int(t[2])] = (int(t[1]), [int(x) for x in t[3].strip()[1:-1].split(',')])
rec = []
for l in open(sys.argv[1] if len(sys.argv) > 1 else '/tmp/relaxed_part0.txt'):
    a = l.split(); r, p = int(a[0]), int(a[1]); C = dict(zip(names, map(int, a[2:]))); rec.append((r, p, cls[p][1], C))
assert len(rec) == 5123
hist = {k: Counter() for k in names}
for r, p, A, C in rec:
    for k in names: hist[k][C[k]] += 1
print('counts by k = 0..6 distinct x-coordinates')
for k in names: print('%-12s' % k, ' '.join(str(hist[k][j]) for j in range(7)))
print('primes with >= 2 / 3 / 5 coordinates:')
for k in names:
    print('  %-12s %d / %d / %d' % (k, *(sum(v for j, v in hist[k].items() if j >= t) for t in (2, 3, 5))))
rec.sort(key=lambda z: (z[0], z[1]))
for X in (1000, 10000, 100000):
    first = [None] * (X + 1)
    for r, p, A, C in rec:
        for a in {(j + u) % r for j in A for u in (-1, 1)}:
            for mm in range(a if a >= 2 else a + r, X + 1, r):
                if first[mm] is None: first[mm] = (r, C)
    hh = {k: Counter() for k in names}
    for e in first[2:]:
        if e is None or e[0] <= X: continue
        for k in names: hh[k][e[1][k]] += 1
    print('first obstruction r>X, X =', X)
    for k in ('eligible', 'cyclic', 'c2', 'c6', 'c12', 'rational'): print('   %-10s' % k, [hh[k][j] for j in range(1, 7)])
    tot = sum(hh['eligible'].values()); k2 = sum(v for j, v in hh['eligible'].items() if j >= 2); k2c = sum(v for j, v in hh['c12'].items() if j >= 2)
    print('   eligible k>=2: %d of %d (%.1f%%); c12 k>=2: %d (%.1f%%)' % (k2, tot, 100 * k2 / tot, k2c, 100 * k2c / tot))
# q-window
def count_points(p):
    sq = bytearray(p)
    for j in range(1, p): sq[j * j % p] = 1
    n = 1
    for z in range(p):
        f = z * (z * z - 2 * z + 2) % p
        n += 1 if f == 0 else (2 if sq[f] else 0)
    return n
win = []; fb = 0
for r, p, A, C in rec:
    B = isqrt(4 * p); lo = -(-(p + 1 - B) // r); hi = (p + 1 + B) // r
    if lo == hi: N = lo * r
    elif lo > hi: raise SystemExit('no multiple?')
    else: fb += 1; N = count_points(p)
    assert N % r == 0 and m.mul(N, (1, 1), p) is None
    I = N // r
    for q in sorted(set(m.factor_small(I))):
        if q < 3 or q ** 4 <= p or q * q >= p: continue
        win.append((p, q, N, r, I, C['rational'], 'cyclic' if not (N % (q * q) == 0 and (p - 1) % q == 0) else 'noncyclic-or-unknown'))
print('point-count fallbacks (ambiguous Hasse multiples):', fb)
print('window incidences p^(1/4)<q<p^(1/2), q odd prime | I_p:', win)
