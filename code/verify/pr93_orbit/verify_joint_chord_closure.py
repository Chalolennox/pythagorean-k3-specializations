"""Exact checks for the joint chord law and six-site Jacobi obstruction.

No factorization of the large sextics is used. The divisor and Faltings
arguments in the note prove the square-class obstruction separately.
"""
from fractions import Fraction as Q
from math import gcd, isqrt, prod
from itertools import combinations

def jacobi(a,n):
    assert n>0 and n%2
    a%=n;s=1
    while a:
        while a%2==0:
            a//=2
            if n%8 in (3,5):s=-s
        a,n=n,a
        if a%4==n%4==3:s=-s
        a%=n
    return s if n==1 else 0

def sq(r):
    return r>0 and isqrt(r.numerator)**2==r.numerator and isqrt(r.denominator)**2==r.denominator

def orbit(nmax):
    x=y=Q(1)
    X,Y=Q(1),Q(-1)
    out={}
    for n in range(1,nmax+1):
        assert y*y==x**3-2*x*x+2*x
        assert Y*Y==X**3+4*X*X-4*X
        assert X==x+2/x-2 and Y==y*(1-2/(x*x))
        t=1-x;u,v=t.numerator,t.denominator
        D=2*u*v*(v*v-u*u)
        F=u**6-30*u**4*v*v-24*u*u*v**4-v**6
        assert Q(D,v**4)==2*x*x*(X-1)
        out[n]=(X,F,D)
        a=Q(1,2) if n==1 else (y-1)/(x-1)
        z=a*a+1-x
        x,y=z,a*(1-z)-1
        b=Q(-7,2) if n==1 else (Y+1)/(X-1)
        z=b*b-5-X
        X,Y=z,b*(1-z)+1
    return out

def check_chord(P,n,k):
    indices=range(n,n+2*k,2)
    D=prod(P[j][2] for j in indices)
    chord=(-1)**(k+1)*2**k*(P[n+k-1][0]-P[k][0])
    assert chord!=0 and sq(Q(D)/chord),(n,k)
    return D,chord

def main():
    assert __debug__
    P=orbit(61)
    for n in range(2,24):
        for k in range(1,9):
            check_chord(P,n,k)
    D,chord=check_chord(P,39,6)
    I=list(range(39,50,2));Ns=[abs(P[j][1]) for j in I]
    assert all(P[j][1]<0 for j in I) and P[37][1]>0 and P[51][1]>0
    assert all(gcd(a,b)==1 for a,b in combinations(Ns,2))
    assert chord==64*(P[6][0]-P[44][0])
    assert all(gcd(chord.numerator*chord.denominator,m)==1 for m in Ns)
    diag=[jacobi(P[j][2],m) for j,m in zip(I,Ns)]
    cross=[jacobi(D//P[j][2],m) for j,m in zip(I,Ns)]
    common=[jacobi(chord.numerator*chord.denominator,m) for m in Ns]
    assert diag==[-1,1,1,-1,1,1]
    assert cross==[1,1,1,-1,-1,-1]
    assert common==[a*b for a,b in zip(diag,cross)]==[-1,1,1,1,-1,-1]
    print("176 joint chord square-class identities plus actual gap-seven block passed")
    print("Actual gap-seven block:",I)
    print("Individual Jacobi symbols:",diag)
    print("Cross Jacobi symbols:",cross)
    print("Joint chord Jacobi symbols:",common)
    print("No cofactor factorizations used")

if __name__=="__main__":
    main()
