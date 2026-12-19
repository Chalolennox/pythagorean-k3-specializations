#!/usr/bin/env python3
"""Observed finite 17-primary lag reversal across the entire gap-one progression.

Uses the existing BSGS scanner and Kummer checks. Standard Python and g++.
Measured wall time 19.2 s (full scan and exact optimization).
Run from repo root:
  python code/verify/pr93_horizontal_primary_phase_lag.py
The scan is finite (p<=999983), not a full-root-number certificate.
"""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from math import gcd
from pathlib import Path
from tempfile import TemporaryDirectory

from pr93_horizontal_square_lift_tail import scan, xy, f, euler

Y = 999983
q = 17
M = 510
CELLS = tuple(range(5, M, 10))


def primary_power(r):
    a = 1
    while r % (q*a) == 0:
        a *= q
    return a


def local_displacement(r, a):
    # L == 0 mod prime-to-17 part of r, L == a mod 17-primary part.
    qpart = primary_power(r)
    s = r // qpart
    return s*((a*pow(s, -1, qpart)) % qpart)


def edge_hits(H, r):
    return H ^ {(h-1) % r for h in H}


def phase_lag(split, correction):
    assert len(split) == 11918 and len(correction) == 12088
    assert len({p for p,r,h,c in split}) == 3831
    assert len({p for p,r,h,c in correction}) == 5159
    assert all((t**6-30*t**4-24*t*t-1) % q for t in range(q))

    by = defaultdict(set)
    for p,r,h,c in split:
        assert euler(69,p) == 1 and f(h,p,1) == 0
        assert 0 < h < r
        if r % q == 0:
            by[p,r].add(h)
    assert all(len(H) <= 12 for H in by.values())
    assert by[547,51] == {10,41}
    assert {(r,h,c) for p,r,h,c in split if p == 547} == {
        (51,10,1),(51,41,1)}
    assert all(p != 547 for p,r,h,c in correction)
    seed = edge_hits(by.pop((547,51)),51)
    assert seed == {9,10,40,41}
    groups = defaultdict(list)
    for (p,r),H in by.items():
        groups[primary_power(r)].append((r,edge_hits(H,r)))

    # Full regular positive-even-valuation duties for fixed primary correction
    # primes, with both edge endpoints included by a union bound.
    d = {z: Q(0) for z in CELLS}
    for p,r,h,b in correction:
        assert p != q and euler(69,p) == b and f(h,p,1) == 0
        assert xy(r,p,3)[1] % (p*p) == 0 and xy(r,p,3)[1] != 0
        x,v = xy(h,p,1)
        t = (1-x*pow(v,-1,p)) % p
        assert b*euler(2*t*(1-t*t),p) == -1
        if r % q:
            continue
        g = gcd(M,r)
        for j in (0,1):
            for z in CELLS:
                if (z+j-h) % g == 0:
                    d[z] += Q(g,r*(p+1))

    assert max(groups) == q**3
    assert max(primary_power(r) for p,r,h,b in correction) == q**3
    print("seed negative cells", [z for z in CELLS if z%51 in seed])
    print("other raw primary primes by q-power",
          [(a,len(rows)) for a,rows in sorted(groups.items())])

    @lru_cache(None)
    def phase(a):
        l = 30*((a*pow(30,-1,q)) % q)
        C = tuple(z for z in CELLS
                  if (z%51 in seed) != ((z+l)%51 in seed))
        ce = sum((d[z]+d[(z+l)%M] for z in C),Q(0))
        return l,C,ce

    @lru_cache(None)
    def raw_cost(qpart,a):
        _,C,_ = phase(a%q)
        total = Q(0)
        for r,E in groups[qpart]:
            L = local_displacement(r,a)
            delta = E ^ {(h-L)%r for h in E}
            g = gcd(M,r)
            hist = Counter(h%g for h in delta)
            total += Q(g*sum(hist[z%g] for z in C),r)
        return total

    def score(a):
        l,C,ce = phase(a%q)
        re = sum((raw_cost(k,a%k) for k in groups),Q(0))
        return (Q(len(C))-re-ce)/len(CELLS), l, C, re, ce

    # Exhaustive exact optimization of this lower bound, not the true
    # frequency and not a search for a globally smallest lag.
    a = max((a for a in range(1,max(groups)) if a%q),
            key=lambda a: (score(a)[0],-a))
    bound,l,C,re,ce = score(a)
    print("primary residue", a, "mod", max(groups), "lag mod510", l)
    print("reversal start cells",list(C))
    print("raw interference summed across cells",float(re))
    print("correction interference summed across cells",float(ce))
    print("finite reversal lower on m=5 mod10",float(bound))
    print("finite reversal lower / all starts",float(bound/10))
    print("necessary omitted-negative duty under eventual constancy",
          float(bound/2))
    assert bound > Q(1447004,10**7)
    print("PASS")
    return a,bound


def main():
    with TemporaryDirectory(prefix="pr93_primary_phase_") as td:
        split = scan(Y,Path(td),"split")
        correction = scan(Y,Path(td),"correction")
        phase_lag(split,correction)

if __name__ == "__main__":
    main()
