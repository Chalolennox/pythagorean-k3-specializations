#!/usr/bin/env python3
"""Independent stdlib-only audit of notes/STRUCTURED_CENTRAL_ORDER_TAIL_2026-12-04.md
and notes/ORDER_SIEVE_CENTRAL_TAIL_2026-12-04.md (central orders 3 and 4, polynomial G, CRT density).
No SymPy / GMP.  Usage: python3 pr92_central_order_34_independent.py [section ...]
Sections: poly, resultants, classify, crosscheck, crt, rankin   (default: all)
Everything below is recomputed from the definitions: curve J: y^2=x^3-2x^2+2x, P=(1,1),
D(t)=t^6-30t^4-24t^2-1, eligible target Q: t=1-x(Q) root of D mod p and 2t(1-t^2) a nonzero square.
"""
import sys, gzip, random
from fractions import Fraction
from math import gcd, isqrt, log, lcm
from itertools import combinations

# ---------------------------------------------------------------- integer polynomials (low -> high)
def padd(a, b):
    n = max(len(a), len(b)); return [(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(n)]
def pmul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): r[i + j] += x * y
    return r
def pscale(a, c): return [c * x for x in a]
def ppow(a, n):
    r = [1]
    for _ in range(n): r = pmul(r, a)
    return r
def trim(a):
    a = list(a)
    while len(a) > 1 and a[-1] == 0: a.pop()
    return a
def peval(a, x):
    r = 0
    for c in reversed(a): r = r * x + c
    return r

def det_bareiss(M):
    n = len(M); M = [row[:] for row in M]; sign = 1; prev = 1
    for k in range(n - 1):
        if M[k][k] == 0:
            for i in range(k + 1, n):
                if M[i][k] != 0: M[k], M[i] = M[i], M[k]; sign = -sign; break
            else: return 0
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                M[i][j] = (M[i][j] * M[k][k] - M[i][k] * M[k][j]) // prev
        prev = M[k][k]
    return sign * M[n - 1][n - 1]

def resultant(a, b, deg_a=None, deg_b=None):
    """Sylvester resultant of integer polys a, b (low->high) with formal degrees."""
    m = (len(a) - 1) if deg_a is None else deg_a
    n = (len(b) - 1) if deg_b is None else deg_b
    a = list(a) + [0] * (m + 1 - len(a)); b = list(b) + [0] * (n + 1 - len(b))
    N = m + n; M = []
    for i in range(n): M.append([0] * i + a[::-1] + [0] * (N - m - 1 - i))
    for i in range(m): M.append([0] * i + b[::-1] + [0] * (N - n - 1 - i))
    return det_bareiss(M)

def interpolate(xs, ys):
    """Lagrange interpolation over Q; returns Fraction coefficient list low->high."""
    n = len(xs); res = [Fraction(0)] * n
    for i in range(n):
        num = [Fraction(1)]; den = Fraction(1)
        for j in range(n):
            if j == i: continue
            num = [Fraction(0)] + num if False else pmul_f(num, [Fraction(-xs[j]), Fraction(1)])
            den *= (xs[i] - xs[j])
        for k in range(n): res[k] += ys[i] * num[k] / den
    return res
