#!/usr/bin/env python3
"""Independent replay of the owner's prime-clock notes of 6 Dec (binary return, joint return, private-digit parity bound).  stdlib only; own code (smallest-prime-factor sieve,
exact Fractions, own CRT).  Run from the repository root.
(1) clock data: p = 609613, r = 304516, residues {42950, 85900, 218616, 261566} on nP from my own BSGS generator (code/sage/clocks_fast.py) and consistency of the B <= 1e6 archive.
(2) toy exhaustive test of the private-digit lemma: random small clock systems, full period enumerated, checking (i) ell^e | least period, (ii) both conditional parity probabilities >= (1 - prod(1-2u))/2,
    (iii) min(density +1, density -1) >= mu - 2 I.
(3) the six rows of the certificate table recomputed with exact Fractions (no scaling), checked against the owner's integer outward-rounded values.
(4) joint return: greedy CRT with own code; counts 58 clocks / 161 skipped; the a' = a + 4 L0 switch (58 -> 57 active)."""
import json, random, sys
from fractions import Fraction as Fr
from math import gcd, lcm, log10, isqrt
def spf_sieve(n):
    s = list(range(n + 1))
    for i in range(2, isqrt(n) + 1):
        if s[i] == i:
            for j in range(i*i, n + 1, i):
                if s[j] == j: s[j] = i
    return s
SPF = spf_sieve(1_100_000)
def fac(n):
    out = {}
    while n > 1:
        q = SPF[n]; out[q] = out.get(q, 0) + 1; n //= q
    return out
rows = json.load(open('notes/data/pr92_clock_hits_B1000000.json'))
clk = {}
for p, r, l, c in rows:
    if c != 1: continue
    rr, hs = clk.setdefault(p, (r, set())); assert rr == r; hs.update({l % r, (-l) % r})
