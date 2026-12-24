"""Independent check for PR #93, notes/vertical_shared_signature_involutions.md.

Written by Claude (a language model), independent of the PR author's scripts.
No human has checked it. Stdlib only, exact integer arithmetic, no floating point.
Runtime: well under 10 seconds.

Checks, by brute force over every residue x mod N:
  (a) S_gamma (componentwise: fix x mod p^e if p | x, else x -> -gamma/x) is an involution;
  (b) #Fix(S_gamma) = prod_{p^e || N} (p^(e-1) + 2*[(-gamma/p) = +1]);
  (c) sign(S_gamma) = (-1)^m, m = #{p | N : (gamma/p) = +1};
  (d) the gcd-based, factorization-free definition (k = bit_length(N), b = gcd(N, x^k),
      c = N/b, fix x mod b, x -> -gamma x^{-1} mod c) agrees with the componentwise one;
  (e) the conjugacy H_s S_gamma H_s^-1 = S_{s^2 gamma} for every unit s;
  (f) the factorization 97543 = 23 * 4241 and Euler criteria for gamma = 168.
It does NOT check: that these parameters arise from the elliptic orbit, the nodal-square
identity, the modulus 767397887 exception, or any claim about recurrence of signs.
It is evidence from Claude, not a human check and not a Certified result.
"""
from math import gcd

def factor(n):
    f = {}; d = 2
    while d * d <= n:
        while n % d == 0: f[d] = f.get(d, 0) + 1; n //= d
        d += 1 if d == 2 else 2
    if n > 1: f[n] = f.get(n, 0) + 1
    return f

def leg(a, p):
    a %= p
    return 0 if a == 0 else (1 if pow(a, (p - 1) // 2, p) == 1 else -1)

def crt(rs, ms):
    t, M = 0, 1
    for r, q in zip(rs, ms):
        t += M * (((r - t) * pow(M, -1, q)) % q); M *= q
    return t

def S_comp(N, g, f):
    ms = [p ** e for p, e in f.items()]; out = []
    for x in range(N):
        rs = []
        for (p, e), q in zip(f.items(), ms):
            xs = x % q
            rs.append(xs if xs % p == 0 else (-g * pow(xs, -1, q)) % q)
        out.append(crt(rs, ms))
    return out

def S_gcd(N, g):
    k = N.bit_length(); out = []
    for x in range(N):
        b = gcd(N, pow(x, k, N)) if N > 1 else 1
        c = N // b
        if c == 1: out.append(x % N); continue
        y = (-g * pow(x, -1, c)) % c
        out.append(crt([x % b, y], [b, c]) if b > 1 else y)
    return out

def sign(P):
    seen = [0] * len(P); s = 1
    for i in range(len(P)):
        if not seen[i]:
            j, l = i, 0
            while not seen[j]: seen[j] = 1; j = P[j]; l += 1
            if l % 2 == 0: s = -s
    return s

assert 23 * 4241 == 97543 and factor(97543) == {23: 1, 4241: 1}
assert pow(168, 11, 23) == 22 and pow(168, 2120, 4241) == 1
cases = [(1,1),(7,2),(49,2),(121,3),(221,5),(539,3),(97543,168),(35,3),(63,5),(1155,2)]
for N, g in cases:
    assert gcd(N, g) == 1 and N % 2 == 1
    f = factor(N); P = S_comp(N, g, f)
    assert all(P[P[x]] == x for x in range(N)), "involution"
    fix = sum(P[x] == x for x in range(N))
    pred = 1
    for p, e in f.items(): pred *= p ** (e - 1) + 2 * (leg(-g, p) == 1)
    m = sum(leg(g, p) == 1 for p in f)
    assert fix == pred, (N, g, fix, pred)
    assert sign(P) == (-1) ** m, (N, g)
    assert S_gcd(N, g) == P, ("gcd definition", N, g)
    units = [s for s in range(1, N) if gcd(s, N) == 1] if N <= 1155 else [2, 3, 5, 168]
    for s in units:
        Q = S_comp(N, (s * s * g) % N, f)
        assert all((s * P[(pow(s, -1, N) * x) % N]) % N == Q[x] for x in range(N)), ("conj", N, g, s)
    print("N=%d gamma=%d #Fix=%d sign=%+d m=%d  OK" % (N, g, fix, sign(P), m))
print("ALL CHECKS PASSED")
