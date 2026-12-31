# Observed runtime about 1.0 s with assertions enabled (SymPy).
"""Rational-height reflection pairing inside negative transfer.
Python 3.10+, SymPy. AI-assisted with ChatGPT. Run with assertions.
"""
from math import prod
import sympy as sp
from fractions import Fraction as Q
from itertools import product

if not __debug__:
    raise RuntimeError("Enable assertions")

P = 767397887
Y = 100000


def roots(p):
    # Number of rational roots of g(x^2), using gcd(g(z), z^((p-1)/2)-1).
    def mul(a,b):
        c = [0]*5
        for i in range(3):
            for j in range(3):
                c[i+j] += a[i]*b[j]
        for j in (4,3):
            c[j-1] += 30*c[j]
            c[j-2] += 24*c[j]
            c[j-3] += c[j]
        return [t%p for t in c[:3]]

    a = [1,0,0]
    for bit in bin((p-1)//2)[2:]:
        a = mul(a,a)
        if bit == "1":
            a = mul(a,[0,1,0])
    a[0] = (a[0]-1)%p
    b = [p-1,p-24,p-30,1]
    while True:
        while a and a[-1]%p == 0:
            a.pop()
        if not a:
            return 2*(len(b)-1)
        while len(b)>=len(a):
            c = b[-1]*pow(a[-1],-1,p)%p
            for i in range(1,len(a)+1):
                b[-i] = (b[-i]-c*a[-i])%p
            b.pop()
        a,b = b,a


def tail():
    scale = 10**18
    lo = hi = scale
    count = 0
    for p in sp.primerange(7,Y):
        if p%4 == 1:
            continue
        r = roots(p)
        if p < 400:
            assert r == sum((t**6-30*t**4-24*t**2-1)%p == 0 for t in range(p))
        if r:
            count += 1
            d = (p+1)**2
            lo = lo*(d-2*r)//d
            hi = (hi*(d-2*r)+d-1)//d
    # p=3 mod 4 implies p+1=4j. Sum over all j>Y/4.
    print("nonzero root counts",count)
    return Q(lo,scale)*(1-Q(3,Y)), Q(hi,scale)


D2=[(1,1,-1,Q(11,36)),(-1,-1,-1,Q(7,36)),(1,-1,1,Q(1,12)),(-1,1,1,Q(1,12)),(-1,-1,1,Q(1,6)),(1,1,1,Q(1,6))]
D3=[(1,1,1,Q(2,3)),(1,-1,1,Q(1,12)),(-1,1,1,Q(1,12)),(-1,-1,-1,Q(1,8)),(1,1,-1,Q(1,24))]

e = Q(1,(P+1)**2)
o = P*e
b1 = Q(P-1,P*(P+1))
b2 = o+e/2-b1
DP = [(1,1,1,1-2*e-2*b1),(1,1,-1,2*(e-b2)),(-1,1,1,b1),(1,-1,1,b1),
      (-1,1,-1,b2),(1,-1,-1,b2)]


def paired(g,h,z):
    dinf = [(1,1,1,h),(1,1,-1,1-h-2*g),(1,-1,-1,g),(-1,1,-1,g)]
    joint = total = 0
    for table in [D2,D3,DP,dinf]:
        assert sum(row[3] for row in table)==1
    for L in product(D2,D3,DP,dinf):
        a,b,c,d = [prod(w) for w in zip(*L)]
        if a == -1:
            total += d
            if b == -1:
                joint += d*(1-c*z)/2
    assert total == (1-Q(7,108)*(1-2*g)*(1-2*o-e))/2
    return joint,total


def bounds():
    x = sp.Symbol("x")
    F = x**6-30*x**4-24*x**2-1
    O = (46647*x**8+11663*x**7-92304*x**6-11634*x**5-54*x**4
         -11640*x**3+92376*x**2+11665*x-46665)
    assert sp.Poly(F,x).is_irreducible
    assert sp.discriminant(F,x) == 2**6*3**18*23**2
    assert sp.isprime(P) and roots(P) == 2
    t = 719407763
    for f in (F,O):
        assert f.subs(x,t)%P == 0 and sp.diff(f,x).subs(x,t)%P
    assert O.subs(x,-t)%P
    # Test the relative lift at the sextic root modulo P^3.
    w = t
    for j in [1,2]:
        w -= int(F.subs(x,w))*pow(int(sp.diff(F,x).subs(x,w)),-1,P**(j+1))
        w %= P**(j+1)
        assert F.subs(x,w)%P**(j+1)==0
    c = 64*int(O.subs(x,w))
    assert c%(P*P)==0
    unit = (c//(P*P))*pow((w*w-1)**3*(1+w*w),-1,P)%P
    assert pow(unit,(P-1)//2,P)==1
    print("unit at lifted sextic zero",unit)
    def bracket(poly,L,R):
        assert poly.subs(x,L)*poly.subs(x,R)<0
        return [L,R]
    assert sp.Poly(O,x).count_roots(-sp.oo,sp.oo) == 2
    assert sp.Poly(F,x).count_roots(0,sp.oo) == 1
    alpha = bracket(O,Q("-1.04193212"),Q("-1.04193211"))
    beta = bracket(O,Q("0.95864694"),Q("0.95864695"))
    root = bracket(F,Q("5.54804138"),Q("5.54804139"))
    Z = tail()
    print("tail excluding P",*[float(s) for s in Z])
    coords = [paired((2+1/a-b)/4,1/(2*r),z)
              for a,b,r,z in product(alpha,beta,root,Z)]
    for label,vals in (("paired mass",[j for j,d in coords]),
                       ("opposition",[d for j,d in coords]),
                       ("paired fraction",[j/d for j,d in coords])):
        print(label,float(min(vals)),float(max(vals)))
    assert all(Q("0.16595")<j<Q("0.16597") and Q("0.353918")<j/d<Q("0.353920")
               for j,d in coords)
    assert Q("0.4791") < (1+Z[0])/4
    print("reciprocal chart without the squarefree restriction lower bound", float((1+Z[0])/4))
    # Non-flipping reflection pair with both transfers negative.
    u,v = 195,824
    N = -int(F.subs(x,Q(u,v))*v**6)
    ps = [7,19,709,425936915557]
    assert prod(ps)*19 == N and all(sp.isprime(p) for p in ps)
    for a in (u,-u):
        assert (a-t*v)%P and v%8 == 0 and a%3 == 0
        assert sum(pow(2*a*v*(v*v-a*a),(p-1)//2,p)==1 for p in ps)%2 == 0
    print("non-flipping example passed")


if __name__ == "__main__":
    bounds()
