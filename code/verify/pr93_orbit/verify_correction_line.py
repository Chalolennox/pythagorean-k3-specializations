# Observed runtime about 2.2 s with assertions enabled (python-flint).
"""7P: remove one persistent reflected axis and descend.
PR #93. AI-assisted with ChatGPT. Python 3.10+, python-flint.
"""
from itertools import product
from verify_7p_vector_transfer import check as verify_factors

if not __debug__:
    raise RuntimeError("Enable assertions")


def period():
    p = 2479847
    x = y = 1
    for i in range(1, 1239430):
        if i == 7:
            t = (1-x) % p
            assert t == 1677467
            assert (t**6-30*t**4-24*t*t-1) % p == 0
            g = 2*t*(1-t*t) % p
            assert (-394690**2) % p == g and pow(g,(p-1)//2,p) == p-1
        if i == 1239429:
            assert (x,y) == (1,p-1)
            break
        m = (p+1)//2 if i == 1 else (y-1)*pow(x-1,-1,p) % p
        x = (m*m+1-x) % p
        y = (m*(1-x)-1) % p
    print("Persistent reflected line at n = 7 mod 1239430 verified")


def neg(v):
    return tuple(-a for a in v)


def rotate(v):
    return tuple(j for i in range(0,len(v),2) for j in (-v[i+1],v[i]))


def mixed(z):
    x,h,b = z
    return b,rotate(h),neg(x)


def lift(x,h):
    return x,h,rotate(x)


def run():
    verify_factors()
    period()
    u,v = -1471207920,119924401
    D = 2*u*v*(v*v-u*u)
    ps = [2479847,6272027,346414885467478394713,1504836637469463028067]
    reflected = [941823,1280313,69816463914469247535,0]
    original = [0,0,25771193156744862367,616164146612197520839]
    for p,x,y in zip(ps,original,reflected):
        for a,w in [(D,x),(-D,y)]:
            if w:
                assert w*w % p == a % p
            else:
                assert pow(a,(p-1)//2,p) == p-1
    # Remove the first reflected coordinate. The last two nonzero
    # reflected coordinates are the pair b. h is the twist part.
    F = (-1,0,1)
    pairs = list(product(F,repeat=2))
    for hdim in [0,4]:
        ambient = set()
        descended = set()
        for x,h in product(pairs,product(F,repeat=hdim)):
            z = mixed(lift(x,h))
            assert z == lift(rotate(x),rotate(h))
            descended.add(z[:2])
            for b in pairs:
                w = x,h,b
                assert mixed(mixed(w)) == tuple(map(neg,w))
                ambient.add(mixed(w))
        assert len(ambient)==3**(hdim+4) and len(descended)==3**(hdim+2)
        print("Restricted control and corrected counts:",len(ambient),len(descended))


if __name__ == "__main__":
    run()
