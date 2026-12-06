"""Exact finite check of the truncation identity used in notes/KUMMER_ONE_SIDED_LOWER_BOUND_2026-11-28.md:
for a finite abelian 2-group Q and u in Q, with n_k = |Q/2^k Q|, B_(2^n) = n_n 1[u in 2^n Q],
   W 1[exp Q <= 2^n] = B_(2^n) 1[n_(n+1) = n_n],     W = |Q| 1[u = 0],
and the truncations W^(n) increase to W (n >= log2 exp Q).  Level-(n+1) data only."""
import random
from math import gcd, prod

def nk(ns, k):            # |Q / 2^k Q| for Q = prod Z/ns
    return prod(gcd(2 ** k, n) for n in ns)

def in_dQ(ns, u, k):
    return all(x % gcd(2 ** k, n) == 0 for x, n in zip(u, ns))

random.seed(3)
cnt = 0
for _ in range(20000):
    rank = random.randint(1, 4)
    ns = tuple(2 ** random.randint(0, 5) for _ in range(rank))
    u = tuple(random.randrange(n) for n in ns)
    I = prod(ns)
    W = I if all(x == 0 for x in u) else 0
    expo = max(ns)
    prev = 0
    for n in range(0, 8):
        B = nk(ns, n) if in_dQ(ns, u, n) else 0
        trunc_formula = B if nk(ns, n + 1) == nk(ns, n) else 0
        trunc_def = W if expo <= 2 ** n else 0
        assert trunc_formula == trunc_def, (ns, u, n)
        assert trunc_def >= prev and trunc_def <= W
        prev = trunc_def
    assert prev == W
    cnt += 1
print("truncation identity and monotone convergence ok on", cnt, "random (Q,u)")
print("PASS")
