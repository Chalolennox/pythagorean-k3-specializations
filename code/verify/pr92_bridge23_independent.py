#!/usr/bin/env python3
"""Claude (a language model), 2026-12-06; no human review.  Stdlib only.  Independent replay of the 23-adic and Jacobi-symbol claims in
notes/JOINT_BRIDGE_THREE_TAIL_CONTROLS_2026-12-05.md and JOINT_BRIDGE_DIGIT_CONDUCTOR_CRITERION_2026-12-05.md.
Sections: lift  (23-adic roots h_e in the disk n = 2 mod 10 and the normalized-unit digits D(t_n)/23^e mod 23, via a p-adic group law with signed valuations)
          ident (exact Jacobi-symbol identities C = (-1)^e R and S R = sgn(F) kappa(n), n = 1..150, kappa tabulated by n mod 10 / 30 / 60)
          field (B(t)B(-t) g'(t^2)^2 = 69*3^8*t^4 mod D)"""
import sys
from fractions import Fraction
from math import gcd
p0 = 23; K = 90; MOD = p0 ** K
class Q:
    """p-adic number p^v * u, u in Z/p^K (u may be 0 -> exact zero treated as 'zero')."""
    __slots__ = ('v', 'u')
    def __init__(s, v, u):
        u %= MOD
        if u == 0: s.v, s.u = 10 ** 9, 0; return
        while u % p0 == 0: u //= p0; v += 1
        s.v, s.u = v, u
    @staticmethod
    def of(n):
        n = Fraction(n); a, b = n.numerator, n.denominator
        va = vb = 0
        while a and a % p0 == 0: a //= p0; va += 1
        while b % p0 == 0: b //= p0; vb += 1
        return Q(va - vb, a * pow(b, -1, MOD))
    def iszero(s): return s.u == 0
    def __add__(s, o):
        if s.u == 0: return o
        if o.u == 0: return s
        v = min(s.v, o.v)
        return Q(v, s.u * p0 ** (s.v - v) + o.u * p0 ** (o.v - v))
    def __neg__(s): return Q(s.v, -s.u) if s.u else s
    def __sub__(s, o): return s + (-o)
    def __mul__(s, o):
        if s.u == 0 or o.u == 0: return Q(0, 0)
        return Q(s.v + o.v, s.u * o.u)
    def inv(s): return Q(-s.v, pow(s.u, -1, MOD))
    def __truediv__(s, o): return s * o.inv()
    def val(s): return s.v if s.u else None
def padd(A, B):
    if A is None: return B
    if B is None: return A
    x1, y1 = A; x2, y2 = B
    d = x2 - x1
    if d.iszero() or d.v > K - 40:
        s = y1 + y2
        if s.iszero() or s.v > K - 40: return None
        lam = (Q.of(3) * x1 * x1 - Q.of(4) * x1 + Q.of(2)) / (Q.of(2) * y1)
    else: lam = (y2 - y1) / d
    x3 = lam * lam + Q.of(2) - x1 - x2
    return x3, lam * (x1 - x3) - y1
def pmul(n, P):
    R = None
    for b in bin(n)[2:]:
        R = padd(R, R)
        if b == '1': R = padd(R, P)
    return R
P0 = (Q.of(1), Q.of(1))
def Dval(n):
    R = pmul(n, P0); t = Q.of(1) - R[0]
    t2 = t * t; t4 = t2 * t2
    D = t4 * t2 - Q.of(30) * t4 - Q.of(24) * t2 - Q.of(1)
    return D.val() if D.u else None, R, t

