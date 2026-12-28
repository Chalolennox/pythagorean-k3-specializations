#!/usr/bin/env python3
"""Addendum 26: python replay of the finite-group part of notes/KUMMER_ADELIC_ODD_2026-11-28.md (no Magma needed).
(1) G (owner's generators): |G| = 1536, |[G,G]| = 384, number of normal subgroups 20.
(2) L = SL2(Z/9) acting on (Z/9)^2: |L| = 648, |[L,L]| = 216, 6 normal subgroups; -I central of order 2.
(3) Obstruction: there is no pair N <= M of normal subgroups of G with |M/N| = 24 and M/N isomorphic to SL2(F_3)
    (identified by its element-order profile {1:1, 2:1, 3:8, 4:6, 6:8}, which no other group of order 24 has: checked against the profile of the SL2(Z/9)-quotient L/Gamma(3)).
Usage: python3 -I pr92_adelic_odd_review_check.py REPO_ROOT"""
import sys, os, re, itertools
root = sys.argv[1]
txt = open(os.path.join(root, "notes/data/pr92_signed_galois_output.txt")).read()
gtxt = txt.split("Generators:")[1].split("}")[0]
def parse(s):
    p = list(range(13))
    for cyc in re.findall(r"\(([^)]*)\)", s):
        c = [int(v) for v in cyc.split(",")]
        for i in range(len(c)): p[c[i]] = c[(i + 1) % len(c)]
    return tuple(p)
def closure(gens, mul, e):
    S = {e}; fr = [e]
    while fr:
        n = []
        for g in fr:
            for s in gens:
                h = mul(s, g)
                if h not in S: S.add(h); n.append(h)
        fr = n
    return S
def normal_subgroups(G, mul, inv, e):
    G = list(G)
    def ncl(x):
        gens = {mul(mul(g, x), inv(g)) for g in G}
        return frozenset(closure(list(gens), mul, e))
    base = {ncl(x) for x in G}
    allN = set(base)
    changed = True
    while changed:
        changed = False
        for a in list(allN):
            for b in base:
                j = frozenset(closure(list(a | b), mul, e))
                if j not in allN: allN.add(j); changed = True
    return allN
def derived(G, mul, inv, e):
    comms = {mul(mul(a, b), mul(inv(a), inv(b))) for a in G for b in G}
    return closure(list(comms), mul, e)
def order(x, mul, e):
    k, y = 1, x
    while y != e: y = mul(x, y); k += 1
    return k
# (1) G
mulG = lambda a, b: tuple(a[b[i]] for i in range(13))
invG = lambda a: tuple(sorted(range(13), key=lambda i: a[i]))
eG = tuple(range(13))
gens = [parse(s) for s in re.findall(r"(?:\([^)]*\))+", gtxt)]
G = closure(gens, mulG, eG)
NG = normal_subgroups(G, mulG, invG, eG)
print("(1) |G| = %d, |derived| = %d, normal subgroups: %d" % (len(G), len(derived(G, mulG, invG, eG)), len(NG)))
# (2) L = SL2(Z/9) as 2x2 matrices mod 9
R = 9
mulL = lambda A, B: ((A[0]*B[0] + A[1]*B[2]) % R, (A[0]*B[1] + A[1]*B[3]) % R, (A[2]*B[0] + A[3]*B[2]) % R, (A[2]*B[1] + A[3]*B[3]) % R)
invL = lambda A: (A[3] % R, (-A[1]) % R, (-A[2]) % R, A[0] % R)
eL = (1, 0, 0, 1)
L = closure([(1, 1, 0, 1), (1, 0, 1, 1)], mulL, eL)
NL = normal_subgroups(L, mulL, invL, eL)
z = (8, 0, 0, 8)
print("(2) |SL2(Z/9)| = %d, |derived| = %d, normal subgroups: %d, -I central of order %d" % (len(L), len(derived(L, mulL, invL, eL)), len(NL), order(z, mulL, eL)))
# profile of SL2(F_3) = L / Gamma(3)
G3 = frozenset(A for A in L if A[0] % 3 == 1 and A[1] % 3 == 0 and A[2] % 3 == 0 and A[3] % 3 == 1)
def quotient_profile(Gall, N, mul, e):
    prof = {}
    for g in Gall:
        k, y = 1, g
        while y not in N: y = mul(g, y); k += 1
        prof[k] = prof.get(k, 0) + 1
    cos = len(N)
    return {k: v // cos for k, v in sorted(prof.items())}
sl23 = quotient_profile(L, G3, mulL, eL)
print("    |Gamma(3)| = %d, profile of L/Gamma(3) = %s" % (len(G3), sl23))
src = [N for N in NL if z not in N and 1536 % (len(L) // len(N)) == 0]
print("    normal N of SL2(Z/9) with -I not in N and |L/N| dividing 1536: %d (orders of L/N: %s)" % (len(src), sorted(len(L) // len(N) for N in src)))
# (3) obstruction
def subgroup_prof(M, N):
    # element-order profile of M/N, counting cosets: count elements of M by order modulo N, divide by |N|
    return quotient_profile(M, N, mulG, eG)
pairs = 0; matches = 0
for N in NG:
    for M in NG:
        if N < M and len(M) == 24 * len(N):
            pairs += 1
            if subgroup_prof(M, N) == sl23: matches += 1
print("(3) pairs N < M of normal subgroups of G with |M/N| = 24: %d; of these with the element-order profile of SL2(F_3): %d" % (pairs, matches))
print("    (the owner's Magma count: 13 target quotients, 12 candidate normal subgroups of order 24, 0 isomorphic to SL2(F_3))")
