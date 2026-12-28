#!/usr/bin/env python3
"""Independent replay (Claude, 2026-12-04, stdlib only) of the first-obstruction table of
notes/PRIMITIVE_GCD_LATTICE_FROBENIUS_TAIL_2026-12-04.md and the effect of the prime cutoff.
Own code (bytearray marking, no use of the owner's script).  Reads notes/data/pr92_accessible_classes_1e6.txt.gz.
m in [2,X] is *obstructed by p* iff m+1 or m-1 is congruent mod r_p to an accessible class of p.
Prints, for several X and prime cutoffs Y: survivors (never obstructed by any p<=Y), and for the tail
(first obstruction at order r>X) the numbers with gcd(m,r)=1."""
import gzip
from math import gcd
rows = []
for l in gzip.open('notes/data/pr92_accessible_classes_1e6.txt.gz', 'rt'):
    t = l.split(None, 3)
    rows.append((int(t[1]), int(t[2]), [int(x) for x in t[3].strip()[1:-1].split(',')]))
rows.sort()
def run(X, Y):
    first = [0] * (X + 2)         # least obstructing order (ties irrelevant here)
    for r, p, A in rows:
        if p > Y: continue
        for a in A:
            for s in (-1, 1):
                b = (a + s) % r          # forbidden class of m
                m = b if b >= 2 else b + r
                while m <= X:
                    if first[m] == 0 or r < first[m]: first[m] = r
                    m += r
    surv = sum(1 for m in range(2, X + 1) if first[m] == 0)
    early = sum(1 for m in range(2, X + 1) if 0 < first[m] <= X)
    tail = [m for m in range(2, X + 1) if first[m] > X]
    g1 = sum(1 for m in tail if gcd(m, first[m]) == 1)
    return surv, early, len(tail), g1
print('X, cutoff Y: survivors, first r<=X, first r>X, (g=1 among tail)')
for X in (100, 1000, 10000, 100000):
    for Y in (10**3, 10**4, 10**5, 3 * 10**5, 10**6):
        if Y < X: continue
        print(X, Y, run(X, Y))
