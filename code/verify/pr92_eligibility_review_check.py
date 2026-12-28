#!/usr/bin/env python3
"""Addendum 25: checks accompanying the review of notes/KUMMER_TWO_PRIMARY_WEIGHTED_CONSTANT_2026-11-28.md.
(1) Witness p = 136057: the identity 2x * 81 * f(x') + 6 t^2 s^2 = 0 (s = t^4 - 29 t^2 - 26, x' = 2 - x the PARTNER; with the point's own f(x) it fails, which is why
    code/verify/pr92_eligibility_independence.py stops at its assertion), the eligibility symbols chi(g), g = 2t(1-t^2), and chi(x-1-i).
(2) Over the first N K-split primes p = 1 mod 8 of the scan: F_2-rank of the six chi(g_j) alone and jointly with chi(c_j), c_j = x_j-1-i, j = pair representatives.
Usage: python3 -I pr92_eligibility_review_check.py REPO_ROOT [N]"""
import sys, os, gzip, random
root = sys.argv[1]; N = int(sys.argv[2]) if len(sys.argv) > 2 else 4000
sys.path.insert(0, os.path.join(root, "code/verify"))
from pr92_kummer_lattice_scan import roots_of, Hc
def leg(a, p):
    a %= p
    return 0 if a == 0 else (1 if pow(a, (p - 1) // 2, p) == 1 else -1)
def sqrt_any(a, p):
    a %= p
    if p % 4 == 3: return pow(a, (p + 1) // 4, p)
    q, s = p - 1, 0
    while q % 2 == 0: q //= 2; s += 1
    z = 2
    while leg(z, p) != -1: z += 1
    M, c, t, R = s, pow(z, q, p), pow(a, q, p), pow(a, (q + 1) // 2, p)
    while t != 1:
        i, tt = 0, t
        while tt != 1: tt = tt * tt % p; i += 1
        b = pow(c, 1 << (M - i - 1), p); M, c, t, R = i, b * b % p, t * b * b % p, R * b % p
    return R
f = lambda x, p: x * (x * x - 2 * x + 2) % p
p = 136057; i = 8190; assert i * i % p == p - 1
xs = sorted(x for x in range(p) if (x**6 - 6*x**5 - 15*x**4 + 100*x**3 - 189*x**2 + 162*x - 54) % p == 0)
own = partner = 0
for x in xs:
    t = 1 - x; s = t**4 - 29 * t * t - 26
    own += (2 * x * 81 * f(x, p) + 6 * t * t * s * s) % p == 0
    partner += (2 * x * 81 * f(2 - x, p) + 6 * t * t * s * s) % p == 0
print("(1) p=136057: identity with own y^2 holds at %d/6 roots, with the partner's y'^2 at %d/6" % (own, partner))
print("    chi(g) =", [leg(2 * (1 - x) * (1 - (1 - x)**2), p) for x in xs], " chi(x-1-i) =", [leg(x - 1 - i, p) for x in xs], " all f(x) squares:", all(leg(f(x, p), p) == 1 for x in xs))
def rank(vs):
    basis = []
    for v in vs:
        x = int("".join(map(str, v)), 2)
        for b in basis: x = min(x, x ^ b)
        if x: basis.append(x)
    return len(basis)
vecs = []; seen = set()
for line in gzip.open(os.path.join(root, "notes/data/pr92_kummer_lattice_scan.tsv.gz"), "rt"):
    if line.startswith("#"): continue
    q = int(line.split("\t")[0])
    if q in seen: continue
    seen.add(q)
    if len(seen) > N: break
    ii = sqrt_any(q - 1, q); xs = sorted(roots_of(Hc[:], q, random.Random(q))); done = set(); order = []
    for x in xs:
        if x in done: continue
        xp = (2 - x) % q; done |= {x, xp}; order += [x, xp]
    gb = [0 if leg(2 * (1 - x) * (1 - (1 - x)**2), q) == 1 else 1 for x in order]
    cb = [0 if leg(x - 1 - ii, q) == 1 else 1 for x in order[0::2]]
    vecs.append(gb + cb)
print("(2) %d K-split primes p = 1 mod 8: rank of (chi g_1..g_6) = %d; rank of (chi g_1..g_6 | chi c_1..c_3) = %d; sum_j chi(g_j) = 0 always: %s" % (len(vecs), rank([v[:6] for v in vecs]), rank(vecs), all(sum(v[:6]) % 2 == 0 for v in vecs)))
print("    expected: g_j = g_j' for partners and sum = 0 gives rank 2; c has rank 3 here (sum c_i = chi(1+i) is not 0 at every sampled prime); independence of g from c: 2 + 3 = 5")
