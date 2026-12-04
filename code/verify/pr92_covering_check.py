#!/usr/bin/env python3
"""Universal-covering checks from notes/data/pr92_accessible_classes_1e6.txt.gz (stdlib only).
Rows 'R r p [a,...]': p prime, r = ord(P mod p), the accessible classes a mod r
(1 - x(aP) a root of t^6-30t^4-24t^2-1 with 2t(1-t^2) a nonzero square mod p), produced by
pr92_order_side_replay.c with no order cap.
Covering condition (+1 side; the -1 side is symmetric since A = -A): an integer m leaves the class a
UNcovered at p iff gcd(m, r) divides a-1.  Clause of (p,a): {q^(v_q(a-1)+1) : q | r, v_q(a-1) < v_q(r)}.
Prints: singleton powers and digits of their lcm at several cutoffs; and, for the owner's 298-digit
index in notes/data/pr92_order_and_selective_cover_50000_magma.txt, the primes it fails to cover.
"""
import gzip, re, sys
from math import gcd, lcm, log
def factor(n):
    f = {}; d = 2
    while d * d <= n:
        while n % d == 0: f[d] = f.get(d, 0) + 1; n //= d
        d += 1 if d == 2 else 2
    if n > 1: f[n] = f.get(n, 0) + 1
    return f
rows = []
for l in gzip.open('notes/data/pr92_accessible_classes_1e6.txt.gz', 'rt'):
    t = l.split(None, 3)
    rows.append((int(t[1]), int(t[2]), [int(x) for x in t[3].strip()[1:-1].split(',')]))
rows.sort(key=lambda x: x[1])
txt = open('notes/data/pr92_order_and_selective_cover_50000_magma.txt').read().split('\n')
i = [k for k, l in enumerate(txt) if l.startswith('Optimized index:')][0]
digs = ''
for l in txt[i + 1:]:
    if l.strip() and re.fullmatch(r'[0-9 \\]*', l.strip()): digs += re.sub(r'[^0-9]', '', l)
    else: break
M = int(digs)
print('owner index digits', len(str(M)))
sing = {}; unc = []
for r, p, A in rows:
    fr = factor(r); bad = False
    for a in A:
        c = (a - 1) % r; cl = []
        for q, e in fr.items():
            v = 0; cc = c
            while cc % q == 0 and v < e: cc //= q; v += 1
            if v < e: cl.append(q ** (v + 1))
        if len(cl) == 1: sing.setdefault(cl[0], p)
        if c % gcd(M, r) == 0: bad = True
    if bad: unc.append(p)
print('owner index leaves uncovered: %d primes <= 50000, %d primes in (5e4, 1e6]; first %s' %
      (sum(1 for p in unc if p <= 50000), sum(1 for p in unc if p > 50000), [p for p in unc if p > 50000][:5]))
for Y in [50000, 100000, 200000, 300000, 500000, 700000, 1000000]:
    S = [s for s, p in sing.items() if p <= Y]
    m = 1
    for s in S: m = lcm(m, s)
    print('Y=%d accessible=%d singleton_powers=%d digits(lcm)=%d logM*logY/Y=%.3f' %
          (Y, sum(1 for r, p, A in rows if p <= Y), len(S), len(str(m)), log(m) * log(Y) / Y))
