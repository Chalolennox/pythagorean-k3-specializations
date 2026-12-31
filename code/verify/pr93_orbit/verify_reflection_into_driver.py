"""Exact checks for reflection_into_driver.md. Python 3.10+, no dependencies.
AI-assisted with ChatGPT. Run with assertions enabled.
"""
from fractions import Fraction
from math import gcd, isqrt, prod

if not __debug__:
    raise RuntimeError("Enable assertions")


def small_prime(p):
    assert 2 <= p < 12_000_000_000
    assert all(p % d for d in range(2, isqrt(p) + 1))


def lucas(p, a, qs):
    # Prove that a has order p-1 in the residue unit group.
    assert prod(qs) == p-1 and pow(a, p-1, p) == 1
    for q in set(qs):
        small_prime(q)
        assert pow(a, (p-1)//q, p) != 1


def test(t):
    return (1-t)*(1+t*t)


def spaces(t, primes):
    u, v = t.as_integer_ratio()
    N = abs(u**6-30*u**4*v**2-24*u*u*v**4-v**6)
    for q in (2, 3):
        while N % q == 0:
            N //= q
    assert prod(primes) == N and len(set(primes)) == len(primes)
    D = 2*u*v*(v*v-u*u)
    assert gcd(D, N) == 1
    return tuple([p for p in primes if pow(s*D, (p-1)//2, p) == 1]
                 for s in (1, -1))


def add(A, B, p):
    if A is None:
        return B
    if B is None:
        return A
    x, y = A
    z, w = B
    if x == z and (y+w) % p == 0:
        return None
    m = ((3*x*x-4*x+2)*pow(2*y, -1, p) if x == z
         else (w-y)*pow(z-x, -1, p)) % p
    X = (m*m+2-x-z) % p
    return X, (m*(x-X)-y) % p


def multiple(n, p):
    R, A = None, (1, 1)
    while n:
        if n % 2:
            R = add(R, A, p)
        A = add(A, A, p)
        n //= 2
    return R


for p in (19, 23, 197, 20873, 62653, 238858259):
    small_prime(p)
assert [test(t) % 19 for t in (2, -2)] == [14, 15]
assert all(pow(test(t), 9, 19) == 18 for t in (2, -2))
assert test(163) % 197 == 110 and pow(110, 98, 197) == 196
assert -7*pow(6, -1, 197) % 197 == 163
assert -7*pow(6, -1, 19) % 19 == 2

u, v = 6664, 43341
c = Fraction(u, v)
L = 2553511248073562429309
lucas(L, 2, [2, 2, 17, 1129, 15351239, 2166663601])
assert spaces(c, [197, 20873, L]) == ([197, 20873], [197, 20873])
assert v % 3 == 0 and v % 9 and gcd(u, v) == 1
D = 2*u*v*(v*v-u*u)
for p, r, h, point, root, i in [
        (197, 92, 33, (164, 49), 79, 14),
        (20873, 5171, 1749, (10566, 17564), 87, 3425)]:
    assert multiple(r, p) is None and multiple(h, p) == point
    assert 436113 % r == h and 475732 % r == 0
    assert (u*pow(v, -1, p) - (point[0]-1)) % p == 0
    assert (root**2-D) % p == 0 and (i*i+1) % p == 0
    assert len({i*z % p for z in (0, root, -root)}) == 3
    for z in (0, root, -root):
        assert ((i*z)**3 + D*(i*z)) % p == 0
assert 92*5171 == 475732 and gcd(92, 5171) == 1

# The other branch, t(7P+T) = 1 - 2/x(7P).
x = y = Fraction(1)
for n in range(2, 8):
    m = Fraction(1, 2) if n == 2 else (y-1)/(x-1)
    x = m*m+1-x
    y = m*(1-x)-1
t = 1-2/x
assert t == Fraction(1351283519, 1591132321)
assert test(t) == Fraction(32329270637102, 63468677152369)**2
z = test(-t)
assert z.denominator % 2 and (z.numerator & -z.numerator) == 64
assert (z.numerator//64*z.denominator) % 8 != 1
a, b = 138886167672809043791, 210834378622780780591
lucas(a, 26, [2, 5, 2863107983, 4850888213])
lucas(b, 3, [2, 3, 3, 5, 19, 19, 29, 29, 659, 11708743889])
assert spaces(t, [23, 62653, 238858259, a, b]) == ([238858259, b], [23, a])
print("PASS: reflected seed, two congruences and translated-branch example")
