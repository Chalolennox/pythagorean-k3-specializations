#!/usr/bin/env python3
"""Claude, 2026-12-05, stdlib only.  Independent replay of notes/PRESCRIBED_VALUATIONS_RESIDUAL_PARITY_2026-12-05.md.
Sections (default all): padic  cutoff  jacobi
 padic : p-adic group law in Q_599 with *signed* valuations (points near O have poles), so the ladder works for every n;
         reproduces v_599(D(t_n)) for the owner's lifts n_e (e=1..7) and tests the formula v(D(t_n)) = 1 + v(z - z*) for n = 9 + 306 z.
 cutoff: for all primes 5<=p<=10^6, p!=599, finds every p with 599 | ord(P mod p) (Hasse-interval multiples of 599), computes the exact order
         and checks the prescribed class n (n=9 mod d_p, n=40707 mod 599^a) is not a sextic root mod p; trial-divides N_9 up to 10^6.
 jacobi: Jacobi symbol (2uv(v^2-u^2) / N_n) for n=1..N, which equals prod chi_p^{e_p}, by n mod 6 (exact rationals)."""
import sys
from fractions import Fraction
from math import gcd, isqrt
p0 = 599; K = 160; MOD = p0 ** K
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
def section_padic():
    print('== p-adic replay at 599')
    # sanity against exact rationals for small n
    def ratadd(A, B):
        if A is None: return B
        if B is None: return A
        (x1, y1), (x2, y2) = A, B
        if x1 == x2:
            if y1 + y2 == 0: return None
            lam = (3 * x1 * x1 - 4 * x1 + 2) / (2 * y1)
        else: lam = (y2 - y1) / (x2 - x1)
        x3 = lam * lam + 2 - x1 - x2; return x3, lam * (x1 - x3) - y1
    R = None; P = (Fraction(1), Fraction(1))
    for n in range(1, 40):
        R = ratadd(R, P)
        if n in (9, 25, 39):
            xq = pmul(n, P0)[0]; assert (xq - Q.of(R[0])).iszero() or (xq - Q.of(R[0])).v > K - 40
    print('  p-adic ladder agrees with exact rational arithmetic for n = 9, 25, 39')
    lifts = [(1, 9), (2, 40707), (3, 77207481), (4, 27305897769), (5, 10549877176809), (6, 5959025187288615), (7, 6046773581172618279)]
    for e, n in lifts:
        v, R, t = Dval(n)
        print('  e=%d  n=%d  n mod 6 = %d  n mod 306 = %d  v_599(D(t_n)) = %s' % (e, n, n % 6, n % 306, v)); assert v == e and n % 6 == 3 and n % 306 == 9
    # z-coordinates of the lifts and the root z*
    zs = [(n - 9) // 306 for _, n in lifts]
    print('  z_e =', zs)
    zstar = zs[-1]                       # agrees with the 599-adic root to 599^6
    for k in range(1, 7): assert (zs[k] - zs[k - 1]) % 599 ** (k - 1) == 0, k
    print('  successive lifts are compatible: z_{e+1} = z_e mod 599^(e-1)')
    # first differences
    v9 = Dval(9)[2]; v315 = Dval(315)[2]
    def Dn(t): t2 = t * t; t4 = t2 * t2; return t4 * t2 - Q.of(30) * t4 - Q.of(24) * t2 - Q.of(1)
    d0, d1 = Dn(v9), Dn(v315)
    f0 = d0.u * p0 ** d0.v // p0; f1 = d1.u * p0 ** d1.v // p0
    print('  D(t_9)/599 = %d mod 599 ; D(t_315)/599 = %d mod 599 ; normalized first difference = %d (owner: 81)' % (f0 % 599, f1 % 599, (f1 - f0) % 599))
    assert (f1 - f0) % 599 == 81 and (9 + 81 * 133) % 599 == 0
    # test v(D(t_n)) = 1 + v(z - z*) for many z, with z* = z_7 mod 599^6
    import random
    random.seed(5); ok = 0
    for k in range(0, 6):
        for _ in range(4):
            z = (zstar + 599 ** k * random.randrange(1, 599) + 599 ** (k + 1) * random.randrange(10 ** 6)) % 599 ** 6 if k < 5 else zstar + 599 ** 5 * random.randrange(1, 599)
            z = zstar % 599 ** 6 + 599 ** k * random.randrange(1, 599) if k < 6 else z
            vz = 0; w = (z - zstar) % 599 ** 6
            while w % 599 == 0 and vz < 6: w //= 599; vz += 1
            if vz >= 6: continue
            n = 9 + 306 * z; v = Dval(n)[0]
            assert v == 1 + vz, (k, z, v, vz); ok += 1
    print('  v(D(t_n)) = 1 + v_599(z - z*) verified on %d random n = 9 + 306 z with prescribed contact order 0..5' % ok)
def inv_(a, p): return pow(a, -1, p)
def fadd(A, B, p):
    if A is None: return B
    if B is None: return A
    x, y = A; u, v = B
    if x == u:
        if (y + v) % p == 0: return None
        k = (3 * x * x - 4 * x + 2) * inv_(2 * y, p) % p
    else: k = (v - y) * inv_(u - x, p) % p
    X = (k * k + 2 - x - u) % p
    return X, (k * (x - X) - y) % p
def fmul(n, A, p):
    B = None
    while n:
        if n & 1: B = fadd(B, A, p)
        A = fadd(A, A, p); n >>= 1
    return B
def small_factor(n):
    f = []; d = 2
    while d * d <= n:
        if n % d == 0:
            f.append(d)
            while n % d == 0: n //= d
        d += 1 if d == 2 else 2
    if n > 1: f.append(n)
    return f
def primes_upto(n):
    s = bytearray([1]) * (n + 1); s[0:2] = b'\x00\x00'
    for i in range(2, isqrt(n) + 1):
        if s[i]: s[i * i::i] = bytearray(len(s[i * i::i]))
    return [i for i in range(n + 1) if s[i]]
def section_cutoff(Y=10 ** 6):
    print('== cutoff scan to', Y)
    # exact N_9
    P = (Fraction(1), Fraction(1)); R = None
    def ratadd(A, B):
        if A is None: return B
        if B is None: return A
        (x1, y1), (x2, y2) = A, B
        if x1 == x2:
            if y1 + y2 == 0: return None
            lam = (3 * x1 * x1 - 4 * x1 + 2) / (2 * y1)
        else: lam = (y2 - y1) / (x2 - x1)
        x3 = lam * lam + 2 - x1 - x2; return x3, lam * (x1 - x3) - y1
    for _ in range(9): R = ratadd(R, P)
    t = 1 - R[0]; u, v = t.numerator, t.denominator
    N9 = abs(u ** 6 - 30 * u ** 4 * v ** 2 - 24 * u ** 2 * v ** 4 - v ** 6)
    print('  t_9 = %d/%d (%d, %d digits), |Phi| has %d digits' % (u % 10 ** 6, v % 10 ** 6, len(str(abs(u))), len(str(v)), len(str(N9))))
    assert N9 % 6 and gcd(u, v) == 1
    ps = primes_upto(Y); divs = [q for q in ps if N9 % q == 0]
    e599 = 0; m = N9
    while m % 599 == 0: m //= 599; e599 += 1
    print('  primes <= %d dividing N_9: %s ; v_599 = %d' % (Y, divs, e599)); assert divs == [599] and e599 == 1
    affected = []
    for q in ps:
        if q < 5 or q == 599: continue
        h = isqrt(4 * q) + 1; lo = q + 1 - h; hi = q + 1 + h
        k0 = -(-lo // 599)
        for N in range(k0 * 599, hi + 1, 599):
            if fmul(N, (1, 1), q) is None and fmul(N // 599, (1, 1), q) is not None:
                # exact order
                r = N
                for f in small_factor(N):
                    while r % f == 0 and fmul(r // f, (1, 1), q) is None: r //= f
                affected.append((q, r)); break
    print('  primes with 599 | ord(P): %d total, %d up to 1e5; max v_599(r) = %d' % (len(affected), sum(1 for q, _ in affected if q <= 10 ** 5), max(r_.bit_length() * 0 + (lambda r: next(a for a in range(5) if r % 599 ** (a + 1)))(r_) for _, r_ in affected)))
    hits = []
    for q, r in affected:
        a = 0; d = r
        while d % 599 == 0: d //= 599; a += 1
        M = 599 ** a
        # n = 9 mod d, n = 40707 mod M
        n = (9 + d * ((40707 - 9) * pow(d, -1, M) % M)) % (d * M)
        assert n % d == 9 % d and n % M == 40707 % M
        Q_ = fmul(n, (1, 1), q)
        if Q_ is not None:
            t_ = (1 - Q_[0]) % q
            if (t_ ** 6 - 30 * t_ ** 4 - 24 * t_ ** 2 - 1) % q == 0: hits.append((q, r, n))
    print('  sextic hits among prescribed classes:', hits); assert not hits
    return affected
def jsymbol(a, n):
    a %= n; r = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5): r = -r
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3: r = -r
        a %= n
    return r if n == 1 else 0
def section_jacobi(Nmax=150):
    print('== Jacobi symbol (2uv(v^2-u^2)/N_n) = prod chi_p^e_p, n = 1..%d' % Nmax)
    P = (Fraction(1), Fraction(1)); R = None
    vals = {r: set() for r in range(6)}
    for n in range(1, Nmax + 1):
        if R is None: R = P
        else:
            (x1, y1), (x2, y2) = R, P
            if x1 == x2: lam = (3 * x1 * x1 - 4 * x1 + 2) / (2 * y1)
            else: lam = (y2 - y1) / (x2 - x1)
            x3 = lam * lam + 2 - x1 - x2; R = (x3, lam * (x1 - x3) - y1)
        t = 1 - R[0]; u, v = t.numerator, t.denominator
        N = abs(u ** 6 - 30 * u ** 4 * v ** 2 - 24 * u ** 2 * v ** 4 - v ** 6)
        assert N % 6 != 0 or N == 0, n
        a = 2 * u * v * (v * v - u * u)
        vals[n % 6].add(jsymbol(a, N) if N > 1 else 'N=1')
    for r in range(6): print('  n mod 6 = %d : values %s' % (r, sorted(map(str, vals[r]))))
    assert vals[3] == {-1}
    print('  n = 3 mod 6 always gives -1: PASS (F.56 law as used)')
if __name__ == '__main__':
    secs = sys.argv[1:] or ['padic', 'cutoff', 'jacobi']
    if 'padic' in secs: section_padic()
    if 'cutoff' in secs: section_cutoff()
    if 'jacobi' in secs: section_jacobi()
    print('DONE')
