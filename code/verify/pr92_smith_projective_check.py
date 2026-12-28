"""Exact finite checks for Addendum 28 (review of notes/KUMMER_TWO_PRIMARY_EXTREME_TAIL_2026-11-28.md).

1. Smith law for a uniform 2x3 matrix over Z_2, read off from all matrices mod 8:
   Pr(u=0)=63/64, Pr(w>=k | u=0)=4/(3 4^k) (k=1,2,3), independence of w and u (u=0 vs u>=1).
2. Projective annihilators: for N mod t=2^k with a unit entry (u=0) the number of
   projective primitive covectors lam mod t with lam N = 0 equals 1 if all 2x2 minors vanish
   mod t (w>=k) and 0 otherwise; number of projective primitive covectors mod t is 3t/2.
3. Lift multiplicity: for M = s N (mod st) the number of projective primitive covectors mod st
   killing M equals s times the number mod t killing N (s=2,4; t=2,4).
4. Moment formula E 2^(sigma(2u+w)) = (21/32)/((1-2^(sigma-3))(1-2^(sigma-2))) against the series.
No Galois-image or prime-tail certification.
"""
from fractions import Fraction as F
from itertools import product
from math import gcd

def prim_proj(m):
    """projective primitive covectors mod m: representatives of primitive (x,y) up to units."""
    units = [u for u in range(1, m) if gcd(u, m) == 1] or [1]
    seen, reps = set(), []
    for x, y in product(range(m), repeat=2):
        if gcd(gcd(x, y), m) != 1 or (x, y) in seen:
            continue
        reps.append((x, y))
        for u in units:
            seen.add((u * x % m, u * y % m))
    return reps

def minors(N):
    (a, b, c), (d, e, f) = N
    return (a * e - b * d, a * f - c * d, b * f - c * e)

def ann(lams, N, m):
    return sum(1 for (x, y) in lams
               if all((x * N[0][j] + y * N[1][j]) % m == 0 for j in range(3)))

def part1(n=3):
    m = 2 ** n
    tot = 0; u0 = 0; cnt = {k: 0 for k in (1, 2, 3)}; u0w = 0; u1 = 0; u1w1 = 0; u1e = 0
    for ent in product(range(m), repeat=6):
        N = ((ent[0], ent[1], ent[2]), (ent[3], ent[4], ent[5]))
        tot += 1
        unit = any(e % 2 for e in ent)
        mi = minors(N)
        if unit:
            u0 += 1
            for k in (1, 2, 3):
                if all(x % (2 ** k) == 0 for x in mi):
                    cnt[k] += 1
        else:
            u1 += 1
            # u>=1: w measured on N/2 mod 4 ; w>=1 iff all minors of N/2 even
            Nh = tuple(tuple(e // 2 for e in row) for row in N)
            if any(e % 2 for row in Nh for e in row):      # exactly u=1
                u1e += 1
                if all(x % 2 == 0 for x in minors(Nh)):
                    u1w1 += 1
    assert F(u0, tot) == F(63, 64), (u0, tot)
    for k in (1, 2, 3):
        assert F(cnt[k], u0) == F(4, 3 * 4 ** k), (k, cnt[k], u0)
    # independence at one level: Pr(w>=1 | u>=1) = 1/3 here as 1/3 of the u=0 case is not 4/(3*4)
    # (the pair of entries of N/2 is mod 4, so only w>=1 is read: expected 4/(3*4)=1/3)
    assert F(u1e, tot) == F(63, 64 * 64) and F(u1w1, u1e) == F(1, 3), (u1w1, u1e)
    print("part1 ok: Pr(u=0)=63/64, Pr(w>=k|u=0)=4/(3*4^k), Pr(u=1)=63/64^2, Pr(w>=1|u=1)=1/3", flush=True)

def part2(n=3):
    for k in range(1, n + 1):
        t = 2 ** k
        lams = prim_proj(t)
        assert len(lams) == 3 * t // 2, (t, len(lams))
        for ent in product(range(t), repeat=6):
            if not any(e % 2 for e in ent):
                continue
            N = ((ent[0], ent[1], ent[2]), (ent[3], ent[4], ent[5]))
            full = all(x % t == 0 for x in minors(N))
            assert ann(lams, N, t) == (1 if full else 0), (t, N)
    print("part2 ok: unique projective annihilator iff w>=k; proj count 3t/2", flush=True)

def part3():
    for s, t in ((2, 2), (2, 4), (4, 2)):
        st = s * t
        L1, L2 = prim_proj(t), prim_proj(st)
        for ent in product(range(t), repeat=6):
            N = ((ent[0], ent[1], ent[2]), (ent[3], ent[4], ent[5]))
            M = tuple(tuple(s * e for e in row) for row in N)
            assert ann(L2, M, st) == s * ann(L1, N, t), (s, t, N)
    print("part3 ok: s projective lifts per annihilator mod t", flush=True)

def part4():
    for sig in (0.5, 1.0, 1.5, 1.75):
        a = sum((63 / 64) * 2.0 ** ((2 * sig - 6) * i) for i in range(400))
        b = 2 / 3 + sum(2.0 ** ((sig - 2) * k) for k in range(1, 400))
        closed = (21 / 32) / ((1 - 2.0 ** (sig - 3)) * (1 - 2.0 ** (sig - 2)))
        assert abs(a * b - closed) < 1e-9 * max(1, closed), (sig, a * b, closed)
    print("part4 ok: moment formula", flush=True)

if __name__ == "__main__":
    part1(); part2(); part3(); part4(); print("PASS")
