"""Disjunctive norm-one order certificate for the actual 10P cofactor.

Standalone verifier: neither prime divisor of Q is an input, and no
factorization of Q or of the annihilator M is performed. M was constructed
using the owner-supplied factorization; this is verification, not discovery.
Run with assertions enabled (stdlib only).
"""
from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import gcd, isqrt, prod

Q = 2149588324331168952381234383582830746151739813353825687411724950397481307158392891625584263399
M = 1074794162165584476190617191791415373073566457793007714978560147862425818585525448097540011598
R = (23718004519200181, 2013703441, 2004414497)
S = (34763101430977921189, 149734841, 101549317)
POCK = {
    23718004519200181: (207654521,),
    1471785203857: (131839, 21143),
    34763101430977921189: (1471785203857,),
}

@lru_cache(None)
def prime(n):
    if n in POCK:
        rs = POCK[n]
        f = prod(rs)
        assert (n-1) % f == 0 and f*f > n
        assert len(set(rs)) == len(rs) and all(prime(r) for r in rs)
        assert pow(2,n-1,n) == 1
        assert all(gcd(pow(2,(n-1)//r,n)-1,n) == 1 for r in rs)
        return True
    return n >= 2 and all(n % d for d in range(2,isqrt(n)+1))

def lucas(P,k,n):
    """V_k for alpha+alpha^-1=P, using binary doubling."""
    u,v=2,P%n
    for bit in bin(k)[2:]:
        c,d,e=(u*u-2)%n,(u*v-P)%n,(v*v-2)%n
        u,v=(d,e) if bit=="1" else (c,d)
    return u

def iroot3(n):
    a,b=0,1 << ((n.bit_length()+2)//3)
    while b-a>1:
        c=(a+b)//2
        if c**3 <= n: a=c
        else: b=c
    return a

def jacobi(a,n):
    assert n>0 and n%2==1
    a%=n
    s=1
    while a:
        while a%2==0:
            a//=2
            if n%8 in (3,5): s=-s
        a,n=n,a
        if a%4==n%4==3: s=-s
        a%=n
    return s if n==1 else 0

def verify():
    assert __debug__
    assert Q>1 and Q%4==3 and gcd(Q,6)==1
    assert pow(2,Q-1,Q)!=1  # composite; not a probable-prime premise
    assert len(set(R+S))==len(R+S) and all(prime(r) for r in R+S)
    L1,L2=prod(R),prod(S)
    assert M%(L1*L2)==0
    b=iroot3(Q)
    assert b**3<=Q<(b+1)**3
    assert min(L1,L2)>b+1
    # alpha=7+4 sqrt(3), norm one: trace 14, discriminant 192.
    assert gcd(14*14-4,Q)==1
    assert lucas(14,M,Q)==2
    checks=[gcd(lucas(14,M//(r*s),Q)-2,Q)
            for r,s in product(R,S)]
    assert checks==[1]*9
    # At each unknown prime l|Q the local order o divides M.
    # If neither L1 nor L2 divides o, omit a missing prime from
    # each block; then o|M/(r*s), contradicting one gcd check.
    # Thus o>=min(L1,L2)>floor(cbrt(Q))+1, while o|l +/- 1.
    # Therefore l>cbrt(Q); since Q is composite it has exactly
    # two prime factors counting multiplicity. Q=3 mod 4 excludes a square.
    # Now recover parity and exact reflected kernel dimension with Jacobi.
    x=y=Fraction(1)
    for n in range(2,11):
        a=Fraction(1,2) if n==2 else (y-1)/(x-1)
        x=a*a+1-x
        y=a*(1-x)-1
    t=1-x
    u,v=t.numerator,t.denominator
    D=2*u*v*(v*v-u*u)
    N=abs(u**6-30*u**4*v*v-24*u*u*v**4-v**6)
    known=(547,2557,12323894684537)
    assert all(prime(p) for p in known)
    assert N==Q*prod(known) and gcd(Q,prod(known))==gcd(N,D)==1
    assert [jacobi(-D,p) for p in known]==[-1,-1,1]
    assert jacobi(-D,Q)==-1 and jacobi(D,Q)==1
    # One reflected eligible prime in Q, one known. No repeated depths.
    assert N%4==1
    print("Disjunctive certificate: 9 gcd checks, all 1")
    print("Certified lower bound for every prime divisor of Q:",min(L1,L2)-1)
    print("Q has exactly two distinct prime factors (not used by verifier)")
    print("Kernel dimension 2; G_10 = W_10 = C_10 = +1")

if __name__=="__main__":
    verify()
