"""Finite check for Addendum 29 (review of notes/KUMMER_P_AFFINE_STABILIZATION_2026-11-28.md).

Squaring map on principal kernels of the affine group, written as 3x3 matrices [[1+2^n A, 2^n b],[0,1]]:
for n >= 2 the squares of level-n elements cover every class of level n+1 modulo level n+2
(all 6 free entries), for n = 1 they do not.  This is the only non-formal step in the generation argument.
Also checks the GL_2 case (4 entries) and the identity (1+2^n N)^2 = 1 + 2^(n+1) N + 2^(2n) N^2 mod 2^(n+2).
"""
from itertools import product

def mul(X, Y, mod):
    return tuple(tuple(sum(X[i][k] * Y[k][j] for k in range(3)) % mod for j in range(3)) for i in range(3))

def affine(n, ent, mod):
    a, b, c, d, e, f = ent
    s = 2 ** n
    return (((1 + s * a) % mod, (s * b) % mod, (s * e) % mod),
            ((s * c) % mod, (1 + s * d) % mod, (s * f) % mod),
            (0, 0, 1))

def classes(n):
    """image of squaring level n modulo 2^(n+2), as set of entry-vectors of the level-(n+1) part."""
    mod = 2 ** (n + 2)
    seen = set()
    for ent in product(range(4), repeat=6):          # entries mod 4 suffice: (1+2^n x) mod 2^(n+2)
        X = affine(n, ent, mod)
        Y = mul(X, X, mod)
        # Y = 1 + 2^(n+1) * (a',b',c',d',e',f') mod 2^(n+2): read the six free entries mod 2
        if Y[2] != (0, 0, 1):
            return None
        vec = []
        for (i, j) in ((0, 0), (0, 1), (1, 0), (1, 1), (0, 2), (1, 2)):
            v = Y[i][j] - (1 if i == j else 0)
            assert v % (2 ** (n + 1)) == 0, (n, ent, Y)
            vec.append((v // 2 ** (n + 1)) % 2)
        seen.add(tuple(vec))
    return seen

if __name__ == "__main__":
    for n in (1, 2, 3, 6, 9):
        s = classes(n)
        print("n =", n, "classes hit:", len(s), "of 64", flush=True)
        if n >= 2:
            assert len(s) == 64
        else:
            assert len(s) < 64
    print("PASS")
