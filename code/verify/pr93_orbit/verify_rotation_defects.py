"""Exact geometry and arithmetic checks for gap-seven / rotation defects.

The proofs of finite support overlap for every lag and of existence of
the progressions are in the note; the checks below do not factor the
large sextic values or estimate their tails. Small archived prime
certificates use the existing SymPy-assisted exact verifier.
"""
from fractions import Fraction as Q
from itertools import combinations
from math import gcd, prod
from verify_both_norm_ranks import prime, symbol

def F(t):
    return t**6-30*t**4-24*t*t-1

def orbit(nmax):
    x=y=Q(1)
    out={}
    for n in range(1,nmax+1):
        t=1-x
        u,v=t.numerator,t.denominator
        H=u**6-30*u**4*v*v-24*u*u*v**4-v**6
        D=2*u*v*(v*v-u*u)
        assert gcd(abs(H),6)==1 and H%4==(-1)**n%4
        out[n]=(x,y,H,D)
        m=Q(1,2) if n==1 else (y-1)/(x-1)
        X=m*m+1-x
        x,y=X,m*(x-X)-y
        assert y*y==x**3-2*x*x+2*x
    return out

def geometry(P):
    # Unique positive sextic root r by Descartes. Boundary x=1+r.
    assert F(Q(11,2))<0<F(Q(28,5))
    a,b=Q(13,2),Q(33,5)
    # x(2Q)=(x^2-2)^2/[4 x (x^2-2x+2)], positive terms
    # monotone on [a,b] separately. Bound numerator/denominator.
    lo=(a*a-2)**2/(4*b*(b*b-2*b+2))
    hi=(b*b-2)**2/(4*a*(a*a-2*a+2))
    assert Q(9,5)<lo<=hi<Q(11,5)
    assert a*a>2  # boundary distance < quarter of the real circle
    assert all(P[2*k][0]<Q(9,5) for k in (1,3,4,6))
    assert all(P[2*k][0]>Q(11,5) for k in (2,5))
    # Step orientation uses positive distance from O on y<0 branch.
    assert P[2][1]<0<P[4][1]
    assert P[10][1]<0<P[14][1]
    assert P[10][0]>P[4][0]
    # Thus displacements at steps two and five are -a0,+b0,
    # with 0<b0<a0<ell and a0+b0>ell by disjointness at step 3.
    # Step 7 returns every point left by the 2 and 5 returns.
    assert P[37][2]>0 and P[51][2]>0
    assert all(P[n][2]<0 for n in range(39,50,2))
    assert all(gcd(abs(P[n][2]),abs(P[m][2]))==1
               for n,m in combinations(range(39,50,2),2))
    hits=[n for n in P if n%2 and P[n][2]>0]
    assert hits[:6]==[7,17,27,37,51,61]
    print("Exact return gaps in odd-suborbit units: 2,5,7")
    print("Example G- at 37,51; six disjoint G+ sites 39..49")

def arithmetic(P):
    # No large-prime factorization for the six-slot seed.
    seed=range(1,12,2)
    assert all(gcd(abs(P[n][2]),abs(P[m][2]))==1
               for n,m in combinations(seed,2))
    factors={
        3:(307,7743563),
        5:(2851,12281,2694341003516553346451),
        9:(599,27269502419,505725298418800171,941088050120417071,
           949422469729513196700385704989772978754361),
    }
    expected={3:([307],[7743563]),
              5:([12281],[2851,12281,2694341003516553346451])}
    for n,ps in factors.items():
        _,_,H,D=P[n]
        assert len(set(ps))==len(ps) and prod(ps)==abs(H)
        assert all(prime(p) for p in ps)
        X=[p for p in ps if symbol(D,p)==1]
        Y=[p for p in ps if symbol(-D,p)==1]
        if n in (3,5): assert (X,Y)==expected[n]
        if n==9: assert len(X)==0 and len(Y)==4
        print(n,"X",X,"Y",Y)
    # Split prime 12281 persists for n=5 mod ord(P).
    p=12281
    def add(U,V):
        if U is None: return V
        if V is None: return U
        x,y=U;a,b=V
        if x==a:
            if (y+b)%p==0:return None
            m=(3*x*x-4*x+2)*pow(2*y,-1,p)
        else:m=(b-y)*pow(a-x,-1,p)
        X=(m*m+2-x-a)%p
        return X,(m*(x-X)-y)%p
    U=None
    for n in range(1,1535):
        U=add(U,(1,1))
        assert (U is None)==(n==1534)
    print("Split prime 12281 persists on n=5 mod 1534")
    print("Six-slot progression seed n=1 has disjoint supports")

if __name__=="__main__":
    assert __debug__
    P=orbit(61)
    geometry(P)
    arithmetic(P)
