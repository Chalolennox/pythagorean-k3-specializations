"""Exact p-adic reflection floor certificate (PR93 section 33).
Standard-library Python. No rational orbit coordinates at giant indices.
"""
from math import gcd
p, r = 307, 163
s, ell = 3872025, 7743563

def xd(A, M):
    X, Z = A
    return ((X*X-2*Z*Z)**2 % M, 4*X*Z*(X*X-2*X*Z+2*Z*Z) % M)

def xa(A, B, M):
    X, Z = A
    Y, W = B
    return ((X*Y-2*Z*W)**2 % M, (X*W-Y*Z)**2 % M)

def tmod(n, M):
    A, B = (1, 0), (1, 1)
    for bit in bin(n)[2:]:
        S = xa(A, B, M)
        A, B = (xd(A, M), S) if bit == "0" else (S, xd(B, M))
        assert gcd(gcd(*A), M) == 1 and gcd(gcd(*B), M) == 1
    X, Z = A
    return (1-X*pow(Z, -1, M)) % M

def D(t):
    return t**6-30*t**4-24*t*t-1

def crt(a, M, b, N):
    assert gcd(M, N) == 1
    return (a+M*((b-a)*pow(M, -1, N) % N)) % (M*N)

def lift(n, base, K):
    m = base
    for k in range(1, K):
        M = p**(k+1)
        step = r*p**(k-1)
        T, T1 = tmod(m, M), tmod(m+step, M)
        assert (T1-T) % p**k == 0
        der = ((T1-T)//p**k) % p
        assert der
        val = (T+tmod(n, M)) % M
        assert val % p**k == 0
        m += step*((-val//p**k)*pow(der, -1, p) % p)
        assert (tmod(m, M)+tmod(n, M)) % M == 0
    return m

if __name__ == "__main__":
    assert gcd(r*p, s*ell) == 1
    A, B = tmod(3, p*p), tmod(23, p*p)
    dA = (tmod(3+r, p*p)-A) % (p*p)//p
    dB = (tmod(23+r, p*p)-B) % (p*p)//p
    print("derivatives", dA, dB, "ratio", -dA*pow(dB, -1, p) % p)
    assert (-dA*pow(dB, -1, p)) % p == 218
    for K in range(1, 9):
        a = lift(3, 23, K)
        N, M = r*p**(K-1), s*ell**(K-1)
        m = crt(a, N, 3, M)
        assert (tmod(m, p**K)+tmod(3, p**K)) % p**K == 0
        assert (tmod(m, ell**K)-tmod(3, ell**K)) % ell**K == 0
        if K >= 2:
            for prime in (p, ell):
                assert D(tmod(m, prime**2)) % prime**2 == D(tmod(3, prime**2)) % prime**2
        print(K, "a", a, "m", m, "modulus", N*M)
    for u in (0, 1, 2, 7, 43, 307, 308, 1638, 94248):
        n = 3+r*u
        for K in (2, 3, 5):
            a = lift(n, 23, K)
            b = lift(a, 3, K)
            assert (b-n) % (r*p**(K-1)) == 0
    print("27 round trips PASS")
