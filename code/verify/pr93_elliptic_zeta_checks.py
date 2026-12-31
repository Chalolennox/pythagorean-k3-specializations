#!/usr/bin/env python3
"""Independent exact checks for PR #93 (elliptic unit-circle zeta transform notes).

Written by Claude (a language model), independent of the PR author's checks
(the PR ships no scripts). No human has checked this script.

Checks (stdlib only, exact integer/Fraction arithmetic, no floating point):
  A. transform note sec.1: shifted cubic g2,g3; first orbit values t_n on both
     branches; Psi(t_n,t_{n+1})=0; Vieta recurrence; A^2+B^2=1 for 40 orbit
     points; x=1+i is a root of x^3-2x^2+2x.
  B. literature note sec.7.4: finite-field walk for 5<=p<=100: active primes,
     period, qualifying residues, sum of W over a period, m_100=20/39.
  C. literature note sec.10.1: #J(F_7)=12, #J(F_163)=166, points (5,1),(116,68)
     on J and on D, values of f'(1-x).
  D. literature note sec.10.2: exact resultants Res(h,poly_ell), ell=3..6 (Bareiss),
     Miller-Rabin on the stated prime factors, roots of gcd(h,poly) mod p with the
     two Legendre characters, BSGS accessibility test in <P mod p> for survivors.
NOT checked: Fourier/analytic proofs, sections 8, 9, 11, 12, the paper, Problem H.
Runtime: a few seconds (single-threaded, well under two minutes).
"""
from fractions import Fraction as Fr
from math import gcd, isqrt
import time
T0 = time.time()

def add(P, Q):
    if P is None: return Q
    if Q is None: return P
    (x1, y1), (x2, y2) = P, Q
    if x1 == x2 and y1 + y2 == 0: return None
    lam = (3*x1*x1 - 4*x1 + 2) / (2*y1) if P == Q else (y2 - y1) / (x2 - x1)
    x3 = lam*lam + 2 - x1 - x2
    return (x3, lam*(x1 - x3) - y1)
Pt = (Fr(1), Fr(1)); Tt = (Fr(0), Fr(0))
c = lambda X: (X + Fr(2, 3))**3 - 2*(X + Fr(2, 3))**2 + 2*(X + Fr(2, 3)) - (X**3 + Fr(2, 3)*X + Fr(20, 27))
assert all(c(Fr(k, 7)) == 0 for k in range(-9, 10))
print("A1 Y^2=4X^3+(8/3)X+80/27 (g2=-8/3, g3=-80/27): OK")
def gm(a, b): return (a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0])
z = (Fr(1), Fr(1)); z2 = gm(z, z); z3 = gm(z2, z)
assert (z3[0]-2*z2[0]+2*z[0], z3[1]-2*z2[1]+2*z[1]) == (0, 0)
print("A2 x=1+i is a root of x^3-2x^2+2x: OK")
for S, name in ((None, "S=O"), (Tt, "S=T")):
    R = add(Pt, S); ts = []
    for n in range(1, 21):
        ts.append(None if R is None else 1 - R[0]); R = add(R, Pt)
    for a, b in zip(ts, ts[1:]):
        if a is not None and b is not None: assert (a*b - 1)**2 + 4*(a + b - 1) == 0
    for a, b, c3 in zip(ts, ts[1:], ts[2:]):
        if None not in (a, b, c3) and b != 0: assert c3 == (2*b - 4)/(b*b) - a
    for t in ts:
        if t is not None:
            A = (1 - t*t)/(1 + t*t); B = 2*t/(1 + t*t); assert A*A + B*B == 1
    print("A3", name, "first t_n:", [str(t) for t in ts[:3]], "; Psi, Vieta, A^2+B^2=1 on 20 points: OK")

