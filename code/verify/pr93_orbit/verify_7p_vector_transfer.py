# Observed runtime about 0.63 s with assertions enabled (python-flint).
"""Vector transfer at 7P, PR #93. AI-assisted with ChatGPT.
Python 3.10+, python-flint (tested 0.9.0), assertions enabled.
"""
from fractions import Fraction as Q
from itertools import product
from math import gcd, prod
from flint import fmpz

if not __debug__:
    raise RuntimeError("Enable assertions")


def check():
    x = y = Q(1)
    for j in range(1, 7):
        slope = Q(1,2) if j == 1 else (y-1)/(x-1)
        x = slope*slope+1-x
        y = slope*(1-x)-1
    t = 1-x
    u, v = t.as_integer_ratio()
    A, B = (1-t*t)/(1+t*t), 2*t/(1+t*t)
    c = 144-6*B/A
    d = c**3+4*A*c-8*B
    L = d.numerator*d.denominator//64
    D = 2*u*v*(v*v-u*u)
    N = abs(u**6-30*u**4*v*v-24*u*u*v**4-v**6)
    primes = [2479847, 6272027, 346414885467478394713, 1504836637469463028067]
    factors = {3:1, 5:1, 1153:1, 39023:1, 53302489:1, 546262091161:1,
               53346345974059387:1, 943999845506156810996841118955317:1,
               113:6, 353:6, 2239:3, 603521:3, 1476087601:2}
    assert all(fmpz(p).is_prime() for p in primes+list(factors))
    assert prod(primes) == N and gcd(N,L) == 1 and N % 767397887
    assert d.numerator*d.denominator == 64*prod(p**j for p,j in factors.items())
    assert [p for p in primes if pow(D,(p-1)//2,p)==1] == primes[2:]
    twist = sorted(p for p,j in factors.items() if j % 2 and p % 4 == 3)
    assert twist == [3, 2239, 39023, 53346345974059387]
    H = prod(twist)
    M = N*H
    e = H*pow(H,-1,N)
    b = (1+(D-1)*e) % M
    assert e*e % M == e and e % N == 1 and e % H == 0
    assert b % N == D and b % H == 1
    print("t, H, M, e, b", t, H, M, e, b)

    def add(x,y,a,m):
        return (x+y)*(1-3*x*y*pow(2*a,-1,m)) % m

    def lift(x):
        return x*e % M

    a0 = 7058304017724211013801488651993294539519265635813831910
    a1 = 5957483070074282465755117018840643075734606514080101791
    labels = (-1,0,1)
    orig = {(r,s):add(r*a0,s*a1,D,N) for r,s in product(labels, repeat=2)}
    assert len(set(orig.values())) == 9
    Jx = {w:orig[-s,r] for (r,s),w in orig.items()}
    for w in Jx:
        assert (w**3-D*w) % N == 0 and Jx[Jx[w]] == -w % N
        assert lift(w) % N == w and lift(w) % H == 0
        for z in Jx:
            assert lift(add(w,z,D,N)) == add(lift(w),lift(z),b,M)

    extra = [(M//p)*pow(M//p,-1,p) for p in twist]
    def encode(x, coeff):
        return (lift(x)+sum(j*w for j,w in zip(coeff,extra))) % M

    Jz = {}
    for x in Jx:
        for r,s,g,h in product(labels, repeat=4):
            z = encode(x,(r,s,g,h))
            assert (z**3-b*z) % M == 0 and z % N == x
            Jz[z] = encode(Jx[x],(-s,r,-h,g))
    assert len(Jz) == 729 and set(Jz) == set(Jz.values())
    for w in Jz:
        assert Jz[Jz[w]] == -w % M and Jz[w] % N == Jx[w % N]
        for x in Jx:
            assert Jz[add(w,lift(x),b,M)] == add(Jz[w],lift(Jx[x]),b,M)
    for x in Jx:
        assert Jz[lift(x)] == lift(Jx[x])
        assert sum(z % N == x for z in Jz) == 81
    print("Lifted basis", lift(a0), lift(a1))
    print("All 729 rotations and 6561 translations verified")


if __name__ == "__main__":
    check()
