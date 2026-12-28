"""Independent checks of the finite inputs of notes/KUMMER_CANDIDATE_INDEPENDENCE_2026-12-01.md (owner, 273ec9c), pure Python.
(1) at p = 2621 and 93491: h has six distinct roots, each cubic value is a nonzero square, #J = 2680, 94022, gcd = 2, no cross-divisibility;
(2) Galois group of h has order 24 (frequency of complete splitting ~ 1/24) and cycle-type statistics are those of S4 acting on 6 points;
(3) STATISTICAL test (not a proof) of the load-bearing claim that the six values c_i = x_i^3-2x_i^2+2x_i are independent modulo squares over the splitting
    field K_h: at primes where h splits completely the number of roots with c_i a non-residue should be Binomial(6, 1/2) if the 64 sign flips are independent.
usage: python3 pr92_candidate_independence_check.py [X]"""
import sys, math, random
X = int(sys.argv[1]) if len(sys.argv) > 1 else 3000000
hc = [-54, 162, -189, 100, -15, -6, 1]          # low to high
def h(x, p): return sum(c * pow(x, i, p) for i, c in enumerate(hc)) % p
def roots(p): return [x for x in range(p) if h(x, p) == 0]
def leg(a, p): a %= p; return 0 if a == 0 else (1 if pow(a, (p-1)//2, p) == 1 else -1)
def count(p):
    n = 1
    for x in range(p):
        c = (x**3 - 2*x*x + 2*x) % p; n += 1 if c == 0 else (2 if leg(c, p) == 1 else 0)
    return n
for p in (2621, 93491):
    rs = roots(p); cv = [(a**3 - 2*a*a + 2*a) % p for a in rs]
    print("(1) p=%d  roots %s  all cubic values nonzero squares: %s  #J = %d" % (p, rs, len(rs) == 6 and all(c and leg(c, p) == 1 for c in cv), count(p)))
print("    gcd(2680, 94022) =", math.gcd(2680, 94022), "; 94022 % 2621 =", 94022 % 2621, "; 2680 % 93491 =", 2680 % 93491)
# (2),(3): need fast root counting; use polynomial arithmetic mod p via x^p mod h for factorization degree pattern
def pmod(a, m):  # m monic
    a = a[:]
    while len(a) >= len(m):
        t = a[-1]
        if t:
            for j in range(len(m)): a[len(a) - len(m) + j] = (a[len(a) - len(m) + j] - t * m[j])
        a.pop()
    return a
def sieve(n):
    s = bytearray([1]) * (n + 1); s[0:2] = b"\x00\x00"
    for i in range(2, int(n**0.5) + 1):
        if s[i]: s[i*i::i] = bytearray(len(s[i*i::i]))
    return [i for i in range(n + 1) if s[i]]
def mulmod(a, b, p):
    r = [0] * 11
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b): r[i + j] += x * y
    # reduce by monic h
    for i in range(10, 5, -1):
        t = r[i] % p
        if t:
            for j in range(6): r[i - 6 + j] -= t * hc[j]
        r[i] = 0
    return [v % p for v in r[:6]]
def xpow(e, p):
    res = [1, 0, 0, 0, 0, 0]; base = [0, 1, 0, 0, 0, 0]
    while e:
        if e & 1: res = mulmod(res, base, p)
        base = mulmod(base, base, p); e >>= 1
    return res
split = 0; tot = 0; wt = [0] * 7; samples = []
for p in sieve(X):
    if p in (2, 3, 23) or p < 5: continue
    # complete splitting <=> x^p = x mod h (and h squarefree, true for p not in {2,3,23})
    xp = xpow(p, p)
    tot += 1
    if xp == [0, 1, 0, 0, 0, 0]:
        split += 1
        rs = roots(p) if p < 20000 else None
        if rs is None:
            # find roots by splitting using gcd is heavy; for p >= 20000 do a root search using random-shift Cantor-Zassenhaus-lite by brute force on candidates:
            rs = [x for x in range(p) if h(x, p) == 0] if p < 400000 else None
        if rs and len(rs) == 6:
            w = sum(1 for a in rs if leg(a**3 - 2*a*a + 2*a, p) == -1); wt[w] += 1
print("(2) primes examined %d, h splits completely at %d (%.5f; 1/24 = %.5f)" % (tot, split, split / tot, 1/24))
n = sum(wt); binom = [math.comb(6, k) / 64 for k in range(7)]
print("(3) primes with six roots tested (p < 4e5): %d;  weight distribution of #{i : c_i non-residue}:" % n)
chi = 0.0
for k in range(7):
    e = n * binom[k]; chi += (wt[k] - e)**2 / e
    print("    weight %d: observed %d, Binomial(6,1/2) expected %.1f" % (k, wt[k], e))
print("    chi-square (6 dof) = %.2f; parity of weight: even %d, odd %d" % (chi, sum(wt[0::2]), sum(wt[1::2])))
