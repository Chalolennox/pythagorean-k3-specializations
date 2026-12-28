#!/usr/bin/env python3
"""Claude, 2026-12-05, stdlib only.  Independent checks of the archived integer R1 (PR92_R1_exact_archive.zip, notes/REVIEW_R1_...).
Usage: python3 pr92_r1_independent_check.py /path/to/R1.gmp.raw [modcheck|valuations|sieve BOUND]
 modcheck : R1 mod p for completely split primes p (h = D(1-x) has six roots in F_p) computed from the definition
            R1 = Res_x(h, B*phi_599 - A*psi_599^2) = prod over roots of h of F(root) (h monic), by textbook division-polynomial
            recurrences psi_n over the ring F_p[y]/(y^2 - f(x0)) at each root (no reduction modulo h, no normalisation trick).
            B = psi_5391(P)^2, A = B - psi_5390(P) psi_5392(P), P=(1,1).
 valuations: v_2 and v_599 of R1.
 sieve   : R1 mod q for all primes q <= BOUND via block remainders (own implementation)."""
import sys, hashlib
from math import isqrt
def load(path):
    raw = open(path, 'rb').read(); ln = int.from_bytes(raw[:4], 'big', signed=True); assert len(raw) == 4 + abs(ln)
    return int.from_bytes(raw[4:], 'big') * (1 if ln > 0 else -1), hashlib.sha256(raw).hexdigest()
H = [-54, 162, -189, 100, -15, -6, 1]   # h(z) low->high
def hroots(p):
    return [z for z in range(p) if sum(c * pow(z, i, p) for i, c in enumerate(H)) % p == 0]
class Ring:
    """F_p[y]/(y^2 - c): elements (a,b) = a + b y"""
    def __init__(s, p, c): s.p, s.c = p, c
    def mul(s, u, v): p = s.p; return ((u[0] * v[0] + s.c * u[1] * v[1]) % p, (u[0] * v[1] + u[1] * v[0]) % p)
    def sub(s, u, v): return ((u[0] - v[0]) % s.p, (u[1] - v[1]) % s.p)
    def inv(s, u):
        p = s.p; n = (u[0] * u[0] - s.c * u[1] * u[1]) % p; ni = pow(n, -1, p); return (u[0] * ni % p, -u[1] * ni % p)
def make_psi(p, x, y):
    c = (x ** 3 - 2 * x * x + 2 * x) % p
    assert y is None or (y * y - c) % p == 0
    R = Ring(p, c); one = (1, 0); zero = (0, 0); Y = (0, 1)
    P3 = (3 * x ** 4 - 8 * x ** 3 + 12 * x * x - 4) % p
    P4 = (2 * x ** 6 - 8 * x ** 5 + 20 * x ** 4 - 40 * x ** 2 + 32 * x - 16) % p
    memo = {0: zero, 1: one, 2: (0, 2), 3: (P3, 0), 4: (0, 2 * P4 % p)}   # psi_2 = 2y, psi_4 = 2y*P4
    inv2y = R.inv((0, 2))
    def cube(u): return R.mul(u, R.mul(u, u))
    def psi(n):
        if n in memo: return memo[n]
        k = n // 2
        if n % 2:
            v = R.sub(R.mul(psi(k + 2), cube(psi(k))), R.mul(psi(k - 1), cube(psi(k + 1))))
        else:
            t = R.sub(R.mul(psi(k + 2), R.mul(psi(k - 1), psi(k - 1))), R.mul(psi(k - 2), R.mul(psi(k + 1), psi(k + 1))))
            v = R.mul(inv2y, R.mul(psi(k), t))
        memo[n] = v; return v
    return R, psi
def Fval(p, x0, A, B, m=599):
    R, psi = make_psi(p, x0, None)
    pm, pm1, pp1 = psi(m), psi(m - 1), psi(m + 1)
    sq = R.mul(pm, pm); phi = R.sub(R.mul((x0 % p, 0), sq), R.mul(pm1, pp1))
    val = R.sub(R.mul((B % p, 0), phi), R.mul((A % p, 0), sq))
    assert val[1] == 0, 'F should lie in F_p'
    return val[0]
def modcheck(Rv, nprimes=14, pmax=60000):
    print('R1 bits', Rv.bit_length())
    done = 0
    for p in range(7, pmax):
        if any(p % q == 0 for q in range(2, isqrt(p) + 1)) or p == 599: continue
        rts = hroots(p)
        if len(rts) != 6: continue
        # psi at P = (1,1)
        R1_, psi1 = make_psi(p, 1, 1)
        n = 5391
        B = R1_.mul(psi1(n), psi1(n))[0]
        A = (B - R1_.mul(psi1(n - 1), psi1(n + 1))[0]) % p
        tot = 1
        for x0 in rts: tot = tot * Fval(p, x0, A, B) % p
        print('  p=%d roots=%s  independent=%d  archive R1 mod p=%d  %s' % (p, rts, tot, Rv % p, 'MATCH' if tot == Rv % p else 'MISMATCH'))
        assert tot == Rv % p
        done += 1
        if done >= nprimes: break
    print('modcheck: %d completely split primes, all match: PASS' % done)
def valuations(Rv):
    v2 = ((Rv & -Rv).bit_length() - 1)
    v599 = 0; q = 599
    while Rv % q == 0: v599 += 1; q *= 599
    print('v_2(R1) = %d, v_599(R1) = %d' % (v2, v599)); assert (v2, v599) == (538200, 2)
    Cb = Rv.bit_length() - v2 - 2 * 9.2262
    print('bits(R1/(2^v2 599^2)) ~ %.1f (archive: 111076454)' % Cb)
def sieve(Rv, bound):
    s = bytearray([1]) * (bound + 1); s[:2] = b'\0\0'
    for i in range(2, isqrt(bound) + 1):
        if s[i]: s[i * i::i] = bytearray(len(s[i * i::i]))
    ps = [i for i in range(bound + 1) if s[i]]
    hits = []; blk = 3000
    for i in range(0, len(ps), blk):
        chunk = ps[i:i + blk]; M = 1
        for q in chunk: M *= q
        r = Rv % M
        for q in chunk:
            if r % q == 0: hits.append(q)
    print('primes <= %d: %d tested; dividing R1: %s' % (bound, len(ps), hits)); assert hits == [2, 599] or hits == [2, 599][:len(hits)]
if __name__ == '__main__':
    Rv, sh = load(sys.argv[1]); print('SHA256', sh); assert sh == '70cc7f4f6d2fe7cafeb62db2f279275e6a14c17333b2c7e6751ac17d801589d7'
    cmd = sys.argv[2] if len(sys.argv) > 2 else 'modcheck'
    if cmd == 'modcheck': modcheck(Rv)
    elif cmd == 'valuations': valuations(Rv)
    elif cmd == 'sieve': sieve(Rv, int(sys.argv[3]))
