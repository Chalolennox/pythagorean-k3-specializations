#!/usr/bin/env python3
"""Brute-force check of the local lemma behind the prime-side decomposition.

For J: y^2 = x^3 - 2x^2 + 2x over F_p (p odd), every odd prime q != p, and
(a sample of) ordered pairs (P, U) in G = J(F_p), compute
   Theta_xi = #{D in G : qD = uP+vU} - 1   for each direction xi=(u:v) in P^1(F_q),
   Theta_00 = |G[q]| - 1,
   F_q      = Theta_00/(q^2 (q-1)) + q^-2 * sum_xi Theta_xi,
and compare with the closed forms of Lemma 1 / Lemma 2 in
notes/KUMMER_PRIME_SIDE_DECOMPOSITION_PROOFS_2026-12-03.md.
Only the group structure matters; (P,U) are arbitrary pairs, not the eligible U.
Pure Python, no packages.  Usage: python3 pr92_prime_side_lemma_check.py [pmax] [seed]
"""
import sys, random
from fractions import Fraction

def points(p):
    pts = [None]
    sq = {}
    for y in range(p):
        sq.setdefault(y * y % p, []).append(y)
    for x in range(p):
        r = (x**3 - 2 * x * x + 2 * x) % p
        for y in sq.get(r, []):
            pts.append((x, y))
    return pts

def add(P, Q, p):
    if P is None: return Q
    if Q is None: return P
    x1, y1 = P; x2, y2 = Q
    if x1 == x2 and (y1 + y2) % p == 0: return None
    if P == Q:
        lam = (3 * x1 * x1 - 4 * x1 + 2) * pow(2 * y1, -1, p) % p
    else:
        lam = (y2 - y1) * pow(x2 - x1, -1, p) % p
    x3 = (lam * lam + 2 - x1 - x2) % p
    y3 = (lam * (x1 - x3) - y1) % p
    return (x3, y3)

def primes(n):
    s = [True] * (n + 1); s[0] = s[1] = False
    for i in range(2, int(n**.5) + 1):
        if s[i]:
            for j in range(i * i, n + 1, i): s[j] = False
    return [i for i in range(n + 1) if s[i]]

def main():
    pmax = int(sys.argv[1]) if len(sys.argv) > 1 else 200
    random.seed(int(sys.argv[2]) if len(sys.argv) > 2 else 1)
    stats = {}
    bad = 0
    for p in primes(pmax):
        if p < 3: continue
        G = points(p); N = len(G)
        idx = {P: i for i, P in enumerate(G)}
        T = [[idx[add(G[i], G[j], p)] for j in range(N)] for i in range(N)]
        def mul(n, i):
            r = 0; b = i
            while n:
                if n & 1: r = T[r][b]
                b = T[b][b]; n >>= 1
            return r
        for q in [3, 5, 7, 11]:
            if q == p: continue
            qmap = [mul(q, i) for i in range(N)]
            pre = {}
            for i in range(N): pre[qmap[i]] = pre.get(qmap[i], 0) + 1
            qG = set(qmap)
            G_q = pre.get(0, 0)            # |G[q]|
            pairs = [(random.randrange(N), random.randrange(N)) for _ in range(300)]
            pairs += [(0, 0)] + [(random.randrange(N), 0) for _ in range(20)]
            dirs = [(1, v) for v in range(q)] + [(0, 1)]
            for (a, b) in pairs:
                # subgroup <P,U>
                H = {0}; fr = [0]
                while fr:
                    nf = []
                    for h in fr:
                        for g in (a, b):
                            k = T[h][g]
                            if k not in H: H.add(k); nf.append(k)
                    fr = nf
                index = N // len(H)
                th = []
                for (u, v) in dirs:
                    R = T[mul(u, a)][mul(v, b)]
                    th.append(pre.get(R, 0) - 1)
                th00 = G_q - 1
                Fq = Fraction(th00, q * q * (q - 1)) + Fraction(sum(th), q * q)
                # closed forms
                if N % q != 0:
                    stratum = 'coprime'; exp_th = [0] * (q + 1); expF = 0
                elif G_q == q:
                    # cyclic q-part; phi=0 iff all of P,U in qG
                    phi0 = (a in qG) and (b in qG)
                    stratum = 'cyc_phi0' if phi0 else 'cyc_phi1'
                    if phi0: exp_th = [q - 1] * (q + 1); expF = 1
                    else:
                        # exactly one kernel direction
                        exp_th = None; expF = 0
                else:
                    assert G_q == q * q
                    rk = sum(1 for g in (a, b) if g not in qG)  # upper bound; compute true rank below
                    # true rank of phi: G/qG ~ (Z/q)^2; rank = dim of image of <P,U> in G/qG
                    # = number of q-fold-independent: use kernel count of directions
                    kernel_dirs = sum(1 for t in th if t == q * q - 1)
                    # kernel dirs: rank2 -> 0, rank1 -> 1, rank0 -> q+1
                    stratum = 'rank2_kdirs%d' % kernel_dirs
                    exp_th = None
                    expF = {0: 0, 1: 1, q + 1: q + 1}[kernel_dirs]
                ok = True
                if stratum in ('coprime', 'cyc_phi0'):
                    ok = (th == exp_th)
                elif stratum == 'cyc_phi1':
                    ok = (sorted(th) == sorted([q - 1] + [-1] * q))
                else:
                    kd = int(stratum.split('kdirs')[1])
                    ok = sorted(th) == sorted([q * q - 1] * kd + [-1] * (q + 1 - kd))
                ok = ok and (Fq == expF)
                # majorant property and equality
                qdiv = (index % q == 0)
                ok = ok and (Fq >= (1 if qdiv else 0))
                if stratum != 'rank2_kdirs%d' % (q + 1):
                    ok = ok and (Fq == (1 if qdiv else 0))
                if stratum.startswith('rank2'):
                    kd = int(stratum.split('kdirs')[1])
                    # rank phi = 2,1,0 <-> index coprime to q iff kd == 0
                    ok = ok and ((kd == 0) == (not qdiv))
                if stratum in ('cyc_phi0', 'cyc_phi1'):
                    ok = ok and ((stratum == 'cyc_phi0') == qdiv)
                key = stratum if not stratum.startswith('rank2') else 'rank2'
                stats[key] = stats.get(key, 0) + 1
                if not ok:
                    bad += 1
                    print('FAIL', p, q, a, b, stratum, th, Fq)
    print('strata tested:', stats)
    print('failures:', bad)

main()
