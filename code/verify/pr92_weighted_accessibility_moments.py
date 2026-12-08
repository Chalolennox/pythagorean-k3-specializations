"""The owner's proposed next experiment (notes/KUMMER_WEIGHTED_ACCESSIBILITY_2026-12-01.md): for s in {1/8,1/4,1/2,3/4,7/8} and prime decades (10^(j-1), 10^j],
A_s = (1/pi) sum_p k_p I_p^(1+s)  (accessible coordinates, I_p = N_p/d_p)   versus   B_s = (1/pi) sum_p n_p I_p^s  (eligible coordinates; the uniform-candidate model predicts A_s ~ B_s),
pi = number of good primes (5 <= p <= 10^7, p != 23) in the decade.  Also the empirical growth exponent theta_j = log10(A_j / A_(j-1)) to be compared with s (theta < s suffices for diagonal summability)
and the share of the largest single prime in each sum.  Input: notes/data/pr92_active_order_eligible_primes_1e7.tsv (p d c N n)."""
import math, collections
rows = [tuple(map(int, l.split())) for l in open("notes/data/pr92_active_order_eligible_primes_1e7.tsv")]
def sieve(n):
    s = bytearray([1]) * (n + 1); s[0:2] = b"\x00\x00"
    for i in range(2, int(n**0.5) + 1):
        if s[i]: s[i*i::i] = bytearray(len(s[i*i::i]))
    return s
sv = sieve(10**7); good = collections.Counter()
for p in range(5, 10**7 + 1):
    if sv[p] and p != 23: good[int(math.ceil(math.log10(p)))] += 1
dec = lambda p: int(math.ceil(math.log10(p)))
S = [1/8, 1/4, 1/2, 3/4, 7/8]
A = {s: collections.defaultdict(float) for s in S}; B = {s: collections.defaultdict(float) for s in S}; top = {s: collections.defaultdict(float) for s in S}
for p, d, c, N, n in rows:
    I = N / d; j = dec(p)
    for s in S:
        if c: a = c * I ** (1 + s); A[s][j] += a; top[s][j] = max(top[s][j], a)
        B[s][j] += n * I ** s
print("good primes per decade:", dict(sorted(good.items())))
print("%6s %5s  %12s %12s %7s  %9s  %s" % ("s", "dec", "A_s", "B_s", "A/B", "max share", "theta = log10(A_j/A_(j-1))"))
for s in S:
    prev = None
    for j in range(3, 8):
        a = A[s][j] / good[j]; b = B[s][j] / good[j]; th = "" if prev is None or prev == 0 else "%.2f" % math.log10(a / prev)
        print("%6.3f 10^%d  %12.4f %12.4f %7.3f  %9.3f  %s" % (s, j, a, b, a / b if b else float('nan'), top[s][j] / A[s][j] if A[s][j] else 0, th)); prev = a
    print()
print("s versus last two measured theta (decades 6 and 7): theta < s needed for the owner's sufficient condition")
for s in S:
    t = [math.log10((A[s][j] / good[j]) / (A[s][j-1] / good[j-1])) for j in (6, 7)]
    print("  s=%.3f  theta_6 = %.2f  theta_7 = %.2f" % (s, t[0], t[1]))
