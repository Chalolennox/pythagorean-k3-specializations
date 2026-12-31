"""Exact local certificates for joint_pole_tower.md.
Python 3.10+, standard library, assertions. AI-assisted with ChatGPT.
"""
from math import gcd, isqrt, lcm, prod
from orbit_local import xcoord, combine

if not __debug__:
    raise RuntimeError("Enable assertions")

# Original inert axes (prime, period multiple, hit index).
ROWS = [(1483,761,50), (2131,1031,388), (4003,2003,222),
        (4463,547,18), (5227,2633,1178), (5779,2903,1617),
        (7907,3967,2096), (10987,5477,1605), (11003,5501,382),
        (13763,6959,240), (17387,8641,4631), (3539,1787,1447),
        (6907,1151,1145), (307,163,3)]
POLES = [15825151,8766463,13132351,10003583,21975487,4867711,694207,
         19447679,1924543,244159,4401983,19924159,3424063,47801791]
SIGNS = [-1,-1,-1,1,1,-1,1,1,1,1,1,-1,-1,-1]


def prime(p):
    return p >= 2 and all(p % j for j in range(2, isqrt(p)+1))


def leg(a,p):
    r = pow(a,(p-1)//2,p)
    assert r in (1,p-1)
    return 1 if r == 1 else -1


def witness():
    q = 127
    assert prime(q)
    assert 1+sum(1 + (leg(f,q) if f%q else 0)
                 for x in range(q) for f in [x**3-2*x*x+2*x]) == 112
    assert xcoord(28,q)[1] == 0
    assert xcoord(14,q)[1] and xcoord(4,q)[1]
    assert xcoord(14,q)[0] == 0


def check():
    witness()
    P = [p for p,r,h in ROWS]
    assert len(set(P+POLES)) == 28
    assert all(prime(p) and p>3 and p%4==3 for p in P+POLES)
    R = prod(r for p,r,h in ROWS)
    L = lcm(*(j for j in range(1,8193,2) if gcd(j,R)==1))
    assert gcd(L,R) == 1 and gcd(prod(POLES),R*L)==1
    a,m = 2*L+1,4*L*prod(POLES)
    for p,r,h in ROWS:
        assert xcoord(r,p)[1] == 0
        a,m = combine(a,m,h,r)
    a %= m
    assert a%4 == 3 and m%4 == 0
    for p,r,h in ROWS:
        assert a%r == h and m%r == 0
        x,v = xcoord(a,p)
        u = v-x
        assert v%p and (u**6-30*u**4*v*v-24*u*u*v**4-v**6)%p == 0
        assert leg(2*u*v*(v*v-u*u),p) == 1
    for q in POLES:
        assert xcoord(2*L,q)[0] == 0 and xcoord(4*L,q)[1] == 0
        assert (a-1-2*L)%(4*L*q)==0 and m%(4*L*q)==0
        x,v = xcoord(a,q*q)
        assert v%q and (x-2*v)%q == 0 and (x-2*v)%(q*q)
    C = [[leg(p,q) for q in POLES] for p in P]
    reverse = [[leg(q,p) for p in P] for q in POLES]
    for i in range(14):
        for j in range(14):
            h = -1 if i%2 and j%2 else 1
            assert C[i][j] == SIGNS[j]*h*(-1 if i//2==j//2 else 1)
            assert reverse[j][i] == -C[i][j]
            assert sum(C[i][k]*reverse[k][j] for k in range(14))%3 == int(i==j)
    print("PASS: witness 127, 14 original rows, 14 common poles, inverse in F3")
    print("progression bit lengths",a.bit_length(),m.bit_length())


if __name__ == "__main__":
    check()
