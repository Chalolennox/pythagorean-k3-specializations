# Observed runtime about 0.62 s with assertions enabled (SymPy).
"""Horizontal vector transfer on nP. PR #93. AI-assisted with ChatGPT.
Python 3.10+, SymPy, assertions enabled. Run from this repository.
"""
from fractions import Fraction
from itertools import product
from math import gcd, prod
from verify_order_pair_rotation import orbit, values, prime

if not __debug__:
    raise RuntimeError("Enable assertions")

PSTAR = 767397887
PERIOD = 47965488
INDEX = 12930364
START = 14141012092460933197474104599724124
STEP = 15747226645105116470563775717906544
ROWS = [
    (-1, 2851,1451,48,768,917,1934),
    (-1, 4003,2003,222,2054,662,0),
    (0, 307,163,3,132,118,118),
    (0, 1483,761,50,846,1430,0),
    (1, 6907,1151,6,2893,5218,5218),
    (1, 2131,1031,388,1690,934,0),
]


def exceptional():
    # The order modulo PSTAR is supplied by the orbit transfer theorem.
    p = PSTAR
    m = p*p
    x = y = 1
    for bit in bin(INDEX)[3:]:
        slope = (3*x*x-4*x+2)*pow(2*y,-1,m) % m
        u = (slope*slope+2-2*x) % m
        y = (slope*(x-u)-y) % m
        x = u
        if bit == "1":
            slope = (y-1)*pow(x-1,-1,m) % m
            x = (slope*slope+1-x) % m
            y = (slope*(1-x)-1) % m
    t = (1-x) % m
    A = (1-t*t)*pow(1+t*t,-1,m) % m
    B = 2*t*pow(1+t*t,-1,m) % m
    X = (144-6*B*pow(A,-1,m)) % m
    d = (X**3+4*A*X-8*B) % m
    assert t % p == 719407763 and d == p*352088650
    assert START % (p*PERIOD) == INDEX and STEP % (p*PERIOD) == 0
    print("Exceptional valuation one verified")


def triples():
    matrices = {-1:[], 0:[], 1:[]}
    for j,p,d,k,t,a,b in ROWS:
        assert (START+j) % d == k and STEP % d == 0
        assert orbit(p,d,k) == t and values(t,p) == (a,b)
        assert a and b in (0,a,p-a)
        matrices[j].append((1,0 if b==0 else 1 if b==a else -1))
    assert len({row[1] for row in ROWS}) == 6
    pairs = list(product(range(3),repeat=2))
    tables = {}
    for j, mat in matrices.items():
        tables[j] = {(r,s):tuple((a*r+b*s)%3 for a,b in mat) for r,s in pairs}
        assert len(set(tables[j].values())) == 9

    def move(i,j,w):
        inv = {z:c for c,z in tables[i].items()}
        return tables[j][inv[w]]

    for i,j,k in product(tables,repeat=3):
        for x in pairs:
            assert move(j,k,move(i,j,x)) == move(i,k,x)
    print("Six witnesses and all triple compositions verified")


def six_seven():
    data = {
        6: ((631,6907,69736487,42860533277935211047396357),
            564267388834941884605891381869326266145,
            11123763929578868149450422536020163613042),
        7: ((2479847,6272027,346414885467478394713,1504836637469463028067),
            7058304017724211013801488651993294539519265635813831910,
            5957483070074282465755117018840643075734606514080101791)}
    x = y = Fraction(1)
    for i in range(1,8):
        if i in data:
            ps,A,B = data[i]
            u,v = (1-x).as_integer_ratio()
            N = abs(u**6-30*u**4*v**2-24*u**2*v**4-v**6)
            D = 2*u*v*(v*v-u*u)
            assert prod(ps)==N and len(set(ps))==len(ps) and all(prime(p) for p in ps)
            count = 0
            for p in ps:
                if pow(D,(p-1)//2,p)==1:
                    count += 1
                    a,b = values(u*pow(v,-1,p)%p,p)
                    assert (A%p,B%p)==(a*v*v%p,b*v*v%p)
                else:
                    assert A%p == B%p == 0
            assert count == 2
            table = {}
            for r,s in product((-1,0,1),repeat=2):
                z = (r*A+s*B)*(1-3*r*s*A*B*pow(2*D,-1,N)) % N
                assert (z**3-D*z) % N == 0
                table[r,s] = z
            assert len(set(table.values())) == 9
            data[i] = (N,D,table)
        slope = Fraction(1,2) if i==1 else (y-1)/(x-1)
        x = slope*slope+1-x
        y = slope*(1-x)-1
    assert gcd(data[6][0],data[7][0]) == 1
    def add(i,a,b):
        N,D,_ = data[i]
        return (a+b)*(1-3*a*b*pow(2*D,-1,N)) % N
    U,V = data[6][2],data[7][2]
    H = {U[c]:V[c] for c in U}
    for r,s in U:
        assert H[U[-s,r]] == V[-s,r]
        for w in H:
            assert H[add(6,U[r,s],w)] == add(7,V[r,s],H[w])
    print("6P to 7P: all nine roots and 81 sums verified")


if __name__ == "__main__":
    exceptional()
    triples()
    six_seven()
