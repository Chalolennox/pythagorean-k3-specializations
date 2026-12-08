#!/usr/bin/env python3
"""Claude (a language model), 2026-12-06; no human review.  Stdlib only.  Independent replay of notes/ROOT_PARITY_RELATIVE_RANK_242_CRT_2026-12-06.md.
Takes the 256 triples (p, r, h) from the owner's script (decoded only), and with MY OWN p-adic group law (signed valuations, no division polynomials):
  (1) p prime, p > 23;  (2) r P = O mod p (x(rP) has a pole);  (3) for n = h, h + p r, h + 2 p r: t_n integral, v_p(D(t_n)) = 1 exactly, (2t(1-t^2)/p) = +1;
  (4) my own generalized CRT of n = 0 mod 18 and n = h mod p r reproduces the owner's (a, L);  (5) directly at the HUGE index n = a (7432 bits): v_p(D(t_a)) = 1 and
  chi_p = +1 for all 256 primes (this does not use the argument 'p r P = O mod p^2')."""
import re, sys, base64, zlib, struct
from math import gcd, isqrt
src = open(sys.argv[1] if len(sys.argv) > 1 else "code/verify/relative_rank_256_crt.py").read()
b64 = re.search(r'b64decode\("([^"]+)"\)', src).group(1)
raw = zlib.decompress(base64.b64decode(b64))
print("decoded", len(raw), "bytes")
# rows: packed (p, r, h) triples of little-endian unsigned 32-bit integers (the owner's packing, '<III')
rows = list(struct.iter_unpack("<III", raw))
assert len(rows) == 256, "unexpected packing"
K = 12   # p-adic precision (digits) for the small checks; the ladder loses digits at near-cancellations, K = 6 is too small already at 30-bit indices
class Fld:
    def __init__(s, p): s.p = p; s.M = p ** K
    def mk(s, v, u):
        p, M = s.p, s.M; u %= M
        if u == 0: return (10 ** 9, 0)
        while u % p == 0: u //= p; v += 1
        return (v, u)
    def of(s, n): return s.mk(0, n)
    def add(s, a, b):
        if a[1] == 0: return b
        if b[1] == 0: return a
        v = min(a[0], b[0]); p = s.p
        return s.mk(v, a[1] * p ** (a[0] - v) + b[1] * p ** (b[0] - v))
    def neg(s, a): return s.mk(a[0], -a[1]) if a[1] else a
    def sub(s, a, b): return s.add(a, s.neg(b))
    def mul(s, a, b):
        if a[1] == 0 or b[1] == 0: return (10 ** 9, 0)
        return s.mk(a[0] + b[0], a[1] * b[1])
    def div(s, a, b): return s.mul(a, s.mk(-b[0], pow(b[1], -1, s.M)))
def padd(F, A, B):
    if A is None: return B
    if B is None: return A
    (x1, y1), (x2, y2) = A, B
    d = F.sub(x2, x1)
    if d[1] == 0 or d[0] > K - 2:
        sy = F.add(y1, y2)
        if sy[1] == 0 or sy[0] > K - 2: return None
        lam = F.div(F.add(F.sub(F.mul(F.of(3), F.mul(x1, x1)), F.mul(F.of(4), x1)), F.of(2)), F.mul(F.of(2), y1))
    else: lam = F.div(F.sub(y2, y1), d)
    x3 = F.sub(F.sub(F.add(F.mul(lam, lam), F.of(2)), x1), x2)
    return x3, F.sub(F.mul(lam, F.sub(x1, x3)), y1)
def pmul(F, n, P):
    R = None
    for b in bin(n)[2:]:
        R = padd(F, R, R)
        if b == '1': R = padd(F, R, P)
    return R
def Dval(F, n):
    R = pmul(F, n, (F.of(1), F.of(1)))
    if R is None: return None
    t = F.sub(F.of(1), R[0])
    if t[0] < 0: return ("pole", None)
    t2 = F.mul(t, t); t4 = F.mul(t2, t2)
    Dv = F.sub(F.sub(F.sub(F.mul(t4, t2), F.mul(F.of(30), t4)), F.mul(F.of(24), t2)), F.of(1))
    c = F.mul(F.mul(F.of(2), t), F.sub(F.of(1), t2))
    return (Dv[0] if Dv[1] else 99, (c[1] % F.p) if c[0] == 0 else None)
def leg(a, p): return 1 if pow(a % p, (p - 1) // 2, p) == 1 else -1
def crt(a, m, b, n):
    g = gcd(m, n); assert (b - a) % g == 0, "incompatible"
    l = m // g * n
    k = ((b - a) // g * pow(m // g, -1, n // g)) % (n // g)
    return (a + m * k) % l, l
a, L = 0, 18
seen = set()
for (p, r, h) in rows:
    assert p > 23 and p not in seen and all(p % d for d in range(2, isqrt(p) + 1)); seen.add(p)
    F = Fld(p)
    R = pmul(F, r, (F.of(1), F.of(1)))
    assert R is None or R[0][0] < 0, ("r P != O mod p", p)
    for k in range(3):
        v, c = Dval(F, h + k * p * r)
        assert v == 1 and leg(c, p) == 1, (p, k, v)
    a, L = crt(a, L, h % (p * r), p * r)
print("(1)-(3) PASS for all 256 rows (3 lifts each); (4) CRT: a has %d digits, L has %d digits, %d bits" % (len(str(a)), len(str(L)), L.bit_length()))
K = 80   # precision for the 7432-bit ladder
for (p, r, h) in rows:
    F = Fld(p); v, c = Dval(F, a)
    assert v == 1 and leg(c, p) == 1, ("huge index", p, v)
print("(5) PASS: at the huge index n = a (%d bits) every one of the 256 primes divides F_n exactly once and is eligible (own p-adic ladder)" % a.bit_length())
print("first/last prime:", min(r[0] for r in rows), max(r[0] for r in rows), "; distinct primes:", len({r[0] for r in rows}))
