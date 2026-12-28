#!/usr/bin/env python3
"""Fast clock generator (baby-step giant-step; stdlib only).  Same output as clocks() of clocks_sync_experiment.py, i.e. for every prime 23 < p <= B and every
root t of D(t) = t^6 - 30t^4 - 24t^2 - 1 mod p with x_t = 1 - t such that Q = (x_t, y), y^2 = x_t(x_t^2 - 2x_t + 2), lies in <P> mod p:
(p, r, l, chi), r = order of P mod p, l = min(l0, r - l0) with l0 P = Q, chi = (2t(1-t^2)/p).   Usage: python3 clocks_fast.py B out.json [--verify old.json]"""
import sys, json, math
def primes(n):
    s = bytearray([1])*(n + 1); s[0] = s[1] = 0
    for i in range(2, int(n**.5) + 1):
        if s[i]: s[i*i::i] = bytearray(len(s[i*i::i]))
    return [i for i in range(n + 1) if s[i]]
def sqrt_mod(a, p):
    a %= p
    if a == 0: return 0
    if pow(a, (p - 1)//2, p) != 1: return None
    if p % 4 == 3: return pow(a, (p + 1)//4, p)
    q = p - 1; s = 0
    while q % 2 == 0: q //= 2; s += 1
    z = 2
    while pow(z, (p - 1)//2, p) != p - 1: z += 1
    m = s; c = pow(z, q, p); t = pow(a, q, p); r = pow(a, (q + 1)//2, p)
    while t != 1:
        i = 0; tt = t
        while tt != 1: tt = tt*tt % p; i += 1
        b = pow(c, 1 << (m - i - 1), p); m = i; c = b*b % p; t = t*c % p; r = r*b % p
    return r
# --- polynomial arithmetic mod (g, p), g(s) = s^3 - 30 s^2 - 24 s - 1, to find the roots of g in F_p
def pmulmod(a, b, p):
    # a, b lists of 3 coeffs (c0,c1,c2), reduce mod s^3 = 30 s^2 + 24 s + 1
    r = [0]*5
    for i in range(3):
        for j in range(3): r[i + j] += a[i]*b[j]
    for k in (4, 3):
        c = r[k]; r[k] = 0
        r[k - 1] += 30*c; r[k - 2] += 24*c; r[k - 3] += c
    return [x % p for x in r[:3]]
def ppow(base, e, p):
    res = [1, 0, 0]
    while e:
        if e & 1: res = pmulmod(res, base, p)
        base = pmulmod(base, base, p); e >>= 1
    return res
def roots_g(p):
    # g mod p roots by gcd(s^p - s, g) then splitting.  Small p: brute force.
    if p < 200: return [s for s in range(p) if (s**3 - 30*s*s - 24*s - 1) % p == 0]
    sp = ppow([0, 1, 0], p, p)                         # s^p mod g
    d = [sp[0], (sp[1] - 1) % p, sp[2]]                 # s^p - s mod g
    # d == 0 means g splits completely (3 roots) or ... ; if d is the zero poly all roots in F_p
    import random
    rootsf = []
    def split(h):                                       # h: list coefficients of a divisor of g (monic-ish), find roots
        # use brute Euclid on polynomials
        return None
    # simpler: test number of roots from the Frobenius class, then find roots via Cantor-Zassenhaus on g itself
    # g has a root in F_p iff gcd(s^p - s, g) != 1.
    def trim(a):
        while a and a[-1] == 0: a.pop()
        return a
    def pdivmod(a, b):
        a = a[:]; q = [0]*max(1, len(a) - len(b) + 1); inv = pow(b[-1], -1, p)
        while len(a) >= len(b) and a:
            c = a[-1]*inv % p; k = len(a) - len(b); q[k] = c
            for i in range(len(b)): a[k + i] = (a[k + i] - c*b[i]) % p
            trim(a)
        return q, a
    def pgcd(a, b):
        a = trim(a[:]); b = trim(b[:])
        while b:
            _, r = pdivmod(a, b); a, b = b, trim(r)
        if a:
            inv = pow(a[-1], -1, p); a = [x*inv % p for x in a]
        return a
    gp = [(-1) % p, (-24) % p, (-30) % p, 1]
    h = pgcd(gp, trim(d[:]))
    if len(h) <= 1: return []
    out = []
    stack = [h]
    while stack:
        f = stack.pop()
        if len(f) == 2: out.append((-f[0]*pow(f[1], -1, p)) % p); continue
        if len(f) <= 1: continue
        while True:
            a = random.randrange(p)
            # (x+a)^((p-1)/2) - 1 mod f via square-and-multiply with polynomial mod f
            def mulmodf(u, v):
                r = [0]*(len(u) + len(v) - 1)
                for i, x in enumerate(u):
                    for j, y in enumerate(v): r[i + j] = (r[i + j] + x*y) % p
                return pdivmod(trim(r), f)[1] if len(r) >= len(f) else trim(r)
            res = [1]; base = [a % p, 1]; e = (p - 1)//2
            while e:
                if e & 1: res = mulmodf(res, base)
                base = mulmodf(base, base); e >>= 1
            res = res[:] + [0]*(1 - len(res)) if res else [0]
            res[0] = (res[0] - 1) % p
            gg = pgcd(f, trim(res[:]))
            if 1 < len(gg) < len(f):
                stack.append(gg); stack.append(pdivmod(f, gg)[0]); break
    return out
def make_group(p):
    def add(A, B):
        if A is None: return B
        if B is None: return A
        x1, y1 = A; x2, y2 = B
        if x1 == x2:
            if (y1 + y2) % p == 0: return None
            s = (3*x1*x1 - 4*x1 + 2)*pow(2*y1, -1, p) % p
        else: s = (y2 - y1)*pow(x2 - x1, -1, p) % p
        x3 = (s*s + 2 - x1 - x2) % p; return x3, (s*(x1 - x3) - y1) % p
    def neg(A): return None if A is None else (A[0], (-A[1]) % p)
    def mul(n, A):
        R = None
        while n:
            if n & 1: R = add(R, A)
            A = add(A, A); n >>= 1
        return R
    return add, neg, mul
def prime_factors(n):
    f = []; d = 2
    while d*d <= n:
        if n % d == 0:
            f.append(d)
            while n % d == 0: n //= d
        d += 1
    if n > 1: f.append(n)
    return f
def clocks_for(p):
    gs = roots_g(p)
    ts = []
    for s in gs:
        r_ = sqrt_mod(s, p)
        if r_ is None: continue
        ts.append(r_); 
        if r_: ts.append((-r_) % p)
    targets = []
    for t in ts:
        xt = (1 - t) % p; y2 = xt*(xt*xt - 2*xt + 2) % p
        y = sqrt_mod(y2, p)
        if y is None or y2 == 0: continue
        targets.append((t, (xt, y)))
    if not targets: return []
    add, neg, mul = make_group(p)
    N = p + 1 + 2*int(math.isqrt(p)) + 2
    m = int(math.isqrt(N)) + 1
    P = (1, 1); baby = {}; cur = None
    for j in range(1, m + 1):
        cur = add(cur, P)
        if cur is None: break
        baby[cur[0]] = (j, cur[1])
    G = mul(2*m + 1, P)
    def find(Q):
        # smallest-i giant step solution of Q = (i(2m+1) +- j) P ; Q = None means the identity (order search)
        R = None
        for i in range(0, N//(2*m + 1) + 2):
            S = add(Q, neg(R)) if Q is not None else neg(R)
            if S is None:
                if i > 0 or Q is not None: return i*(2*m + 1)
            else:
                hit = baby.get(S[0])
                if hit is not None:
                    j, yj = hit
                    l = i*(2*m + 1) + (j if yj == S[1] else -j)
                    if l != 0 or Q is not None: return l
            R = add(R, G)
        return None
    # order of P
    o = find(None)
    if o is None: return []
    o = abs(o)
    for q in prime_factors(o):
        while o % q == 0 and mul(o//q, P) is None: o //= q
    r = o
    out = []
    for t, Q in targets:
        l0 = find(Q)
        if l0 is None: continue
        l0 %= r
        if mul(l0, P) != Q and mul(l0, P) != neg(Q): continue
        l = min(l0, r - l0)
        if l == 0: continue
        gam = 2*t*(1 - t*t) % p
        chi = 0 if gam == 0 else (1 if pow(gam, (p - 1)//2, p) == 1 else -1)
        out.append((p, r, l, chi))
    return out
def main(argv):
    B = int(argv[1]); outp = argv[2]
    rows = []
    for p in primes(B):
        if p <= 23: continue
        rows += clocks_for(p)
    json.dump(rows, open(outp, 'w'))
    print(len(rows), 'clocks', sum(1 for x in rows if x[3] == 1), 'eligible')
    if '--verify' in argv:
        old = json.load(open(argv[argv.index('--verify') + 1]))
        so = sorted(map(tuple, old)); sn = sorted(map(tuple, [x for x in rows if x[0] <= max(o[0] for o in old)]))
        print('verify against', len(old), 'old clocks:', 'MATCH' if so == sn else 'MISMATCH (%d vs %d)' % (len(so), len(sn)))
        if so != sn:
            print(sorted(set(so) - set(sn))[:5], sorted(set(sn) - set(so))[:5])
if __name__ == '__main__': main(sys.argv)
