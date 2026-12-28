# Observed runtime about 0.27 s with assertions enabled (standard library).
"""Three-index transfer rotations on the original nP branch. AI-assisted.
Python 3.10+, standard library. Run with assertions enabled.
"""
from fractions import Fraction as Q
from math import gcd, isqrt, prod
from pathlib import Path
import json

if not __debug__:
    raise RuntimeError("Enable assertions")


def invariants(x):
    t = 1-x
    F = t**6-30*t**4-24*t**2-1
    X = 144-12*t/(1-t*t)
    d = X**3+(4*(1-t*t)*X-16*t)/(1+t*t)
    return F, d


def point_table():
    x = y = Q(1)
    table = {}
    for j in range(1, 82):
        table[j] = x,y
        m = Q(1, 2) if j == 1 else (y-1)/(x-1)
        X = m*m+1-x
        x,y = X,m*(x-X)-y
        assert y*y == x*(x*x-2*x+2)
    return table


def eds(table):
    w = {0:0, 1:1, 2:2, 3:3, 4:-20}
    for j in range(5,163):
        k = j//2
        if j%2:
            w[j] = w[k+2]*w[k]**3-w[k-1]*w[k+1]**3
        else:
            value = w[k]*(w[k+2]*w[k-1]**2-w[k-2]*w[k+1]**2)
            assert value%2 == 0
            w[j] = value//2
    for j,(x,y) in table.items():
        assert x.denominator == w[j]**2
        if j%2:
            a,b = isqrt(x.numerator), isqrt(x.denominator)
            c = isqrt(a**4-2*a*a*b*b+2*b**4)
            assert a*a == x.numerator and abs(w[2*j]) == 2*a*b*c
            assert w[j]%4 == (w[2*j]//2)%4 == j%4
            assert a%4 == (1 if w[j]*w[2*j]>0 else 3)


def crt(conditions):
    a,m = 0,1
    for b,d in conditions:
        g = gcd(m,d)
        assert (b-a)%g == 0
        a += m*((b-a)//g*pow(m//g,-1,d//g) % (d//g))
        m *= d//g
    assert all((a-b)%d == 0 for b,d in conditions)
    return a,m


def check_transfer(table):
    conditions = [(6,16)]
    for c,l,p in [(-1,11,79),(1,17,311),(3,29,8999),(5,31,751)]:
        assert p%4 == 3
        for q in [l,p]:
            assert all(q%d for d in range(2,isqrt(q)+1))
        x = table[l][0]
        assert x.numerator%(p*p) == 0 and x.numerator%p**4 != 0
        for k in (3,5):
            f,d = invariants(2/table[k][0])
            assert (f.numerator*f.denominator*d.numerator*d.denominator)%p
        pattern = []
        for j in (0,2,4):
            f,d = invariants(table[l-c+j][0])
            assert f.numerator%p
            e = 0
            while d.denominator%p == 0:
                d *= p
                e += 1
            assert d.numerator%p and e == (3 if abs(j-c)==1 else 0)
            pattern.append(e//3)
        print("transfer",p,pattern)
        conditions.append((l-c,2*l*p))
    return conditions


def sextic_conditions():
    conditions = []
    for j,p,r,h in [(0,307,163,37),(2,1483,761,50),(4,2131,1031,388)]:
        x = y = 1
        for i in range(1,r):
            if i in (h-j,h-j+2,h-j+4):
                f,d = invariants(Q(x))
                assert (d.numerator*d.denominator*f.denominator)%p
                assert (f.numerator%p == 0) == (i==h)
                if i == h:
                    t = 1-x
                    assert pow(2*t*(1-t*t),(p-1)//2,p)==1
            if i == r-1:
                assert (x,y) == (1,p-1)
                break
            m = pow(2,-1,p) if i == 1 else (y-1)*pow(x-1,-1,p)%p
            x = (m*m+1-x)%p
            y = (m*(1-x)-1)%p
        conditions.append((h-j,r))
    return conditions


def main(rows):
    table = point_table()
    eds(table)
    a,m = crt(check_transfer(table)+sextic_conditions())
    print("start and modulus", a,m)
    assert a%16 == 6 and m%16 == 0
    assert all((a+j-s*12930364)%16 for j in (0,2,4) for s in (-1,1))
    G,R = [],[]
    for j in (18,20,22):
        f,d = invariants(table[j][0])
        G.append(1 if f>0 else -1)
        R.append(-1 if d>0 else 1)
    assert G == [-1,1,-1] and R == [-1,-1,1]
    print("real template", G,R)
    data = {r['n']:r for r in rows if r['orbit']=='nP'}
    for start in range(1,6):
        dims = []
        for j in (start,start+2,start+4):
            ps = [] if j==1 else list(map(int,data[j]['primes']))
            x = table[j][0]
            t = 1-x
            f,d = invariants(x)
            assert prod(ps)==abs(f.numerator)
            u,v = t.numerator,t.denominator
            dims.append(sum(pow(2*u*v*(v*v-u*u),(p-1)//2,p)==1 for p in ps))
        print(start, dims, sum(dims))
        assert sum(dims) == [2,4,4,4,3][start-1]


if __name__ == "__main__":
    path = Path(__file__).resolve().parents[3]/"data/factorizations.json"
    main(json.loads(path.read_text())["entries"])
