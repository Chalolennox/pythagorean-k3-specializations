"""Independent finite checks of claims in notes/KUMMER_FRACTIONAL_MOMENTS_2026-11-29.md,
notes/KUMMER_ORDER_HEIGHT_BARRIERS_2026-11-29.md and notes/KUMMER_ODD_SUPPORT_AVERAGE_CHEBOTAREV_2026-11-28.md.
Exact checks except part 2 (Monte Carlo with a stated tolerance). No arithmetic or Galois-image input."""
import itertools, math, random
from fractions import Fraction
random.seed(11)

def primes_upto(n):
    s = bytearray([1])*(n+1); s[0:2] = b"\0\0"
    for i in range(2, int(n**.5)+1):
        if s[i]: s[i*i::i] = bytearray(len(s[i*i::i]))
    return [i for i in range(n+1) if s[i]]
PR = primes_upto(5000)
def factor(n):
    f = {}
    for q in PR:
        if q*q > n: break
        while n % q == 0: f[q] = f.get(q, 0)+1; n //= q
    if n > 1: f[n] = f.get(n, 0)+1
    return f
def J(s, m):
    r = m**s
    for q in factor(m): r *= (1 - q**(-s))
    return r

# 1. Jordan-type identity sum_{m|n} J_s(m) = n^s
for s in (0.3, 0.7, 1.5):
    for n in range(1, 1500):
        t = sum(J(s, m) for m in range(1, n+1) if n % m == 0)
        assert abs(t - n**s) < 1e-8*n**s, (s, n)
print("1. Jordan identity ok")

# 2. additive Haar 2x3 cokernel moment: E I^s = (1-q^-3)(1-q^-2)/((1-q^(s-3))(1-q^(s-2))), q=3,5; Monte Carlo
def vq(x, q, cap):
    if x == 0: return cap
    v = 0
    while x % q == 0 and v < cap: x //= q; v += 1
    return v
for q, s, N in ((3, 0.5, 200000), (5, 0.8, 200000), (3, 1.2, 200000)):
    K = 9; mod = q**K; tot = 0.0; tot2 = 0.0
    for _ in range(N):
        a = [[random.randrange(mod) for _ in range(3)] for _ in range(2)]
        minors = [(a[0][i]*a[1][j] - a[0][j]*a[1][i]) % mod for i, j in ((0, 1), (0, 2), (1, 2))]
        v = min(vq(m, q, K) for m in minors)
        x = q**(s*v); tot += x; tot2 += x*x
    mean = tot/N; sd = math.sqrt(max(tot2/N - mean*mean, 0)/N)
    exact = (1-q**-3)*(1-q**-2)/((1-q**(s-3))*(1-q**(s-2)))
    assert abs(mean-exact) < 5*sd + 1e-3, (q, s, mean, exact, sd)
    print("2. q=%d s=%.1f MC %.5f exact %.5f (sd %.5f)" % (q, s, mean, exact, sd))

# 3. exact Haar moments of F_q = C_q/(q-1) on GL2(F_q) x F_q^2:  E F = mu, E F^2 = mu + q(q+1) r, Var F = mu
def rank_mod(rows, q):
    rows = [r[:] for r in rows]; rk = 0
    for c in range(len(rows[0])):
        piv = next((i for i in range(rk, len(rows)) if rows[i][c] % q), None)
        if piv is None: continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        inv = pow(rows[rk][c], -1, q)
        rows[rk] = [x*inv % q for x in rows[rk]]
        for i in range(len(rows)):
            if i != rk and rows[i][c] % q:
                f = rows[i][c]; rows[i] = [(x - f*y) % q for x, y in zip(rows[i], rows[rk])]
        rk += 1
    return rk
for q in (3, 5, 7):
    cnt = 0; s1 = Fraction(0); s2 = Fraction(0)
    for g in itertools.product(range(q), repeat=4):
        if (g[0]*g[3]-g[1]*g[2]) % q == 0: continue
        for a in itertools.product(range(q), repeat=2):
            M = [[(g[0]-1) % q, g[1], a[0]], [g[2], (g[3]-1) % q, a[1]]]
            rho = 2 - rank_mod(M, q)
            F = Fraction(q**rho - 1, q - 1)
            cnt += 1; s1 += F; s2 += F*F
    mu = Fraction(1, q*(q-1)); r = Fraction(1, q*q * q*(q-1)**2*(q+1))
    assert s1/cnt == mu, (q, s1/cnt, mu)
    assert s2/cnt == mu + q*(q+1)*r, (q,)
    var = s2/cnt - (s1/cnt)**2
    print("3. q=%d  E F = mu ok, E F^2 = mu+q(q+1)r ok, Var = %s, mu = %s, Var - mu = %s" % (q, var, mu, var - mu))

# 4. covering lemma: number of divisors of m in (D/2, D] is <= 2m/D and their squares sum <= 4 m^2
for D in range(2, 130):
    for m in range(1, 700):
        ds = [n for n in range(D//2 + 1, D+1) if 2*n > D and m % n == 0]
        if ds:
            assert len(ds) <= 2*m/D + 1e-9, (D, m, ds)
            assert sum(n*n for n in ds) <= 4*m*m, (D, m, ds)
print("4. covering lemma ok (D<130, m<700)")

# 5. collision count: sum_{k<M} (M-k) 1[d | k] >= M^2/(2d) for M >= 2d
for d in range(1, 120):
    for M in range(2*d, 6*d+7):
        t = sum(M-k for k in range(0, M, d))
        assert t >= M*M/(2*d), (d, M)
print("5. collision count lower bound ok")

# 6. smooth-part greedy product: multiset of primes <= Z with product > L has a sub-multiset product m in (L, L*Z]
for _ in range(20000):
    Z = random.choice([7, 13, 31, 101]); L = random.randrange(2, 5000)
    ps = [q for q in PR if q <= Z]
    ms = [random.choice(ps) for _ in range(random.randrange(1, 14))]
    if math.prod(ms) <= L: continue
    random.shuffle(ms); m = 1
    for q in ms:
        m *= q
        if m > L: break
    assert L < m <= L*Z
print("6. greedy product lemma ok")
print("PASS")
