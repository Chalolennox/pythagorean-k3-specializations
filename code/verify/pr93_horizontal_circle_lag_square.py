#!/usr/bin/env python3
"""Rational circle-angle certificate and explicit 17-primary near-return lag.

Reuses the finite BSGS scan and modular depth checker from
pr93_horizontal_square_lift_tail.py. The explicit lag is for p<=1000
only; the general finite-cutoff existence and moving-lag arguments are
in notes/horizontal_circle_lag_square_tail.md. Requires g++ (C++17) and
normal sibling-script import; stdlib Python only. Measured 8.8 s wall
clock while the full square-lift scan was running concurrently.
Run: python code/verify/pr93_horizontal_circle_lag_square.py
"""
from fractions import Fraction as Q
from math import comb, gcd, isqrt, lcm
from pathlib import Path
import tempfile

from pr93_horizontal_square_lift_tail import scan, xy

def angle_bounds(K=280):
    # q(P)=I1/(2*(I0+I1)), with
    # I0=int_0^1 2/sqrt(2-2w^2+w^4) dw and
    # I1=int_0^1 2/sqrt(1-2w^2+2w^4) dw.
    # Binomial expansion at 1, each z in [0,1/2]:
    # I0=sqrt(2)*int (1-(w^2-w^4/2))^-1/2
    # I1=2*int (1-(2w^2-2w^4))^-1/2.
    s0=s1=Q(0)
    c=Q(1)
    for k in range(K+1):
        a=sum((Q((-1)**j*comb(k,j),2**j*(2*k+2*j+1))
               for j in range(k+1)),Q(0))
        b=sum((Q((-1)**j*comb(k,j)*2**k,2*k+2*j+1)
               for j in range(k+1)),Q(0))
        assert a>=0 and b>=0
        s0+=c*a
        s1+=c*b
        c*=Q(2*k+1,2*k+2)
    scale=10**100
    x=isqrt(2*scale**2)
    lo2,hi2=Q(x,scale),Q(x+1,scale)
    tail=Q(1,2**K) # binomial coefficients <=1, sum z^k <= 2^-K
    a0,b0=lo2*s0,hi2*(s0+tail)
    a1,b1=2*s1,2*(s1+tail)
    # ratio monotone decreasing in I0, increasing in I1.
    return a1/(2*(b0+a1)),b1/(2*(a0+b1))

def nearest(q):
    return (2*q.numerator+q.denominator)//(2*q.denominator)

def main():
    with tempfile.TemporaryDirectory(prefix="pr93_circle_lag_") as tmp:
        split=scan(1000,Path(tmp),"split")
        correction=scan(1000,Path(tmp),"correction")
    assert len(split)==30 and len(correction)==22
    assert {(p,r,h,c) for p,r,h,c in split if r%17==0}=={
        (547,51,10,1),(547,51,41,1)}
    assert all(r%17 and p!=17 and xy(r,p,3)[1]!=0
               for p,r,h,c in correction)
    M=lcm(30,*[r for p,r,h,c in split if r%17],
             *[r*p*p for p,r,h,c in correction])
    assert M%30==0 and M%17!=0
    k0=(7*pow(M//30,-1,17))%17
    al,au=angle_bounds()
    assert 0<au-al<Q(1,10**80)
    # Use the midpoint only to choose a candidate, then certify its angle
    # with the exact rational enclosure below.
    c=(al+au)/2; scale=10**85
    ai=(c.numerator*scale)//c.denominator
    best=None
    for j in range(10000):
        L=M*(k0+17*j)
        residue=(ai*L)%scale
        distance=min(residue,scale-residue)
        if best is None or distance<best[0]:
            best=(distance,L,j)
    _,L,j=best
    assert L%510==210
    N=nearest(c*L)
    lo,hi=al*L-N,au*L-N
    assert -Q(1,2)<lo<hi<Q(1,2)
    # Rigorous small-angle check; not a claim of smallest possible lag.
    assert -Q(106,10**7)<lo<hi<-Q(1059,10**8)
    assert max(abs(lo),abs(hi))<Q(106,10**7)
    duty=sum((Q(gcd(510,r),r*p*p) for p,r,h,c in correction
              for i in (0,1) if (85+i-h)%gcd(510,r)==0),Q(0))
    print("M",M)
    print("lag",L,"j",j,"lag mod 510",L%510)
    print("signed angle enclosure",float(lo),float(hi))
    print("depth>=3 conditional duty upper",float(duty))
    # Lower bound for finite gap-one edge reversal on cell B.
    assert duty<Q(1934,10**9)
    print("finite edge reversal lower",float(1-duty))
    print("PASS")

if __name__=="__main__":
    main()
