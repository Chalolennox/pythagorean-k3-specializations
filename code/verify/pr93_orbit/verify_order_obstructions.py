"""Exact obstructions and factor readout for the 10P order certificate.

The benchmark uses the owner-supplied certified primes. See the note
for the disjunctive-certificate dichotomy and the standard CM input.
All numerical checks use only the Python standard library.
"""
from fractions import Fraction
from math import gcd, isqrt, lcm
from verify_ten_full_transfer import P39 as p, P55 as q, prime_certificate
from verify_disjunctive_order import Q, M, R, S, lucas

# Entries (x,y) give norm-p elements: x^2 + (D/4)y^2=p
# for D=4,8; x^2+D*y^2=4p otherwise. None denotes inert.
NORMS = {
    3: (None, None),
    4: (None, (1772518370048417077090663510,1210403402032215334137664229)),
    7: (None, None),
    8: ((11789799752877714417,12798491212789117085), None),
    11: ((8196073299084333825,12789316969175983711),
         (3715252910787856640002759017,648388693757868880947358525)),
    19: ((16074012729505384055,9199641429551944907),
         (2252237915359753227751524017,838388662659916583509714625)),
    43: (None, (1824190495182516826208685031,592588333294233114071652989)),
    67: ((43012469260312890787,493782530735380319),
         (286305998751515199761441719,523273564284879507321062447)),
    163: (None, (2016473988105613988591010433,296828054650868278598576615)),
}
EXPECTED = {3:6,4:20,7:6,8:6,11:705,19:5,43:1,67:1,163:5}

def traces(D, ell, xy):
    assert ell > 163
    leg = pow(-D,(ell-1)//2,ell)
    if xy is None:
        assert leg==ell-1
        return (0,)
    assert leg==1
    x,y=xy
    if D in (4,8):
        assert x*x+(D//4)*y*y==ell
        return (2*x,-2*x,2*y,-2*y) if D==4 else (2*x,-2*x)
    assert D!=3 and (x-y)%2==0 and x*x+D*y*y==4*ell
    return (x,-x)

def main():
    assert __debug__ and prime_certificate(p) and prime_certificate(q)
    assert p*q==Q
    # Strip a full prime-power part of the supplied annihilator. This
    # exhibits a factor whenever the local orders have different support.
    got=[]
    for r in R+S:
        m=M
        while m%r==0:m//=r
        got.append(gcd(lucas(14,m,Q)-2,Q))
    assert got==[q]*3+[p]*3
    print("All six strip gcds recover the supplied primes")
    # Any torus order dividing Q^2-1 is bounded at the two primes.
    assert [gcd(Q*Q-1,l+s) for l in (p,q) for s in (-1,1)]==[2,60,20,6]
    assert all(gcd(lucas(14,m,Q)-2,Q)==1 for m in (Q-1,Q+1,Q*Q-1))
    # A natural, but finite, family of trial annihilators from orbit
    # arithmetic (no factor of Q used in forming the exponent).
    x=y=Fraction(1);pts={1:x}
    for n in range(2,31):
        a=Fraction(1,2) if n==2 else (y-1)/(x-1)
        x=a*a+1-x
        y=a*(1-x)-1
        pts[n]=x
    t=1-pts[10]
    u,v=t.numerator,t.denominator
    N=abs(u**6-30*u**4*v*v-24*u*u*v**4-v**6)
    den=[isqrt(pts[n].denominator) for n in (9,10,11,20,30)]
    assert all(b*b==pts[n].denominator for b,n in zip(den,(9,10,11,20,30)))
    m=lcm(Q-1,Q+1,N-1,N+1,abs(u),v,abs(u-v),abs(u+v),
          u*u+v*v,abs(u*u-v*v),*den)
    assert len(str(m))==585
    assert [gcd(m,l+s) for l in (p,q) for s in (-1,1)]==[2,540,380,42]
    print("585-digit orbit-derived candidate: local bounds 2,540,380,42")
    # The nine maximal CM fields contain all thirteen rational CM
    # j-invariants. At unramified good primes inert => trace 0;
    # split => trace of a norm-ell algebraic integer in that field.
    # Include every sign/extra unit choice; nonmaximal orders may
    # restrict these sets, so this only enlarges the bounds.
    Ap,Aq=[p-1,p+1],[q-1,q+1]  # include all quadratic tori too
    for D,(a,b) in NORMS.items():
        P=[p+1-t for t in traces(D,p,a)]
        Qs=[q+1-t for t in traces(D,q,b)]
        bound=max(gcd(i,j) for i in P for j in Qs)
        assert bound==EXPECTED[D]
        Ap+=P;Aq+=Qs
        print("CM field discriminant",-D,"single-curve gcd bound",bound)
    common=gcd(lcm(*Ap),lcm(*Aq))
    assert common==375060
    assert common**3<Q
    print("Joint CM + torus exponent gcd:",common)

if __name__=="__main__":
    main()