def pmul_f(a, b):
    r = [Fraction(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): r[i + j] += x * y
    return r

# ---------------------------------------------------------------- claimed data
G_CLAIM = [2916, -29160, 114048, -208700, 264141, -489924, 429402, -142128, -62469, 15780, 8370, 180, 1]  # low->high
H_Z = [-54, 162, -189, 100, -15, -6, 1]           # z^6-6z^5-15z^4+100z^3-189z^2+162z-54
P3 = [-4, 0, 12, -8, 3]                           # 3x^4-8x^3+12x^2-4
P4 = [-16, 32, -40, 0, 20, -8, 2]                 # 2x^6-8x^5+20x^4-40x^2+32x-16
F2 = [0, 2, -2, 1]                                # x(x^2-2x+2)
DT = [-1, 0, -24, 0, -30, 0, 1]                   # t^6-30t^4-24t^2-1

def section_poly():
    print('== poly: G, P3, P4 from definitions')
    # quadratic (x-1)^2 z^2 + (-2x^2+2x-4) z + x^2-4x+4 ; resultant in z with h, as polynomial in x
    xs = list(range(0, 13)); ys = []
    for x0 in xs:
        q = [x0 * x0 - 4 * x0 + 4, -2 * x0 * x0 + 2 * x0 - 4, (x0 - 1) ** 2]
        ys.append(resultant(H_Z, q, 6, 2))
    co = interpolate(xs, ys)
    assert all(c.denominator == 1 for c in co)
    co = [int(c) for c in co]
    # resultant has degree 12 in x? check also with extra points
    for x0 in (13, 14, -3):
        q = [x0 * x0 - 4 * x0 + 4, -2 * x0 * x0 + 2 * x0 - 4, (x0 - 1) ** 2]
        assert resultant(H_Z, q, 6, 2) == peval(co, x0), 'degree > 12?'
    print(' resultant_z(h,quad) =', co, ' (monic? lead', co[-1], ')')
    assert co == G_CLAIM
    print(' G matches claim: PASS')
    # h(1-t) relation to D(t)
    ht = [0]
    for i, c in enumerate(H_Z): ht = padd(ht, pscale(ppow([1, -1], i), c))
    print(' h(1-t) =', trim(ht), '  D(t) =', DT)
    # P3 = psi_3 for a2=-2,a4=2,a6=0: 3x^4+4a2x^3+6a4x^2+12a6x+4a2a6-a4^2
    a2, a4, a6 = -2, 2, 0
    assert [4 * a2 * a6 - a4 * a4, 12 * a6, 6 * a4, 4 * a2, 3] == P3; print(' P3 = psi_3: PASS')
    # P4: x(2V)=(x^2-2)^2/(4f); N = A(A^2-2AB+2B^2) with A=(x^2-2)^2, B=4f should equal c*P4^2
    A = ppow([-2, 0, 1], 2); B = pscale(F2, 4)
    inner = padd(padd(pmul(A, A), pscale(pmul(A, B), -2)), pscale(pmul(B, B), 2))
    N = trim(pmul(A, inner))
    P4sq = pmul(P4, P4)
    ratio = Fraction(N[-1], P4sq[-1])
    assert len(N) == len(P4sq) and all(Fraction(N[i]) == ratio * P4sq[i] for i in range(len(N)))
    print(' P4: prod over 2-torsion u of ((x^2-2)^2-4u f) = %s * P4^2: PASS' % ratio)
    return co

# ---------------------------------------------------------------- finite field arithmetic
def inv(a, p): return pow(a, -1, p)
def add(A, B, p):
    if A is None: return B
    if B is None: return A
    x, y = A; u, v = B
    if x == u:
        if (y + v) % p == 0: return None
        k = (3 * x * x - 4 * x + 2) * inv(2 * y, p) % p
    else: k = (v - y) * inv(u - x, p) % p
    X = (k * k + 2 - x - u) % p
    return X, (k * (x - X) - y) % p
def mul(n, A, p):
    B = None
    while n:
        if n & 1: B = add(B, A, p)
        A = add(A, A, p); n >>= 1
    return B
def neg(A, p): return None if A is None else (A[0], -A[1] % p)
def Dmod(t, p): return (t ** 6 - 30 * t ** 4 - 24 * t * t - 1) % p
def legendre(a, p): return pow(a % p, (p - 1) // 2, p)
def eligible_x(x, p):
    t = (1 - x) % p
    return Dmod(t, p) == 0 and legendre(2 * t * (1 - t * t), p) == 1
def sqrt_mod(a, p):
    a %= p
    if a == 0: return [0]
    if legendre(a, p) != 1: return []
    if p % 4 == 3: r = pow(a, (p + 1) // 4, p)
    else:
        q, s = p - 1, 0
        while q % 2 == 0: q //= 2; s += 1
        z = 2
        while legendre(z, p) != p - 1: z += 1
        m, c, t, r = s, pow(z, q, p), pow(a, q, p), pow(a, (q + 1) // 2, p)
        while t != 1:
            i, tt = 0, t
            while tt != 1: tt = tt * tt % p; i += 1
            b = pow(c, 1 << (m - i - 1), p); m, c = i, b * b % p; t = t * c % p; r = r * b % p
    return sorted({r, p - r})

def is_prime(n):
    if n < 2: return False
    for q in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % q == 0: return n == q
    d, s = n - 1, 0
    while d % 2 == 0: d //= 2; s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):   # deterministic for n < 3.18e23
        x = pow(a, d, n)
        if x in (1, n - 1): continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1: break
        else: return False
    return True
def factor_small(n):
    f = {}; d = 2
    while d * d <= n:
        while n % d == 0: f[d] = f.get(d, 0) + 1; n //= d
        d += 1 if d == 2 else 2
    if n > 1: f[n] = f.get(n, 0) + 1
    return f

# polynomials mod p (low->high lists)
def mtrim(a):
    while a and a[-1] == 0: a.pop()
    return a
def mmod(a, b, p):
    a = a[:]; ib = inv(b[-1], p)
    while len(a) >= len(b):
        c = a[-1] * ib % p; s = len(a) - len(b)
        for i, y in enumerate(b): a[s + i] = (a[s + i] - c * y) % p
        mtrim(a)
    return a
def mmul(a, b, p):
    if not a or not b: return []
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): r[i + j] = (r[i + j] + x * y) % p
    return mtrim(r)
def mgcd(a, b, p):
    a, b = mtrim([c % p for c in a]), mtrim([c % p for c in b])
    while b: a, b = b, mmod(a, b, p)
    if a: ia = inv(a[-1], p); a = [c * ia % p for c in a]
    return a
def mpowmod(base, e, mod, p):
    r = [1]; base = mmod(base, mod, p)
    while e:
        if e & 1: r = mmod(mmul(r, base, p), mod, p)
        base = mmod(mmul(base, base, p), mod, p); e >>= 1
    return r
def linear_roots(f, p):
    """all roots in F_p of f (low->high, nonzero mod p)"""
    f = mgcd(f, [0], p) if False else mtrim([c % p for c in f])
    if len(f) <= 1: return []
    xp = mpowmod([0, 1], p, f, p)
    xp = xp + [0] * (2 - len(xp)); xp[1] = (xp[1] - 1) % p; mtrim(xp)
    g = mgcd(f, xp, p) if xp else f
    return sorted(set(split_roots(g, p)))
def split_roots(g, p):
    if len(g) <= 1: return []
    if len(g) == 2: return [(-g[0]) * inv(g[1], p) % p]
    while True:
        a = random.randrange(p)
        h = mpowmod([a, 1], (p - 1) // 2, g, p)
        h = h + [0] * (1 - len(h)); h[0] = (h[0] - 1) % p; mtrim(h)
        d = mgcd(g, h, p) if h else g
        if 1 < len(d) < len(g):
            q = mdiv(g, d, p)
            return split_roots(d, p) + split_roots(q, p)
def mdiv(a, b, p):
    a = a[:]; ib = inv(b[-1], p); q = [0] * (len(a) - len(b) + 1)
    while len(a) >= len(b):
        c = a[-1] * ib % p; s = len(a) - len(b); q[s] = c
        for i, y in enumerate(b): a[s + i] = (a[s + i] - c * y) % p
        mtrim(a)
        if not a: break
    return q

def section_model():
    print('== modelling check: G(x(Q+-P)) = 0 mod p for every F_p-rational target Q (t root of D, y in F_p)')
    tests = 0
    for p in range(5, 4000):
        if not is_prime(p): continue
        for t in range(p):
            if Dmod(t, p): continue
            x = (1 - t) % p
            for y in sqrt_mod(x * x * x - 2 * x * x + 2 * x, p):
                Q = (x, y)
                for s in (-1, 1):
                    R = add(Q, (1, s % p), p)
                    if R is None: continue
                    assert peval(G_CLAIM, R[0]) % p == 0, (p, t, s)
                    tests += 1
    print('  %d (p,Q,sign) instances, G vanishes in all: PASS' % tests)
    # converse flavour: for primes where D has a root, count roots of G in F_p vs x(Q+-P) values
def section_resultants():
    print('== resultants and complete factorisations')
    out = {}
    for d, H, claim in ((3, P3, {2: 12, 83: 1, 74101: 1, 11895289402564762433: 1}),
                        (4, P4, {2: 30, 7: 3, 71: 1, 409: 1, 1151: 1, 154417: 1, 45023729: 1, 217133753689: 1})):
        R = resultant(G_CLAIM, H)
        prod = 1
        for q, e in claim.items(): prod *= q ** e
        assert abs(R) == prod, 'factorisation does not multiply to |R%d|' % d
        assert all(is_prime(q) for q in claim)
        print(' R%d = %d (%d digits); |R| = prod of claimed prime powers, all factors prime (MR, 12 prime bases 2..37, deterministic below 3.18e23; all factors < 1.2e19): PASS' % (d, R, len(str(abs(R)))))
        out[d] = claim
    # exact order-2 check as well
    R2 = resultant(G_CLAIM, F2); f = factor_small(abs(R2))
    print(' |R2| =', f, ' (owner: 2^12 3^6 18637^2)')
    return out

def point_orbit_order(p):
    P = (1, 1); V = None; r = 0
    while True:
        V = add(V, P, p); r += 1
        if V is None: return r

def hasse_order(p):
    """exact #J(F_p) and ord(P) via BSGS in the Hasse interval, with uniqueness assertion"""
    P = (1, 1); H = isqrt(4 * p) + 1; lo = p + 1 - H; hi = p + 1 + H; B = isqrt(hi - lo) + 1
    bab = {}; V = None
    for j in range(B):
        bab.setdefault(V, []).append(j); V = add(V, P, p)
    step = mul(B, P, p); V = mul(lo, P, p); found = []
    for i in range((hi - lo) // B + 2):
        for j in bab.get(neg(V, p), []):
            n = lo + i * B + j
            if lo <= n <= hi: found.append(n)
        V = add(V, step, p)
    found = sorted(set(found)); assert len(found) == 1, found
    N = found[0]; r = N
    for q in factor_small(N):
        while r % q == 0 and mul(r // q, P, p) is None: r //= q
    assert mul(r, P, p) is None and all(mul(r // q, P, p) is not None for q in factor_small(r))
    return N, r

def section_classify(fact):
    print('== classification of central orders 3 and 4 (recomputed)')
    P = (1, 1); final = {}
    for d, H in ((3, P3), (4, P4)):
        for p in fact[d]:
            if p < 5: continue
            g = mgcd(G_CLAIM, H, p)
            roots = linear_roots(g, p) if len(g) > 1 else []
            print(' d=%d p=%d gcd degree %d, roots mod p: %s' % (d, p, len(g) - 1, roots))
            good = set(); log = []
            for z in roots:
                if z == 0 or legendre(z, p) != 1: log.append((z, 'x not a square (or 0)')); continue
                for y in sqrt_mod(z * (z * z - 2 * z + 2), p):
                    V = (z, y)
                    # exact order d
                    assert mul(d, V, p) is None and all(mul(d // q, V, p) is not None for q in factor_small(d))
                    for s in (-1, 1):
                        Q = add(V, (1, s % p), p)
                        if Q is None: continue
                        t = (1 - Q[0]) % p
                        log.append((z, y, s, 'D=%d' % Dmod(t, p), 'chi=%d' % (1 if legendre(2 * t * (1 - t * t), p) == 1 else -1)))
                        if eligible_x(Q[0], p): good.add(V)
            for l in log: print('    ', l)
            print('    qualifying central points (exact order d, eligible neighbour):', sorted(good))
            if not good: continue
            # which are in <P>, and their classes
            if p < 2 * 10 ** 6: r = point_orbit_order(p); N = None
            else: N, r = hasse_order(p)
            print('    ord(P)=%d%s' % (r, '' if N is None else ' (#J=%d)' % N))
            cls = []
            if r % d == 0:
                for k in range(1, d):
                    if gcd(k, d) != 1: continue
                    a = k * (r // d); V = mul(a, P, p)
                    if V in good: cls.append(a)
                    # consistency: good <=> neighbour eligible
                    nb = eligible_x(add(V, P, p)[0], p) or eligible_x(add(V, neg(P, p), p)[0], p)
                    assert (V in good) == nb
            print('    central classes in <P> with eligible neighbour:', cls)
            if cls: final[(d, p)] = (r, cls)
    print(' FINAL', final)
    assert final == {(3, 83): (39, [13, 26]), (3, 74101): (37248, [12416, 24832])}
    print(' classification equals the owner claim: PASS')

def section_crosscheck():
    print('== independent cross-check against my own order-side data (accessible classes, p <= 1e6, 5123 primes)')
    rows = []
    for l in gzip.open('notes/data/pr92_accessible_classes_1e6.txt.gz', 'rt'):
        t = l.split(None, 3); rows.append((int(t[1]), int(t[2]), [int(x) for x in t[3].strip()[1:-1].split(',')]))
    rows.sort(key=lambda x: x[1])
    tab = {}   # d -> list of (p, r, classes of m)
    for r, p, A in rows:
        S = set(a % r for a in A)
        for k in range(1, r):
            g = gcd(k, r); d = r // g
            if d > 40: continue
            # m = k is a central class of order d
            if ((k - 1) % r in S) or ((k + 1) % r in S):
                tab.setdefault(d, {}).setdefault(p, [r, []])[1].append(k)
    print(' central order d : primes p<=1e6 having an obstructed central class of exact order d  (p:r:#classes)')
    for d in sorted(tab):
        print('  d=%2d: %s' % (d, ', '.join('%d:%d:%d' % (p, v[0], len(v[1])) for p, v in sorted(tab[d].items()))))
    for d in (1, 2, 3, 4):
        print(' d=%d -> primes' % d, sorted(tab.get(d, {})))
    assert sorted(tab.get(1, {})) == [] and sorted(tab.get(2, {})) == [] and sorted(tab.get(4, {})) == []
    assert sorted(tab[3]) == [83, 74101]
    assert tab[3][83][1] == [13, 26] and tab[3][74101][1] == [12416, 24832]
    print(' p<=1e6 data: d=1,2,4 empty, d=3 exactly {83,74101} with the two classes each: PASS')
    return tab

def section_crt():
    print('== exact CRT density replay (orders through 450)')
    data = {39: 83, 51: 547, 84: 149, 92: 197, 163: 307, 338: 631, 356: 757, 385: 9391, 388: 2293, 416: 2549, 417: 9283, 426: 823}
    cl = {}
    for l in gzip.open('notes/data/pr92_accessible_classes_1e6.txt.gz', 'rt'):
        t = l.split(None, 3); cl[int(t[2])] = (int(t[1]), [int(x) for x in t[3].strip()[1:-1].split(',')])
    B = {}
    for r, p in data.items():
        rr, A = cl[p]; assert rr == r, (r, p, rr)
        B[r] = sorted({(a + s) % r for a in A for s in (-1, 1)})
        print('  r=%d p=%d |A|=%d |B|=%d' % (r, p, len(A), len(B[r])))
    orders = sorted(B)
    L = 1
    for a, b in combinations(orders, 2): L = lcm(L, gcd(a, b))
    print('  L =', L)
    g = {r: gcd(r, L) for r in orders}; dd = {r: r // g[r] for r in orders}
    for a, b in combinations(orders, 2): assert gcd(dd[a], dd[b]) == 1
    tot = Fraction(0); best = Fraction(0); nbest = 0; c19 = None
    for c in range(L):
        pr = Fraction(1)
        for r in orders:
            b = sum(1 for a in B[r] if a % g[r] == c % g[r])
            pr *= 1 - Fraction(b, dd[r])
        tot += pr
        if pr > best: best, nbest = pr, 1
        elif pr == best: nbest += 1
        if c == 19: c19 = pr
    delta = tot / L
    print('  delta_450 = %s = %.16f' % (delta, float(delta)))
    print('  max conditional density = %s = %.16f, attained by %d classes; class 19 gives %s' % (best, float(best), nbest, c19))
    assert delta == Fraction(14066286604565175, 24577563816974168)
    assert best == Fraction(119784000, 143169583) and nbest == 96 and c19 == best
    print('  matches owner values: PASS')
    # brute-force validation of the CRT formula on a sub-system with small total lcm
    sub = [39, 51, 84, 92]
    M = 1
    for r in sub: M = lcm(M, r)
    surv = sum(1 for m in range(M) if all((m % r) not in B[r] for r in sub))
    Ls = 1
    for a, b in combinations(sub, 2): Ls = lcm(Ls, gcd(a, b))
    gs = {r: gcd(r, Ls) for r in sub}; ds = {r: r // gs[r] for r in sub}
    tt = Fraction(0)
    for c in range(Ls):
        pr = Fraction(1)
        for r in sub: pr *= 1 - Fraction(sum(1 for a in B[r] if a % gs[r] == c % gs[r]), ds[r])
        tt += pr
    print('  brute force on orders %s: %s ; CRT formula: %s' % (sub, Fraction(surv, M), tt / Ls))
    assert Fraction(surv, M) == tt / Ls
    sub = [39, 51, 84, 92, 163]
    M = 1
    for r in sub: M = lcm(M, r)
    print('  (second brute-force lcm=%d skipped as too large)' % M if M > 5 * 10 ** 7 else '')
    # order 510 redundancy
    cp = cl[20353]; assert cp[0] == 510
    B510 = sorted({(a + s) % 510 for a in cp[1] for s in (-1, 1)})
    print('  p=20353 r=510 A=%s B=%s mod 51 -> %s  vs B(51)=%s' % (cp[1], B510, sorted({b % 51 for b in B510}), B[51]))
    assert sorted({b % 51 for b in B510}) == B[51] and all((b % 51) in B[51] for b in B510)
    print('  order 510 dominated by order 51: PASS')
    # prime-order theorem sanity: delta_q = delta_{q-1}(1-|B(q)|/q)
    print('  |B(163)|/163 =', len(B[163]), '/163')

def section_nontorsion():
    print('== D-points are non-torsion (new elementary argument) and the identity d*e >= r')
    p = 83; P = (1, 1); r = point_orbit_order(p); assert r == 39
    info = []
    for a in range(1, r):
        Q = mul(a, P, p); t = (1 - Q[0]) % p
        if eligible_x(Q[0], p): info.append((a, r // gcd(a, r)))
    print('  p=83 ord(P)=%d: eligible classes a and exact orders of aP: %s' % (r, info))
    assert sorted(set(o for _, o in info)) == [13, 39]
    print('  83 does not divide disc(D)=+-2^6*3^18*23^2, N(1-t)=D(1)=-54, N(t^2+1)=8 -> K unramified at 83, J good at 83;')
    print('  reduction is injective on torsion, all 12 D-points are conjugate (F.57(g)), so a torsion D-point would have one order n at all')
    print('  its reductions; here orders 13 and 39 both occur -> contradiction -> every D-point has infinite order.')
    assert D_at(1) == -54 and all(c for c in [83 % 2, 83 % 3, 83 % 23])
    # d*e >= r on all obstructed (m, +-1) pairs of the p<=1e6 data
    bad = 0; tot = 0
    for l in gzip.open('notes/data/pr92_accessible_classes_1e6.txt.gz', 'rt'):
        t = l.split(None, 3); r = int(t[1]); A = [int(x) for x in t[3].strip()[1:-1].split(',')]
        if r > 3000: continue
        for a in A:
            for sgn in (-1, 1):
                m = (a + sgn) % r; d = r // gcd(m, r); e = r // gcd(a, r); tot += 1
                if d * e < r: bad += 1
    print('  d*e >= r checked on %d (central,target) pairs from the data (r<=3000): violations %d' % (tot, bad)); assert bad == 0
def D_at(t): return t ** 6 - 30 * t ** 4 - 24 * t * t - 1
def section_rankin():
    print('== arithmetic in the smooth-order thresholds')
    for A, claim in ((4, 4 / 11), (3, 3 / 8), (2, 2 / 5), (1, 1 / 2)):
        a = 1 / (3 - 1 / A) if A > 1 else 0.5
        print('  A=%g  alpha < %.6f   (owner %.6f)' % (A, a, claim)); assert abs(a - claim) < 1e-12
    print('  alpha=.45 beta=.4 sigma=.1: 3a-b(1-s)=%.2f' % (3 * .45 - .4 * .9))
    # exact tiny check of Rankin bound Psi(D,y) <= D^s prod (1-q^-s)^-1
    D, y, s = 10 ** 5, 30, 0.5
    primes = [q for q in range(2, y + 1) if all(q % r for r in range(2, int(q ** .5) + 1))]
    cnt = 0
    for n in range(1, D + 1):
        m = n
        for q in primes:
            while m % q == 0: m //= q
        if m == 1: cnt += 1
    bound = D ** s
    for q in primes: bound /= (1 - q ** -s)
    print('  Psi(1e5,30)=%d <= Rankin(s=.5)=%.0f' % (cnt, bound)); assert cnt <= bound
    # squarefull count claim sum_{b<=D^(1/3)} sqrt(D/b^3) << D^(1/2)
    D = 10 ** 6; sq = sum(1 for n in range(1, D + 1) if sqfull(n))
    print('  squarefull<=1e6: %d  vs 2.173*sqrt(D)=%.0f (zeta(3/2)/zeta(3) = %.4f)' % (sq, 2.173 * D ** .5, 2.173))
def sqfull(n):
    if n == 1: return True
    m = n; q = 2
    while q * q <= m:
        if m % q == 0:
            e = 0
            while m % q == 0: m //= q; e += 1
            if e < 2: return False
        q += 1
    return m == 1

if __name__ == '__main__':
    secs = sys.argv[1:] or ['poly', 'model', 'resultants', 'classify', 'crosscheck', 'crt', 'nontorsion', 'rankin']
    random.seed(1)
    if 'poly' in secs: section_poly()
    if 'model' in secs: section_model()
    fact = section_resultants() if ('resultants' in secs or 'classify' in secs) else None
    if 'classify' in secs: section_classify(fact)
    if 'crosscheck' in secs: section_crosscheck()
    if 'crt' in secs: section_crt()
    if 'nontorsion' in secs: section_nontorsion()
    if 'rankin' in secs: section_rankin()
    print('DONE')
