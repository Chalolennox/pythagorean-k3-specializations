# Observed runtime about 0.52 s with assertions enabled (SymPy).
"""Order readings and internal ternary rotations. Python 3.10+, SymPy.
AI-assisted with ChatGPT. Run with assertions.
"""
from fractions import Fraction
from itertools import product
from math import isqrt, lcm, prod
from pathlib import Path
import json
from verify_both_norm_ranks import prime

if not __debug__:
    raise RuntimeError("Enable assertions")


def sextic(t):
    return t**6 - 30*t**4 - 24*t*t - 1


def mul(z, w, m, p):
    x,y = z
    a,b = w
    return ((x*a-m*y*b) % p, (x*b+y*a) % p)


def power(z, k, m, p):
    r = (1,0)
    while k:
        if k % 2:
            r = mul(r,z,m,p)
        z = mul(z,z,m,p)
        k //= 2
    return r


def read(g, m, L, p):
    assert (g[0]**2+m*g[1]**2) % p
    h = p - (1 if pow(-m,(p-1)//2,p) == 1 else -1)
    if h % 3:
        return 0
    x,y = power(g,h//3,m,p)
    assert x and power((x,y),3,m,p)[1] == 0
    return y*pow(x,-1,p)*m*L % p


def values(t,p):
    assert sextic(t) % p == 0
    gamma = 2*t*(1-t*t) % p
    assert pow(gamma,(p-1)//2,p) == 1
    m = gamma*pow(3,-1,p) % p
    a = read((1,9*t*pow((t*t-1)**2,-1,p)),m,1,p)
    b = read((1,3*pow(1-t,-1,p)),m,1,p)
    assert all(z*(z*z-gamma) % p == 0 for z in (a,b))
    return a,b


def orbit(p,d,k):
    assert prime(p)
    x = y = 1
    for i in range(1,d):
        assert (y*y-x**3+2*x*x-2*x) % p == 0
        if i == k:
            t = (1-x) % p
        if i == d-1:
            assert (x,y) == (1,p-1)
            break
        slope = pow(2,-1,p) if i == 1 else (y-1)*pow(x-1,-1,p) % p
        x = (slope*slope+1-x) % p
        y = (slope*(1-x)-1) % p
    return t


def returns():
    for k,p in [(2,7),(3,1471)]:
        assert prime(p)
        assert (1-30*k**2-24*k**4-k**6) == (-567 if k==2 else -2942)
        assert pow(1+pow(k,-1,p),(p-1)//2,p) == p-1
    rows = [(83,39,23,51,63,0),(197,92,59,34,0,121),
            (307,163,37,268,241,66),(1319,654,245,934,1292,1292),
            (823,426,215,816,0,0)]
    for p,d,k,t,a,b in rows:
        assert orbit(p,d,k) == t
        assert values(t,p) == (a,b)
    for count,start,step in [(2,335,3588),(4,4729319,63747996),
                             (5,4467089039,4526107716)]:
        assert step == lcm(*(r[1] for r in rows[:count]))
        assert all(start % d == k for p,d,k,*rest in rows[:count])
    print("Verified return classes and normalized readings:",rows)


def seven(entries):
    x = y = Fraction(1)
    for n in range(1,7):
        l = Fraction(1,2) if n == 1 else (y-1)/(x-1)
        x = l*l + 1-x
        y = l*(1-x) - 1
    u,v = (1-x).as_integer_ratio()
    assert u < -v
    a,b,c = map(isqrt,(v-u,v,u*u+v*v))
    assert (a*a,b*b,c*c) == (v-u,v,u*u+v*v)
    ps = list(map(int,next(r for r in entries if r["orbit"]=="nP" and r["n"]==7)["primes"]))
    N = abs(u**6-30*u**4*v*v-24*u*u*v**4-v**6)
    assert prod(ps)==N and len(set(ps))==len(ps) and all(prime(p) for p in ps)
    eligible = []
    for p in ps:
        t = u*pow(v,-1,p) % p
        if pow(2*t*(1-t*t),(p-1)//2,p) != 1:
            continue
        m1,m2 = -2*u,6*u*(v+u)
        L1 = (u*u-v*v)**2*pow(9*u*b*c,-1,p)%p
        L2 = a*b*pow(3,-1,p)%p
        A,B = values(t,p)
        assert read((c,b),m1,L1,p) == A*v*v%p
        assert read((a*b,1),m2,L2,p) == B*v*v%p
        h = p-(1 if pow(-m1,(p-1)//2,p) == 1 else -1)
        depth = 0
        while h % 3 == 0:
            depth += 1
            h //= 3
        eligible.append((p,depth,A,B))
    assert len(eligible)==2
    eligible.sort()
    (p,d,A,B),(q,e,C,D) = eligible
    assert d==1 and e==2 and A and C and (A+B)%p==0 and C==D
    print("7P eligible pairs:",eligible)


def rotate(z):
    x,y,u,v = z
    return -y,x,v,-u


def check_rotation():
    assert rotate((1,0,1,1)) == (0,1,1,-1)
    for mode in ("axes","diagonals","all"):
        vals = (-1,0,1)
        V = list(product(*([vals,vals] if mode != "diagonals" else [(0,),(0,)]),
                         *([vals,vals] if mode != "axes" else [(0,),(0,)])))
        assert set(map(rotate,V)) == set(V)
        assert all(rotate(rotate(z)) == tuple(-a for a in z) for z in V)
        print(mode,len(V),"points")


if __name__ == "__main__":
    returns()
    check_rotation()
    path = Path(__file__).resolve().parents[3]/"data/factorizations.json"
    seven(json.loads(path.read_text())["entries"])