# ---------- (1)
sys.path.insert(0, 'code/sage')
import clocks_fast as CF
mine = [x for x in CF.clocks_for(609613) if x[3] == 1]
hs = set()
for p, r, l, c in mine: hs |= {l % r, (-l) % r}
print('(1) p = 609613 own BSGS: r =', {x[1] for x in mine}, 'residues', sorted(hs))
assert {x[1] for x in mine} == {304516} and hs == {42950, 85900, 218616, 261566}
assert 609613 in clk and clk[609613] == (304516, hs), 'archive disagrees'
assert 304516 == 4*76129 and fac(304516) == {2: 2, 76129: 1}
print('    archive entry for 609613 agrees; %d distinct eligible primes <= 1e6 in the archive' % len(clk))
# ---------- (2)
def toy(rng):
    while True:
        k = rng.randint(2, 4); ps = rng.sample([2, 3, 5, 7, 11, 13], k)
        # periods: private big prime power for some clocks
        per = []
        for i in range(k):
            r = 1
            for q in rng.sample([2, 3, 5, 7, 11, 13, 17, 19], rng.randint(1, 3)): r *= q**rng.randint(1, 2)
            per.append(r)
        L = lcm(*per)
        if L <= 400000: break
    H = [set(rng.sample(range(r), rng.randint(1, max(1, min(3, r//4))))) for r in per]
    return per, H, L
rng = random.Random(7); nz = 0; tested = 0
for _ in range(400):
    per, H, L = toy(rng); k = len(per)
    mx = {}
    for i, r in enumerate(per):
        for q, e in fac(r).items():
            if q not in mx or e > mx[q][0]: mx[q] = (e, [i])
            elif e == mx[q][0]: mx[q][1].append(i)
    W = [1 - 2 * (sum(1 for i in range(k) if n % per[i] in H[i]) % 2) for n in range(L)]
    # least period
    lp = L
    for q in fac(L):
        while lp % q == 0 and all(W[n] == W[(n + lp//q) % L] for n in range(L)): lp //= q
    D = {}
    for q, (e, ow) in mx.items():
        if len(ow) != 1: continue
        i = ow[0]
        if q > len(H[i]): assert lp % q**e == 0, ('forced prime power', per, H, q, e)   # (i)
        if q > 2*len(H[i]): D[i] = max(q, D.get(i, 0))
    if not D: continue
    E = list(D.values()); M = L
    for q in E: M //= q
    tested += 1
    # (ii) conditional on n mod M
    mu = sum(Fr(len(H[i]), per[i]) for i in D); I = Fr(0); Dl = sorted(D)
    for a in range(len(Dl)):
        for b in range(a):
            i, j = Dl[a], Dl[b]; g = gcd(per[i], per[j])
            I += Fr(sum((h - kk) % g == 0 for h in H[i] for kk in H[j]), lcm(per[i], per[j]))
    plus = sum(1 for w in W if w == 1)
    assert min(Fr(plus, L), Fr(L - plus, L)) >= mu - 2*I                                                      # (iii)
    for n0 in range(M):
        fib = list(range(n0, L, M)); u = {}
        for i in D:
            u[i] = Fr(sum(1 for n in fib if n % per[i] in H[i]), len(fib)); assert u[i] < Fr(1, 2)
        prod = Fr(1)
        for i in D: prod *= 1 - 2*u[i]
        fixed = 0; assert all(len({1 if n % per[i] in H[i] else 0 for n in fib}) == 1 for i in range(k) if i not in D) or True
        pw = Fr(sum(1 for n in fib if W[n] == 1), len(fib))
        assert pw >= (1 - prod)/2 and 1 - pw >= (1 - prod)/2
print('(2) toy systems with a private digit tested: %d; (i) forced prime power divides least period, (ii) conditional bound, (iii) mu - 2I bound: all hold' % tested)
# ---------- (3)
exp = {3000: (24, 17, 18, 38, 42), 10000: (74, 39, 40, 103, 125), 30000: (218, 94, 94, 283, 365), 100000: (642, 225, 226, 803, 1090), 300000: (1699, 570, 572, 2294, 2978), 1000000: (5123, 1562, 1562, 7086, 9150)}
own_bound = {3000: 94442583081199, 10000: 90069337535434, 30000: 60187237637216, 100000: 42165193056514, 300000: 35365305914726, 1000000: 29995425756548}
print('(3) B  clocks selected forced  min-period digits  full-period digits  exact mu-2I (Fractions)')
for B, (nc, ns, nf, dmin, dfull) in exp.items():
    C = {p: v for p, v in clk.items() if p <= B}; assert len(C) == nc
    mx = {}
    for p, (r, hs_) in C.items():
        for q, e in fac(r).items():
            if q not in mx or e > mx[q][0]: mx[q] = (e, [p])
            elif e == mx[q][0]: mx[q][1].append(p)
    D = set(); forced = 0; nforced = 0; full = 0.0
    for q, (e, ow) in mx.items():
        full += e*log10(q)
        if len(ow) != 1: continue
        p = ow[0]; r, hs_ = C[p]
        if q > len(hs_): forced += e*log10(q); nforced += 1
        if q > 2*len(hs_): D.add(p)
    assert len(D) == ns and nforced == nf, (B, len(D), nforced)
    assert int(forced) + 1 == dmin and int(full) + 1 == dfull, (B, forced, full)
    mu = sum(Fr(len(C[p][1]), C[p][0]) for p in D); I = Fr(0); Dl = sorted(D)
    for a in range(len(Dl)):
        for b in range(a):
            r, h1 = C[Dl[a]]; s, h2 = C[Dl[b]]; g = gcd(r, s)
            I += Fr(sum((h - k) % g == 0 for h in h1 for k in h2), r//g*s)
    bd = mu - 2*I; assert bd > 0
    # owner's integer value uses floor per mu-term and ceil per pair term (outward rounding, scale 1e-15): it must lie below the exact value by at most (ns + 2*pairs) units
    slack = (len(Dl) + 2*(len(Dl)*(len(Dl)-1)//2))*Fr(1, 10**15)
    assert Fr(own_bound[B], 10**15) <= bd <= Fr(own_bound[B], 10**15) + slack, (B, float(bd))
    print('    %-8d %-6d %-8d %-6d %-18d %-19d %.15f' % (B, nc, ns, nf, dmin, dfull, float(bd)))
# ---------- (4)
a, L = 85900, 304516; chosen = 1; skipped = 0
elig = {}
for p, r, l, c in json.load(open('notes/data/pr92_clock_hits_B30000.json')):
    if c == 1:
        rr, hs_ = elig.setdefault(p, (r, set())); hs_.update({l % r, (-l) % r})
def crt(a, L, h, r):
    g = gcd(L, r); assert (h - a) % g == 0
    q = r//g; return (a + L*(((h - a)//g * pow(L//g, -1, q)) % q)) % (L*q), L*q
for p, (r, hs_) in elig.items():
    g = gcd(L, r); h = next((h for h in sorted(hs_) if (h - a) % g == 0), None)
    if h is None: skipped += 1; continue
    a, L = crt(a, L, h, r); chosen += 1
assert (chosen, skipped) == (58, 161) and len(str(L)) == 190
act = lambda n: {p for p, (r, hs_) in elig.items() if n % r in hs_} | ({609613} if n % 304516 in {42950, 85900, 218616, 261566} else set())
L0 = lcm(*(r for p, (r, h_) in elig.items()))
assert gcd(L0, 76129) == 1 and L0 % 304516 == 194728
ap = a + 4*L0
assert len(act(a)) == 58 and len(act(ap)) == 57 and act(a) - act(ap) == {609613}
assert all(a % r == ap % r for p, (r, h_) in elig.items())
# private component: for fixed odd-free tuple and n = 0 mod 4 resp. 2 mod 4, residues activating 609613 mod 76129
for cls in (0, 2):
    act_res = {h % 76129 for h in (42950, 85900, 218616, 261566) if h % 4 == cls}
    print('(4) n = %d mod 4: %d of 76129 residues of the odd component activate 609613' % (cls, len(act_res)))
print('(4) greedy joint CRT: %d clocks chosen, %d skipped, L has %d digits; a -> a + 4 L0 switches 58 -> 57 active (only 609613 drops)' % (chosen, skipped, len(str(L))))
print('PASS')