def section_lift(E=6):
    # order of P mod 23 and the hitting classes
    def inv_(a, p): return pow(a, -1, p)
    p = 23
    def fadd(A, B):
        if A is None: return B
        if B is None: return A
        (x1, y1), (x2, y2) = A, B
        if x1 == x2:
            if (y1 + y2) % p == 0: return None
            l = (3 * x1 * x1 - 4 * x1 + 2) * inv_(2 * y1, p) % p
        else: l = (y2 - y1) * inv_(x2 - x1, p) % p
        x3 = (l * l + 2 - x1 - x2) % p
        return x3, (l * (x1 - x3) - y1) % p
    A = (1, 1); pts = [None]; R = None
    for n in range(1, 40):
        R = fadd(R, A)
        pts.append(R)
        if R is None: break
    r = len(pts) - 1
    print("ord(P mod 23) =", r, "(expect 10)")
    hit = [n for n in range(1, r) if pts[n] is not None and ((1 - pts[n][0]) ** 6 - 30 * (1 - pts[n][0]) ** 4 - 24 * (1 - pts[n][0]) ** 2 - 1) % p == 0]
    print("classes n mod r with 23 | N_n:", hit, " t =", [(1 - pts[n][0]) % p for n in hit], "(n = +-2 mod 10, both t = -5 = 18 mod 23)")
    # lifting
    h = 2; mod = 10; ok = True; digits = []
    for e in range(1, E + 1):
        # n = h + mod*k, k = 0..22 ; find the unique k with v >= e+1
        row = []
        for k in range(23):
            n = h + mod * k
            v, Rr, t = Dval(n)
            row.append((k, v, t))
        vs = [v for k, v, t in row]
        assert min(vs) >= e, (e, vs)
        exact = [(k, v, t) for k, v, t in row if v == e]
        up = [k for k, v, t in row if v > e]
        # normalized unit D(t)/23^e mod 23
        un = []
        for k, v, t in row:
            if v == e:
                t2 = t * t; t4 = t2 * t2
                Dd = t4 * t2 - Q.of(30) * t4 - Q.of(24) * t2 - Q.of(1)
                un.append(Dd.u % 23)
        bij = sorted(un) == list(range(1, 23))
        sq = sum(1 for u in un if pow(u, 11, 23) == 1)
        print("e=%d: n = %d mod %d; classes with v=e: %d, v>e: %s, normalized units a bijection onto F_23^*: %s, squares among them: %d/22"
              % (e, h, mod, len(exact), up, bij, sq))
        assert len(up) == 1 and bij and sq == 11
        k = up[0]; digits.append(k); h = h + mod * k; mod *= 23
    print("compatible 23-adic digits of the root:", digits, " n_%d = %d" % (E, h))

def jac(a, n):
    assert n > 0 and n % 2 == 1
    a %= n; r = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5): r = -r
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3: r = -r
        a %= n
    return r if n == 1 else 0

def orbit(N):
    def add(A, B):
        (x, y), (z, w) = A, B
        t = (3 * x * x - 4 * x + 2) / (2 * y) if x == z else (w - y) / (z - x)
        v = t * t + 2 - x - z
        return v, t * (x - v) - y
    P = (Fraction(1), Fraction(1)); R = P; out = {1: P}
    for n in range(2, N + 1):
        R = add(R, P); out[n] = R
    return out

def section_ident(N=150):
    pts = orbit(N)
    kap = {}
    for n in range(1, N + 1):
        t = 1 - pts[n][0]; u, v = t.numerator, t.denominator
        F = u ** 6 - 30 * u ** 4 * v ** 2 - 24 * u ** 2 * v ** 4 - v ** 6
        e = 0; m = abs(F)
        while m % 23 == 0: m //= 23; e += 1
        assert m % 2 == 1 and m % 3 != 0
        sgnF = 1 if F > 0 else -1
        F0 = sgnF * m
        def leg(a, p): return jac(a, p)
        R = leg(F % 3, 3) * leg(F0 % 23, 23)
        C = jac(69, m)
        assert C == (-1) ** e * R, ("C identity", n)
        S = jac(u * (-u ** 3 + 30 * u * v * v + 2 * v ** 3), m)
        kap[n] = S * R * sgnF
        if e == 0:
            pred = -jac((u - 5 * v) % 23, 23) if (u - 5 * v) % 23 else 0
            assert kap[n] == pred, (n, kap[n], pred)
        else:
            assert n % 10 in (2, 8) and kap[n] == -1, (n, e)
    for mod in (6, 10, 30, 60):
        tab = {}
        for n, k in kap.items(): tab.setdefault(n % mod, set()).add(k)
        bad = {c: s for c, s in tab.items() if len(s) > 1}
        print("kappa(n) = S R sgn(F) is constant on classes mod %d: %s" % (mod, "yes" if not bad else "NO, %d mixed classes" % len(bad)))
        if mod in (10, 30) and not bad: print("   ", {c: next(iter(s)) for c, s in sorted(tab.items())})
    print("kappa(n) = -((u-5v)/23) whenever 23 does not divide F (proved-by-reduction mod 23, checked), kappa = -1 when 23 | F (n = +-2 mod 10)")
    print("identity C = (-1)^e R verified for n = 1..%d; kappa on n = 2 mod 10:" % N, sorted(set(k for n, k in kap.items() if n % 10 == 2)))

