"""Exact arithmetic checks for notes/combined_sextic_reciprocity.md.
Run with Python 3.10+ and SymPy. This checks the Jacobi and twist inputs,
not an independent global root-number implementation.
"""
from fractions import Fraction as Q
from sympy import jacobi_symbol, factorint, legendre_symbol

def plus(P, R, a2, a4):
    if P is None:
        return R
    if R is None:
        return P
    x, y = P
    z, w = R
    if x == z and y == -w:
        return None
    slope = ((3*x*x+2*a2*x+a4)/(2*y) if x == z else (w-y)/(z-x))
    r = slope*slope-a2-x-z
    return r, slope*(x-r)-y

def D(a, b):
    return a**6-30*a**4*b**2-24*a**2*b**4-b**6

def G(a, b):
    return (27*a**6-999*a**4*b**2+2030*a**3*b**3-1365*a**2*b**4
            +312*a*b**5-32*b**6)

def strip(value):
    value = abs(value)
    assert value
    for p in (2, 3):
        while value % p == 0:
            value //= p
    return value

def direct(f, c):
    # Check each local factor, including the even-valuation correction.
    j = correction = split = even = 1
    for p, k in factorint(f).items():
        chi = int(legendre_symbol(c, p))
        assert chi in (-1, 1)
        j *= chi**k
        if chi == 1:
            correction *= -1
            if k % 2 == 0:
                even *= -1
        if p % 4 == 3:
            correction *= (-1)**k
        else:
            split *= (-1)**k
    assert correction == j*split*even
    return j

multipliers = {s*k % 24: s*k for k in (1,5,11,17) for s in (1,-1)}
assert len(multipliers) == 8
for p in (5,11,17):
    assert all(D(i,1)%p for i in range(p))
P, R = (Q(1), Q(1)), (Q(1), Q(-1))
point = image = None
for n in range(1, 73):
    point = plus(point,P,-2,2)
    image = plus(image,R,4,-4)
    x, y = point
    X, Y = image
    assert X == x-2+2/x == (y/x)**2 and Y == y*(1-2/x**2)
    a,b = X.as_integer_ratio()
    h = 2*(a-b)
    g = G(a,b)
    branches = (1-x, 1-2/x)
    f0,ft = [D(*t.as_integer_ratio()) for t in branches]
    assert D(branches[0],1)*D(branches[1],1) == -2*G(X,1)
    m0,mt = strip(f0),strip(ft)
    m = strip(g)
    assert m0*mt == m
    assert g % 8 == (5 if n%2 else 3)
    assert abs(g) == m*3**(4 if n%9 in (4,5) else 3)
    d = multipliers[m%24]*m
    assert d % 24 == 1
    j0 = (-1)**((n%2==0)+(n%3==0))
    j = -1 if n%9 in (2,7) else 1
    jt = j0*j
    assert (jacobi_symbol(h,m0),jacobi_symbol(h,mt),jacobi_symbol(h,m)) == (j0,jt,j)
    if n <= 4:
        assert direct(m0,h) == j0 and direct(mt,h) == jt
    if n <= 18:
        print(n, j0, jt, j)
print('PASS: 72 exact indices, direct prime checks through 4')
