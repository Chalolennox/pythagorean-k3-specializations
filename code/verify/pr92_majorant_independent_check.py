"""Independent finite check for Addendum 30: the local inequality |A_q| <= A_q + 2 C_q/(l-1)
on random finite abelian l-groups of rank up to 4 (the owner's replay uses rank <= 2 only), and the
pointwise product majorant D_m >= |A_m| for random odd moduli m with two or three prime factors."""
import random
from fractions import Fraction
from math import gcd, prod

def Bd(d, ns, u):
    gs = [gcd(d, n) for n in ns]
    return prod(gs) if all(x % g == 0 for x, g in zip(u, gs)) else 0

def A(q_l, k, ns, u):
    m = q_l ** k
    return Bd(m, ns, u) - Bd(m // q_l, ns, u)

def C(q_l, k, ns):
    z = (0,) * len(ns)
    return Bd(q_l ** k, ns, z) - Bd(q_l ** (k - 1), ns, z)

random.seed(7)
n_checked = 0
for _ in range(20000):
    l = random.choice([3, 5, 7, 11, 13])
    rank = random.randint(1, 4)
    ns = tuple(l ** random.randint(0, 4) for _ in range(rank))
    u = tuple(random.randrange(n) for n in ns)
    k = random.randint(1, 5)
    a, c = A(l, k, ns, u), C(l, k, ns)
    D = a + Fraction(2 * c, l - 1)
    assert abs(a) <= D, (l, k, ns, u, a, c)
    n_checked += 1
print("local inequality ok on", n_checked, "random (l-group, u, level) triples")

primes = [3, 5, 7, 11, 13]
cnt = 0
for _ in range(5000):
    ls = random.sample(primes, random.randint(2, 3))
    ns = tuple(prod(l ** random.randint(0, 3) for l in ls) * random.choice([1, 1, 3, 5]) for _ in range(random.randint(1, 3)))
    u = tuple(random.randrange(n) for n in ns)
    ks = [random.randint(1, 3) for _ in ls]
    Am = prod(A(l, k, ns, u) for l, k in zip(ls, ks))
    Dm = prod(A(l, k, ns, u) + Fraction(2 * C(l, k, ns), l - 1) for l, k in zip(ls, ks))
    # Moebius form of A_m as sum over d | m
    m = prod(l ** k for l, k in zip(ls, ks))
    mob = sum((-1) ** bin(mask).count("1") * Bd(m // prod(l for i, l in enumerate(ls) if mask >> i & 1), ns, u)
              for mask in range(1 << len(ls)))
    assert Am == mob and abs(Am) <= Dm
    cnt += 1
print("product majorant and Moebius identity ok on", cnt, "random composite cases")
print("PASS")
