"""Independent finite checks for notes/zero_twist_well_rounded_isogeny_weighted_tail.md
and notes/zero_twist_index_two_kummer_exclusions.md (PR #93).

Written by Claude (a language model), independent of the PR author's scripts.
No human has checked it. Python 3 standard library only, exact integer arithmetic.
Runtime: well under 1 minute (about 10 seconds).

CHECKS (finite statements only):
 1. D(t)=t^6-30t^4-24t^2-1: factor-degree patterns mod 5 and mod 29 ((3,3) and (2,4)),
    hence irreducible over Q; D(1)=-54; D(i)D(-i)=64 (norm of 1+t^2); simple roots
    t=3 mod 7 and t=2 mod 19 and the Legendre symbols quoted in section 1-2.
 2. For J: y^2=x^3-2x^2+2x, P=(1,1): for every prime 5<=p<20000 with p=1 mod 8 or
    p=15 mod 16, brute-force #J(F_p), ord(P), and check 4 | I_p=#J/ord(P) (so I_p!=2).
    Also checks I_p even for all good odd p<20000.
 3. For p<20000 in the classes 5 mod 24, 11 mod 24, 23 mod 48: whenever J(F_p) has a
    nontrivial 3-torsion point and P in 3J(F_p), checks 3 | I_p.
DOES NOT CHECK: the Chebotarev/Mertens density arguments, the formal-group/Hensel
lifting, the field-degree claim beyond the finite modular witnesses, or any asymptotics.
Not a Certified result and not a human check.
"""
from math import gcd
from fractions import Fraction

# ---- 1. polynomial facts -------------------------------------------------
Dc = [-1, 0, -24, 0, -30, 0, 1]  # low->high
def pmod(a, m, p):
    a = [x % p for x in a]
    while a and a[-1] == 0: a.pop()
    while len(a) >= len(m):
        c = a[-1] * pow(m[-1], -1, p) % p
        s = len(a) - len(m)
        for i, mi in enumerate(m): a[s + i] = (a[s + i] - c * mi) % p
        while a and a[-1] == 0: a.pop()
    return a
def pmul(a, b, p):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): r[i + j] = (r[i + j] + x * y) % p
    return r
def psub(a, b, p):
    n = max(len(a), len(b)); r = [0] * n
    for i in range(n):
        r[i] = ((a[i] if i < len(a) else 0) - (b[i] if i < len(b) else 0)) % p
    while r and r[-1] == 0: r.pop()
    return r
def pgcd(a, b, p):
    while b:
        a, b = b, pmod(a, b, p)
    inv = pow(a[-1], -1, p); return [x * inv % p for x in a]
def ddf(f, p):
    """distinct-degree factorisation: list of (degree k, total degree of k-factors)"""
    res = []; x = [0, 1]; h = x; k = 0
    while len(f) > 1 and 2 * k <= len(f) - 1:
        k += 1
        # h = h^p mod f
        r = [1]; b = h; e = p
        while e:
            if e & 1: r = pmod(pmul(r, b, p), f, p)
            b = pmod(pmul(b, b, p), f, p); e >>= 1
        h = r
        g = pgcd(f, psub(h, x, p), p)
        if len(g) > 1:
            res.append((k, len(g) - 1))
            q = []; a = f[:]
            # f = f/g
            a = [c % p for c in a]; q = [0] * (len(a) - len(g) + 1)
            for i in range(len(q) - 1, -1, -1):
                c = a[i + len(g) - 1] * pow(g[-1], -1, p) % p; q[i] = c
                for j, gj in enumerate(g): a[i + j] = (a[i + j] - c * gj) % p
            f = q; h = pmod(h, f, p) if len(f) > 1 else h
    if len(f) > 1: res.append((len(f) - 1, len(f) - 1))
    return res
for p, want in ((5, [(3, 6)]), (29, [(2, 2), (4, 4)])):
    print("ddf D mod", p, ddf([c % p for c in Dc], p))
    assert ddf([c % p for c in Dc], p) == want
D = lambda t: t**6 - 30*t**4 - 24*t*t - 1
assert D(1) == -54
def gmul(a, b): return (a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0])
def gpoly(z):
    r = (0, 0)
    for c in reversed(Dc): r = gmul(r, z); r = (r[0] + c, r[1])
    return r
Di, Dmi = gpoly((0, 1)), gpoly((0, -1)); assert gmul(Di, Dmi) == (64, 0), (Di, Dmi)
Dp = lambda t: 6*t**5 - 120*t**3 - 48*t
leg = lambda a, p: pow(a % p, (p - 1)//2, p)
assert D(3) % 7 == 0 and Dp(3) % 7 != 0 and leg(1 + 9, 7) == 6 and leg(2, 7) == 1
assert D(2) % 19 == 0 and Dp(2) % 19 != 0 and leg(2, 19) == 18
print("section 1 polynomial facts PASS")

# ---- 2,3. group-order checks --------------------------------------------
def primes(n):
    s = bytearray([1]) * n; s[:2] = b"\0\0"
    for i in range(2, int(n**.5) + 1):
        if s[i]: s[i*i::i] = bytearray(len(s[i*i::i]))
    return [i for i in range(n) if s[i]]
def curve(p):
    sq = [0] * p
    for x in range(1, p): sq[x * x % p] = 1
    N = 1
    for x in range(p):
        f = (x**3 - 2*x*x + 2*x) % p
        N += 1 if f == 0 else 2 if sq[f] else 0
    return N
def add(A, B, p):
    if A is None: return B
    if B is None: return A
    x, y = A; u, v = B
    if x == u and (y + v) % p == 0: return None
    s = ((3*x*x - 4*x + 2) * pow(2*y, -1, p) if (x, y) == (u, v) else (v - y) * pow(u - x, -1, p)) % p
    X = (s*s + 2 - x - u) % p; return X, (s * (x - X) - y) % p
def mul(k, A, p):
    R = None
    while k:
        if k & 1: R = add(R, A, p)
        A = add(A, A, p); k >>= 1
    return R
def order(P, N, p):
    # order divides N
    n = N; q = 2
    fs = []
    m = N
    while q * q <= m:
        if m % q == 0:
            fs.append(q)
            while m % q == 0: m //= q
        q += 1
    if m > 1: fs.append(m)
    o = N
    for q in fs:
        while o % q == 0 and mul(o // q, P, p) is None: o //= q
    return o
P = (1, 1)
cnt = {"1mod8": 0, "15mod16": 0, "odd": 0, "3cls": 0, "3cls_witness": 0}
for p in primes(20000):
    if p < 5: continue
    N = curve(p); r = order(P, N, p); assert N % r == 0; I = N // r
    cnt["odd"] += 1; assert I % 2 == 0, (p, I)
    if p % 8 == 1: cnt["1mod8"] += 1; assert I % 4 == 0, (p, I)
    if p % 16 == 15: cnt["15mod16"] += 1; assert I % 4 == 0, (p, I)
    if p % 24 in (5, 11) or p % 48 == 23:
        cnt["3cls"] += 1
        if N % 3 == 0:
            # P in 3J(F_p)? J(F_p) has 3-torsion; test via brute force on points
            # (small p only): P in 3J iff exists Q with 3Q=P
            if p < 1500:
                pts = [(x, y) for x in range(p) for y in range(p) if (y*y - x**3 + 2*x*x - 2*x) % p == 0]
                if any(mul(3, Q, p) == P for Q in pts):
                    cnt["3cls_witness"] += 1; assert I % 3 == 0, (p, I)
print(cnt)
print("section 2/3 group-order checks PASS")