def f_t(t, p): return (t**6 - 30*t**4 - 24*t**2 - 1) % p
def g_t(t, p): return (2*t*(1 - t*t)) % p
def is_qr(a, p): return a % p != 0 and pow(a, (p-1)//2, p) == 1
def addp(P, Q, p):
    if P is None: return Q
    if Q is None: return P
    (x1, y1), (x2, y2) = P, Q
    if x1 == x2 and (y1 + y2) % p == 0: return None
    if P == Q: lam = (3*x1*x1 - 4*x1 + 2) * pow(2*y1, -1, p) % p
    else: lam = (y2 - y1) * pow(x2 - x1, -1, p) % p
    x3 = (lam*lam + 2 - x1 - x2) % p
    return (x3, (lam*(x1 - x3) - y1) % p)
def primes(n): return [q for q in range(2, n+1) if all(q % d for d in range(2, isqrt(q)+1))]
act = {}
for p in primes(100):
    if p < 5: continue
    Q = None; n = 0; qual = []
    while True:
        Q = addp(Q, (1, 1), p); n += 1
        if Q is None: m = n; break
        t = (1 - Q[0]) % p
        if f_t(t, p) == 0 and is_qr(g_t(t, p), p): qual.append(n)
    if qual: act[p] = (m, qual)
print("B1 active primes 5<=p<=100 (period, qualifying n):", act)
assert list(act) == [83] and act[83] == (39, [12, 16, 23, 27])
m, qual = act[83]
W = [(-1 if n in qual else 1) for n in range(1, m+1)]
v = [Fr(2 if n % 3 == 0 else 1, 2)*W[n-1] for n in range(1, m+1)]
assert sum(W) == 31 and sum(v) == 20 and sum(v)/39 == Fr(20, 39) and Fr(20, 39) + Fr(2, 3) == Fr(46, 39)
print("B2 sum W=31, sum v=20, m_100=20/39, m_100+2/3=46/39: OK")

def count(p):
    s = 1
    for x in range(p):
        r = (x**3 - 2*x*x + 2*x) % p
        s += 1 if r == 0 else (2 if is_qr(r, p) else 0)
    return s
assert count(7) == 12 and count(163) == 166 and gcd(12, 166) == 2
for p, x, y in ((7, 5, 1), (163, 116, 68)):
    assert (y*y - (x**3 - 2*x*x + 2*x)) % p == 0 and f_t((1 - x) % p, p) == 0
    t = (1 - x) % p
    print("C p=%d: (%d,%d) on J and D; f'(1-x)=%d" % (p, x, y, (6*t**5 - 120*t**3 - 48*t) % p))
assert (6*pow(-4, 5, 7) - 120*pow(-4, 3, 7) + 192) % 7 == 6
t = (1-116) % 163; assert (6*t**5 - 120*t**3 - 48*t) % 163 == 99
print("C #J(F_7)=12, #J(F_163)=166, gcd=2, f' = 6, 99: OK")

def pmul(a, b):
    r = [0]*(len(a)+len(b)-1)
    for i_, x in enumerate(a):
        for j_, y in enumerate(b): r[i_+j_] += x*y
    return r
def padd(a, b, s=1):
    n = max(len(a), len(b)); a = a + [0]*(n-len(a)); b = b + [0]*(n-len(b))
    r = [x + s*y for x, y in zip(a, b)]
    while len(r) > 1 and r[-1] == 0: r.pop()
    return r
def ppow(a, k):
    r = [1]
    for _ in range(k): r = pmul(r, a)
    return r
fJ = [0, 2, -2, 1]
psi3 = [-4, 0, 12, -8, 3]
q4 = [-16, 32, -40, 0, 20, -8, 2]
psi5 = padd([16*c_ for c_ in pmul(pmul(fJ, fJ), q4)], ppow(psi3, 3), -1)
psi6r = padd(psi5, pmul(q4, q4), -1)
r_ = [0]
for k, c_ in enumerate([-1, 0, -24, 0, -30, 0, 1]): r_ = padd(r_, [c_*u for u in ppow([1, -1], k)])
h = r_
assert h == [-54, 162, -189, 100, -15, -6, 1] or print("h =", h)
def det_bareiss(M):
    n = len(M); M = [r[:] for r in M]; sign = 1; prev = 1
    for k in range(n-1):
        if M[k][k] == 0:
            for r in range(k+1, n):
                if M[r][k] != 0: M[k], M[r] = M[r], M[k]; sign = -sign; break
            else: return 0
        for i_ in range(k+1, n):
            for j_ in range(k+1, n):
                M[i_][j_] = (M[i_][j_]*M[k][k] - M[i_][k]*M[k][j_]) // prev
        prev = M[k][k]
    return sign*M[n-1][n-1]
def resultant(a, b):
    a = a[::-1]; b = b[::-1]
    m_, n_ = len(a)-1, len(b)-1
    N = m_ + n_; M = []
    for i_ in range(n_): M.append([0]*i_ + a + [0]*(N-m_-1-i_))
    for i_ in range(m_): M.append([0]*i_ + b + [0]*(N-n_-1-i_))
    return det_bareiss(M)
def mr(n):
    B = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
    for q in B:
        if n % q == 0: return n == q
    d = n-1; s = 0
    while d % 2 == 0: d //= 2; s += 1
    for a in B:
        x = pow(a, d, n)
        if x in (1, n-1): continue
        for _ in range(s-1):
            x = x*x % n
            if x == n-1: break
        else: return False
    return True
claims = {3: (psi3, 2**6*19*797*7351), 4: (q4, 2**15*7*103*257*96001),
          5: (psi5, 2**18*23*1303*109386611*129482728939),
          6: (psi6r, 2**18*3**6*4073*5273*4573216980961)}
for ell, (poly, claimed) in claims.items():
    r = abs(resultant(h, poly))
    print("D1 ell=%d |Res(h,poly)| equals the stated factorisation: %s" % (ell, r == claimed))
for p in (19, 797, 7351, 7, 103, 257, 96001, 23, 1303, 109386611, 129482728939, 4073, 5273, 4573216980961):
    assert mr(p)
print("D2 stated odd prime factors pass Miller-Rabin (12 bases): OK")
def pmod(a, p):
    a = [x % p for x in a]
    while len(a) > 1 and a[-1] == 0: a.pop()
    return a
def pgcd(a, b, p):
    a, b = pmod(a, p), pmod(b, p)
    while b != [0]:
        inv = pow(b[-1], -1, p)
        while len(a) >= len(b) and a != [0]:
            c_ = a[-1]*inv % p; sh = len(a)-len(b)
            for k, y in enumerate(b): a[sh+k] = (a[sh+k] - c_*y) % p
            a = pmod(a, p)
        a, b = b, a
    inv = pow(a[-1], -1, p)
    return [x*inv % p for x in a]
plist = {3: (psi3, [19, 797, 7351]), 4: (q4, [7, 103, 257, 96001]),
         5: (psi5, [23, 1303, 109386611, 129482728939]), 6: (psi6r, [4073, 5273, 4573216980961])}
surv = []
for ell, (poly, ps) in plist.items():
    for p in ps:
        gg = pgcd(h, poly, p)
        assert len(gg) == 2, (ell, p, gg)
        x = (-gg[0]) % p
        fx = (x**3 - 2*x*x + 2*x) % p; gx = 2*(1-x)*(1-(1-x)**2) % p
        cf = '+' if is_qr(fx, p) else ('-' if fx else '0'); cg = '+' if is_qr(gx, p) else ('-' if gx else '0')
        print("D3", ell, p, x, cf, cg)
        if cf == '+' and cg == '+': surv.append((ell, p, x))
print("D4 survivors:", surv)
def sqrtmod(a, p):
    a %= p
    if p % 4 == 3: return pow(a, (p+1)//4, p)
    q = p-1; s = 0
    while q % 2 == 0: q //= 2; s += 1
    z = 2
    while pow(z, (p-1)//2, p) != p-1: z += 1
    M_, c_, t_, R_ = s, pow(z, q, p), pow(a, q, p), pow(a, (q+1)//2, p)
    while t_ != 1:
        i_ = 0; tt = t_
        while tt != 1: tt = tt*tt % p; i_ += 1
        b = pow(c_, 1 << (M_-i_-1), p); M_ = i_; c_ = b*b % p; t_ = t_*c_ % p; R_ = R_*b % p
    return R_
def smul(k, P, p):
    R = None; B = P
    while k:
        if k & 1: R = addp(R, B, p)
        B = addp(B, B, p); k >>= 1
    return R
def order_P(p):
    P = (1, 1)
    lo = p + 1 - 2*isqrt(p) - 2; hi = p + 1 + 2*isqrt(p) + 2
    r = isqrt(hi - lo) + 1
    baby = {}; B = None
    for j in range(r+1):
        baby.setdefault(B, j); B = addp(B, P, p)
    step = smul(r, P, p); G = smul(lo, P, p)
    for i_ in range(r+2):
        key = None if G is None else (G[0], -G[1] % p)
        if key in baby:
            M = lo + i_*r + baby[key]
            if M > 0 and smul(M, P, p) is None:
                fac = []; mm = M; d = 2
                while d*d <= mm and d < 3_000_000:
                    while mm % d == 0: fac.append(d); mm //= d
                    d += 1
                if mm > 1: fac.append(mm)
                for q in set(fac):
                    while M % q == 0 and smul(M//q, P, p) is None: M //= q
                return M
        G = addp(G, step, p)
    return None
for ell, p, x in surv:
    y2 = (x**3 - 2*x*x + 2*x) % p; y = sqrtmod(y2, p); Q = (x, y)
    mP = order_P(p)
    ordQ = next(k for k in range(1, 13) if smul(k, Q, p) is None)
    res = {}
    if mP and mP % ordQ == 0:
        base = smul(mP//ordQ, (1, 1), p)
        for lab, QQ in (("Q", Q), ("-Q", (x, -y % p))):
            cur = None; res[lab] = []
            for k in range(1, ordQ):
                cur = addp(cur, base, p)
                if cur == QQ: res[lab].append(k*(mP//ordQ))
    print("D5 ell=%d p=%d Q=(%d,%d) ord(Q)=%d m=ord(P)=%s accessible n mod m: %s" % (ell, p, x, y, ordQ, mP, res or "none (ord(Q) does not divide m)"))
print("total runtime %.1f s" % (time.time() - T0))
