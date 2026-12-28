"""Exact integer replay of short horizontal cycle exclusion.
Archived p,N,d,q are inputs, not a new point-count certificate.
Run: python3 code/verify/pr92_horizontal_cycle_norm_check.py
"""
from math import isqrt

def factor(n):
    out = {}
    l = 2
    while l*l <= n:
        while n % l == 0:
            out[l] = out.get(l, 0) + 1
            n //= l
        l += 1
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out

p, N, d, q = 8961019, 8963090, 10645, 421
assert factor(p) == {p: 1}
assert factor(q) == {q: 1}
assert N == 2*d*q
assert p % q == 34
a = p + 1 - N
D = a*a - 4*p
assert a == -2070 and a % p != 0
assert D == -31559176
assert factor(-D) == {2: 3, 11: 1, 41: 1, 8747: 1}
m = -D//4
assert D == -4*m and (-m) % 4 == 2
assert all(e == 1 for e in factor(m).values())
print("trace", a, "fundamental discriminant", D, "p mod q", p % q)
bounds = []
for k in range(1, 7):
    n = q**k
    B = isqrt(n//m)
    bounds.append(B)
    solutions = []
    for b in range(1, B+1):
        t = n-m*b*b
        x = isqrt(t)
        if x*x == t:
            solutions.append((x,b))
    print(k, B, solutions)
    assert not solutions
assert bounds == [0,0,3,63,1294,26565]
print("SHORT HORIZONTAL CYCLES 1..6: EXCLUDED")
