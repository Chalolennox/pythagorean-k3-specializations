#!/usr/bin/env python3
"""Independent stdlib replay of the owner's 32-prime inert CRT rows (inert_delta_crt.py).
My own arithmetic: short-Weierstrass Jacobian coordinates over Z/p^2 (no inversions, no division
polynomials), plus exact rational arithmetic (Fraction) for the small-h rows.
Checks, per row (p,r,h):
 (1) r*P = O mod p (my own affine arithmetic mod p) and p*r*P = O mod p^2 is NOT assumed: instead
     for k=1,2,3 the point (h+k*p*r)P is computed mod p^2 and its x equals that of hP  (core claim: t_{h+k pr} = t_h mod p^2);
 (2) D(t_h) has p-adic valuation exactly 1 and 2t(1-t^2) is a non-residue mod p;
 (3) for h<=60 : exact rational check with Fractions that p || F_h (the sextic value) and chi_p=-1.
Curve J: y^2=x^3-2x^2+2x, P=(1,1), t=1-x.
"""
import sys
from fractions import Fraction
from math import gcd
sys.path.insert(0,'code/verify')
import re
src=open('code/verify/inert_delta_crt.py').read()
ROWS=eval(re.search(r'ROWS = (\[.*?\])\n',src,re.S).group(1))
def D(t):return t**6-30*t**4-24*t*t-1
def jac(m):
    # y^2 = x^3 + a2 x^2 + a4 x with a2=-2,a4=2 ; shift x=X-a2/3 = X+2/3
    inv3=pow(3,-1,m)
    A=(2-4*inv3)%m           # a4 - a2^2/3
    B=(2*(-8)*pow(27,-1,m)-(-2)*2*inv3)%m  # 2a2^3/27 - a2 a4/3
    return A,B,inv3
def make(m):
    A,B,inv3=jac(m)
    def dbl(P):
        X,Y,Z=P
        if Z%m==0 or Y%m==0:return (1,1,0)
        XX=X*X%m;YY=Y*Y%m;YYYY=YY*YY%m;ZZ=Z*Z%m
        S=2*((X+YY)**2-XX-YYYY)%m
        M=(3*XX+A*ZZ*ZZ)%m
        X3=(M*M-2*S)%m
        Y3=(M*(S-X3)-8*YYYY)%m
        Z3=((Y+Z)**2-YY-ZZ)%m
        return (X3,Y3,Z3)
    def add(P,Q):
        if P[2]%m==0:return Q
        if Q[2]%m==0:return P
        X1,Y1,Z1=P;X2,Y2,Z2=Q
        Z1Z1=Z1*Z1%m;Z2Z2=Z2*Z2%m
        U1=X1*Z2Z2%m;U2=X2*Z1Z1%m
        S1=Y1*Z2*Z2Z2%m;S2=Y2*Z1*Z1Z1%m
        if (U1-U2)%m==0:
            if (S1-S2)%m==0:return dbl(P)
            return (1,1,0)
        H=(U2-U1)%m;I=(2*H)**2%m;J=H*I%m
        r=2*(S2-S1)%m;V=U1*I%m
        X3=(r*r-J-2*V)%m
        Y3=(r*(V-X3)-2*S1*J)%m
        Z3=(((Z1+Z2)**2-Z1Z1-Z2Z2)*H)%m
        return (X3,Y3,Z3)
    def mul(n,P):
        R=(1,1,0)
        for bit in bin(n)[2:]:
            R=dbl(R)
            if bit=='1':R=add(R,P)
        return R
    # P=(1,1) -> X=1-2/3=1/3 (shifted: x=X+2/3 -> X=x-2/3)
    P0=((1-2*inv3)%m,1,1)
    def xof(P):
        X,Y,Z=P
        if Z%m==0:return None
        zi=pow(Z,-1,m)
        return (X*zi*zi+2*inv3)%m
    return mul,P0,xof
bad=0
for p,r,h in ROWS:
    m=p*p
    mul,P0,xof=make(m)
    # order check mod p: r*P=O mod p  (Z divisible by p in mod-p^2 computation)
    rP=mul(r,P0)
    ok1=rP[2]%p==0
    xh=xof(mul(h,P0));ok2=xh is not None
    ok3=True
    for k in (1,2,3):
        xk=xof(mul(h+k*p*r,P0))
        ok3&= (xk is not None and (xk-xh)%m==0)
    t=(1-xh)%m
    val=D(t)%m
    ok4=(val%p==0 and val!=0)
    ok5=pow(2*t*(1-t*t)%p,(p-1)//2,p)==p-1
    # exact rational for small h
    ok6=True
    if h<=60:
        # exact affine arithmetic over Q
        def add(P,Q):
            if P is None:return Q
            if Q is None:return P
            x1,y1=P;x2,y2=Q
            if x1==x2:
                if y1+y2==0:return None
                s=(3*x1*x1-4*x1+2)/(2*y1)
            else:s=(y2-y1)/(x2-x1)
            x3=s*s+2-x1-x2
            return (x3,s*(x1-x3)-y1)
        R=None;Pq=(Fraction(1),Fraction(1))
        for _ in range(h):R=add(R,Pq)
        tq=1-R[0];u,v=tq.numerator,tq.denominator
        F=u**6-30*u**4*v**2-24*u**2*v**4-v**6
        vp=0
        while F%p==0:F//=p;vp+=1
        ok6=(vp==1)
    good=ok1 and ok2 and ok3 and ok4 and ok5 and ok6
    bad+=not good
    print(p,r,h,"rP=O mod p:",ok1,"t_{h+k pr}=t_h mod p^2:",ok3,"v_p(D(t_h))=1:",ok4,"chi=-1:",ok5,("exact v_p(F_h)=1:",ok6) if h<=60 else "")
print("rows failing:",bad,"of",len(ROWS))
