#!/usr/bin/env python3
"""Test whether zeta_{2^(k+1)} lies in L_k = Q(J[2^k], P/2^k), J: y^2=x^3-2x^2+2x, P=(1,1).

Fact (Weil pairing): sigma in Gal(Qbar/L_k) acts on J[2^(k+1)] by g = 1 + 2^k A (mod 2^(k+1)) and
chi_{2^(k+1)}(sigma) = det g = 1 + 2^k tr(A) (mod 2^(k+1)).  Hence Lambda_k lies in {tr A = 0} iff zeta_{2^(k+1)} in L_k.
By Chebotarev a prime p splits completely in L_k iff J[2^k] in J(F_p) and P in 2^k J(F_p) (p odd, good).
So: among primes splitting completely in L_k, p = 1 + 2^k (mod 2^(k+1)) occurs iff Lambda_k is NOT in the trace-zero hyperplane.

Input: lines "p N s jj" from pr92_split_candidates (p = 1 mod 4, s=v2(N) >= 4, jj = v2 ord P <= s-4).
Usage: pr92_cyclotomic_entanglement_test.py candfile [maxk]
"""
import sys, random
random.seed(1)

def run(p, N, maxk):
    inv = lambda a: pow(a % p, p - 2, p)
    def add(A, B):
        if A is None: return B
        if B is None: return A
        if A[0] == B[0]:
            if (A[1] + B[1]) % p == 0: return None
            lam = (3 * A[0] * A[0] - 4 * A[0] + 2) * inv(2 * A[1]) % p
        else:
            lam = (B[1] - A[1]) * inv(B[0] - A[0]) % p
        x3 = (lam * lam + 2 - A[0] - B[0]) % p
        return (x3, (lam * (A[0] - x3) - A[1]) % p)
    def mul(n, A):
        R = None
        while n:
            if n & 1: R = add(R, A)
            A = add(A, A); n >>= 1
        return R
    def sqrt(a):
        a %= p
        if a == 0: return 0
        if pow(a, (p - 1) // 2, p) != 1: return None
        # Tonelli-Shanks
        q, S = p - 1, 0
        while q % 2 == 0: q //= 2; S += 1
        z = 2
        while pow(z, (p - 1) // 2, p) != p - 1: z += 1
        M, c, t, R = S, pow(z, q, p), pow(a, q, p), pow(a, (q + 1) // 2, p)
        while t != 1:
            i, tt = 0, t
            while tt != 1: tt = tt * tt % p; i += 1
            b = pow(c, 1 << (M - i - 1), p); M = i; c = b * b % p; t = t * c % p; R = R * b % p
        return R
    I = sqrt(p - 1)
    E = [0, (1 + I) % p, (1 - I) % p]
    f = lambda x: (x * x * x - 2 * x * x + 2 * x) % p
    two_tors = [None] + [(e, 0) for e in E]
    def halves(Q):
        if Q is None: return list(two_tors)
        x0, y0 = Q; out = []
        if y0 == 0:
            i = E.index(x0); j, k = [t for t in range(3) if t != i]
            s = sqrt((E[i] - E[j]) * (E[i] - E[k]))
            if s is None: return []
            for sg in {s, (-s) % p}:
                x = (x0 + sg) % p; y = sqrt(f(x))
                if y is None: continue
                for yy in {y, (-y) % p}:
                    R = (x, yy)
                    if add(R, R) == Q: out.append(R)
            return out
        r = [sqrt(x0 - e) for e in E]
        if any(t is None for t in r): return []
        for s1 in (1, -1):
            for s2 in (1, -1):
                for s3 in (1, -1):
                    r1, r2, r3 = s1 * r[0] % p, s2 * r[1] % p, s3 * r[2] % p
                    if r1 * r2 % p * r3 % p != y0: continue
                    x = (x0 + r1 * r2 + r1 * r3 + r2 * r3) % p
                    y = (r1 + r2) * (r1 + r3) % p * (r2 + r3) % p
                    for yy in {y, (-y) % p}:
                        R = (x, yy)
                        if f(x) == yy * yy % p and add(R, R) == Q and R not in out: out.append(R)
        return out
    def exists(Q, k):
        if Q is None or k == 0: return True
        return any(exists(R, k - 1) for R in halves(Q))
    s = 0; m = N
    while m % 2 == 0: m //= 2; s += 1
    # Sylow invariants: a = max exponent of 2-power order seen
    a = 0
    for _ in range(30):
        x = random.randrange(p); y = sqrt(f(x))
        if y is None: continue
        R = mul(m, (x, y)); c = 0
        while R is not None: R = add(R, R); c += 1
        a = max(a, c)
    b = s - a
    Pp = mul(m, (1, 1))
    res = {}
    for k in range(2, maxk + 1):
        if (p - 1) % (1 << k) or b < k: res[k] = False; continue
        res[k] = exists(Pp, k)
    # Extra test (1 Dec evening, owner's note KUMMER_TRACE_ZERO_FINAL): zeta_64 in T_5 L_3 = Q(J[32], P/8)?
    res['T5L3'] = ((p - 1) % 32 == 0 and b >= 5 and exists(Pp, 3))
    return res

def main():
    fn = sys.argv[1]; maxk = int(sys.argv[2]) if len(sys.argv) > 2 else 4
    cnt = {k: [0, 0] for k in range(2, maxk + 1)}  # [p = 1 mod 2^(k+1), p = 1+2^k mod 2^(k+1)]
    ex = {k: [] for k in range(2, maxk + 1)}
    n = 0; t5 = [0, 0]; t5ex = []
    for line in open(fn):
        if line.startswith('SKIP'): continue
        p, N, s, jj = map(int, line.split()); n += 1
        r = run(p, N, maxk)
        if r.pop('T5L3'):
            if p % 64 == 1: t5[0] += 1
            else: t5[1] += 1; t5ex.append(p)
        for k, ok in r.items():
            if ok:
                if p % (1 << (k + 1)) == 1: cnt[k][0] += 1
                else: cnt[k][1] += 1; ex[k].append(p)
    print("candidates", n)
    print(f"Q(J[32], P/8): split completely {sum(t5)}; p=1 mod 64: {t5[0]}; p=33 mod 64: {t5[1]}; examples {t5ex[:5]}")
    for k in cnt:
        print(f"k={k}: split completely in L_k: {sum(cnt[k])}; p=1 mod 2^{k+1}: {cnt[k][0]}; p=1+2^{k} mod 2^{k+1}: {cnt[k][1]}; examples {ex[k][:5]}")
main()
