#!/usr/bin/env python3
"""Independent exact check of the finite counts in sec. 13.4 of PR #93
(notes/elliptic_circle_zeta_literature.md): primes 5<=p<=10000, active primes,
accessible-root counts, singleton primes, and the table of minimal quotient orders
of an extra rational point.

Written by Claude (a language model), independent of the PR author's scripts
(the PR ships none for this section). No human has checked this script.

Setup used (taken from the notes, sec. 14.1 and the existing PR scripts): curve
y^2 = x^3 - 2x^2 + 2x, P=(1,1); sextic f(t)=t^6-30t^4-24t^2-1; for a root t the
discriminant point has x=1-t, y^2=(1-t)(1+t^2); g(t)=2t(1-t^2).
'Qualifying' at n: x(nP)=1-t with f(t)=0 and g(t) a nonzero square mod p.
'Accessible' root t: x=1-t is the x-coordinate of some multiple of P (split or not).
Only the notes' definitions are used; where a definition is ambiguous the choice is
stated in the output.
Checks: number of active primes (74), singleton active primes (39), how many of those
have another root t of f with y^2 a nonzero square (9), the minimal quotient order d
of such a point modulo <P> per prime (table of sec. 13.4).
NOT checked: any asymptotic or height estimate, the Frobenius-cycle experiment of
sec. 14.3, the JavaScript/SymPy originals.
Runtime: about 2 s, stdlib only, exact integer arithmetic.
"""
import time
from math import isqrt
T0 = time.time()
def primes(n):
    s = bytearray([1])*(n+1); s[0:2] = b'\x00\x00'
    for i in range(2, isqrt(n)+1):
        if s[i]: s[i*i::i] = bytearray(len(s[i*i::i]))
    return [i for i in range(n+1) if s[i]]
def add(P, Q, p):
    if P is None: return Q
    if Q is None: return P
    x1, y1 = P; x2, y2 = Q
    if x1 == x2:
        if (y1 + y2) % p == 0: return None
        lam = (3*x1*x1 - 4*x1 + 2) * pow(2*y1, -1, p) % p
    else:
        lam = (y2 - y1) * pow(x2 - x1, -1, p) % p
    x3 = (lam*lam + 2 - x1 - x2) % p
    return (x3, (lam*(x1 - x3) - y1) % p)
def qr(a, p): return a % p != 0 and pow(a, (p-1)//2, p) == 1
def sqrt_mod(a, p):
    a %= p
    if a == 0: return 0
    if p % 4 == 3: return pow(a, (p+1)//4, p)
    q, s = p-1, 0
    while q % 2 == 0: q//=2; s+=1
    z = 2
    while pow(z, (p-1)//2, p) != p-1: z += 1
    M, c, t, R = s, pow(z, q, p), pow(a, q, p), pow(a, (q+1)//2, p)
    while t != 1:
        i, t2 = 0, t
        while t2 != 1: t2 = t2*t2 % p; i += 1
        b = pow(c, 1 << (M-i-1), p); M = i; c = b*b % p; t = t*c % p; R = R*b % p
    return R
def f(t, p): return (t**6 - 30*t**4 - 24*t**2 - 1) % p
def g(t, p): return 2*t*(1 - t*t) % p
rows = []; active = 0; single = 0; with_extra = 0
for p in primes(10000):
    if p < 5: continue
    roots = [t for t in range(p) if f(t, p) == 0]
    if not any(qr(g(t, p), p) for t in roots): continue   # cannot be active
    xs_root = {(1 - t) % p: t for t in roots}
    # orbit of P up to m/2 (x(nP)=x((m-n)P)); stop when point has order 2 or O
    Q = (1, 1); pts = [(1, 1)]; n = 1; qual = False
    while True:
        Qn = add(Q, (1, 1), p); n += 1
        if Qn is None: m = n; break
        Q = Qn; pts.append(Q)
    # pts[k-1] = kP for k=1..m-1
    xset = {pt[0] for pt in pts}
    for k, pt in enumerate(pts, 1):
        t = (1 - pt[0]) % p
        if t in set(roots) and qr(g(t, p), p): qual = True; break
    if not qual: continue
    active += 1
    acc = [t for t in roots if (1 - t) % p in xset]
    if len(acc) != 1: continue
    single += 1
    H = set(pts) | {None}
    best = None
    for t in roots:
        if t in acc: continue
        y2 = (1 - t) * (1 + t*t) % p
        if not qr(y2, p): continue
        y = sqrt_mod(y2, p); Qt = (1 - t) % p, y
        R = Qt; d = 1
        while R not in H: R = add(R, Qt, p); d += 1
        if best is None or d < best[0]: best = (d, t)
    if best: with_extra += 1; rows.append((p, m, best[1], best[0]))
print("active primes 5<=p<=10000:", active, "(notes: 74)")
print("singleton active primes (exactly one accessible root, incl. nonsplit):", single, "(notes: 39)")
print("singleton with another rational root t, y^2 nonzero square:", with_extra, "(notes: 9)")
print("p, m, other t giving min, d:")
for r in rows: print("  %5d %5d %5d %3d" % r)
from collections import Counter
print("d histogram:", dict(sorted(Counter(r[3] for r in rows).items())))
print("runtime %.1f s" % (time.time()-T0))