def section_field():
    # K = Q[t]/D, D = t^6 - 30 t^4 - 24 t^2 - 1
    D = [-1, 0, -24, 0, -30, 0, 1]  # low -> high
    def red(p):
        p = [Fraction(c) for c in p]
        while len(p) > 6:
            c = p.pop()
            if c:
                for i in range(6): p[len(p) - 6 + i] -= c * D[i]
        return p + [Fraction(0)] * (6 - len(p))
    def mul(a, b):
        r = [Fraction(0)] * (len(a) + len(b) - 1)
        for i, x in enumerate(a):
            for j, y in enumerate(b): r[i + j] += x * y
        return red(r)
    B = lambda s: [0, 2 * s ** 0 * 1, 0, 0, 0, 0]
    Bt = [0, 2, 0, 30, 0, 0] if False else None
    # B(t) = t(-t^3 + 30 t + 2) = -t^4 + 30 t^2 + 2 t
    Bp = [0, 2, 30, 0, -1, 0]
    Bm = [0, -2, 30, 0, -1, 0]            # B(-t) = -t^4 + 30 t^2 - 2 t
    gp = [-24, -60, 3]                     # g'(s) = 3 s^2 - 60 s - 24 at s = t^2 -> 3 t^4 - 60 t^2 - 24
    gprime = [-24, 0, -60, 0, 3, 0]
    lhs = mul(mul(Bp, Bm), mul(gprime, gprime))
    rhs = red([0, 0, 0, 0, 69 * 3 ** 8, 0])
    print("B(t)B(-t)g'(t^2)^2 == 69*3^8*t^4 in Q[t]/D :", lhs == rhs)
    assert lhs == rhs

def section_chord():
    # corrected replay of notes/ROOT_PARITY_ADDITION_NORM_SEPARATION (the committed norm_addition_certificate.py has a typo in the sextic: 24*u*u*v*v)
    pts = orbit(5); p = 2851
    for n, expect in ((2, 8030658), (3, 4289052), (5, 1465414)):
        t = 1 - pts[n][0]; u, v = t.numerator, t.denominator
        N = u ** 6 - 30 * u ** 4 * v ** 2 - 24 * u ** 2 * v ** 4 - v ** 6
        assert N % (p * p) == expect, (n, N % (p * p))
        print("n=%d: F mod p^2 = %d (note: %d) v_p(F) = %d" % (n, N % (p * p), expect, 0 if N % p else 1))
    t0 = 34440 * pow(34969, -1, p) % p
    g = 2 * t0 * (1 - t0 * t0) % p; d = (1 - t0) * (1 + t0 * t0) % p
    print("p=2851: t0 = %d, D(t0) = %d, gamma = %d (Euler %d), delta Euler %d" % (t0, (t0 ** 6 - 30 * t0 ** 4 - 24 * t0 ** 2 - 1) % p, g, pow(g, (p - 1) // 2, p) - p, pow(d, (p - 1) // 2, p)))
    # chord identity at p = 47, t = 38: l(x0)^2 - delta = b_n b_m b_{n+m} for all n, m (points mod 47)
    P_ = 47; t = 38; x0 = (1 - t) % P_; delta = (1 - t) * (1 + t * t) % P_
    inv = lambda a: pow(a % P_, -1, P_)
    def add(A, B):
        if A is None: return B
        if B is None: return A
        (x, y), (z, w) = A, B
        if x == z:
            if (y + w) % P_ == 0: return None
            k = (3 * x * x - 4 * x + 2) * inv(2 * y) % P_
        else: k = (w - y) * inv(z - x) % P_
        X = (k * k + 2 - x - z) % P_
        return X, (k * (x - X) - y) % P_
    pt = [None, (1, 1)]
    for n in range(2, 45): pt.append(add(pt[-1], (1, 1)))
    checked = 0
    for n in range(1, 20):
        for m in range(n, 20):
            A, B, C = pt[n], pt[m], pt[n + m]
            if None in (A, B, C) or A[0] == B[0] and n != m: continue
            if A[0] == B[0]:
                k = (3 * A[0] ** 2 - 4 * A[0] + 2) * inv(2 * A[1]) % P_
            else: k = (B[1] - A[1]) * inv(B[0] - A[0]) % P_
            c = (A[1] - k * A[0]) % P_
            lhs = (k * x0 + c) ** 2 - delta
            rhs = (A[0] - x0) * (B[0] - x0) * (C[0] - x0)
            assert (lhs - rhs) % P_ == 0, (n, m)
            checked += 1
    print("chord identity (l(x0)^2 - delta) = b_n b_m b_(n+m) holds mod 47 for", checked, "pairs (n,m)")
    # GL2(F_23) witnesses
    for q, N_, tr in ((5, 8, -2), (3313, 3312, 2)):
        cnt = 1
        for x in range(q):
            r_ = (x ** 3 - 2 * x * x + 2 * x) % q
            cnt += 1 if r_ == 0 else (2 if pow(r_, (q - 1) // 2, q) == 1 else 0)
        print("p=%d: #J = %d (note %d), trace = %d (note %d), disc of char poly mod 23 = %d, 23^2 | #J: %s" % (q, cnt, N_, q + 1 - cnt, tr, (tr * tr - 4 * q) % 23, cnt % 529 == 0))
        assert cnt == N_ and q + 1 - cnt == tr

if __name__ == "__main__":
    secs = sys.argv[1:] or ["lift", "ident", "field", "chord"]
    for s in secs: globals()["section_" + s]()
