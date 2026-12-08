#!/usr/bin/env python3
"""Independent stdlib replay of the finite-field/CRT part of the owner's explicit ring-genus cell
(explicit_ring_genus_cell.py).  Own Z/p^2 Jacobian arithmetic (from pr92_inert_delta_independent.py).
Checks: 9 rows (p,r,h): p prime, rP=O mod p, v_p(D(t_h))=1, eligibility sign (+ for 8 rows, - for 2267),
t_{h+k pr}=t_h mod p^2 (k=1,2,3); CRT residue A and modulus L; 60 | A, 60 | L; 3P=O mod 3, 10P=O mod 23,
x(4P)=961/400 (exact), v_2 = -4.  Does NOT check the S-unit masks (need the certified S-unit basis)
nor the real arc (needs an elliptic logarithm).
"""
import re,sys
from fractions import Fraction
src=open('code/verify/pr92_inert_delta_independent.py').read()
# reuse make() and D() by exec of the defining part only
start=src.index('def D(t)');end=src.index('bad=0')
exec(src[start:end])
ROWS=[(83,39,12),(307,163,3),(757,356,72),(1187,611,571),(1483,761,50),(1619,847,325),(1747,899,229),(2131,1031,388),(2267,383,59)]
SIGN={83:1,307:1,757:1,1187:1,1483:1,1619:1,1747:1,2131:1,2267:-1}
A=40567166395435353024916440067215921597105471583920
L=56459133772635660688351390673519289995511328689660
bad=0
a_=0;L_=1
for p,r,h in ROWS:
    assert all(p%d for d in range(2,int(p**.5)+1))
    mul,P0,xof=make(p*p)
    ok1=mul(r,P0)[2]%p==0
    xh=xof(mul(h,P0));t=(1-xh)%(p*p)
    ok2=D(t)%p==0 and D(t)%(p*p)!=0
    ok3=all(xof(mul(h+k*p*r,P0))==xh for k in (1,2,3))
    chi=pow(2*t*(1-t*t)%p,(p-1)//2,p);chi=1 if chi==1 else -1
    ok4=(chi==SIGN[p])
    ok5=(A-h)%(p*r)==0 and L%(p*r)==0
    # also: r is a multiple of order, report true order dividing r
    ok=ok1 and ok2 and ok3 and ok4 and ok5
    bad+=not ok
    print(p,r,h,"rP=O:",ok1,"v_p(D)=1:",ok2,"stable:",ok3,"chi",chi,ok4,"CRT:",ok5)
# CRT reconstruction
a,L2=0,60
from math import gcd
for p,r,h in ROWS:
    m=p*r
    g=gcd(L2,m);assert (h-a)%g==0
    q=m//g
    a=(a+L2*((h-a)//g*pow(L2//g,-1,q)%q))%(L2*q);L2*=q
print("CRT A matches:",a==A,"L matches:",L2==L,"60|A,L:",A%60==0 and L%60==0)
bad+= not(a==A and L2==L and A%60==0 and L%60==0)
# exceptional primes
def addq(P,Q):
    if P is None:return Q
    if Q is None:return P
    x1,y1=P;x2,y2=Q
    if x1==x2:
        if y1+y2==0:return None
        s=(3*x1*x1-4*x1+2)/(2*y1)
    else:s=(y2-y1)/(x2-x1)
    x3=s*s+2-x1-x2;return (x3,s*(x1-x3)-y1)
R=None;Pq=(Fraction(1),Fraction(1));pts={}
for k in range(1,11):
    R=addq(R,Pq);pts[k]=R
x4=pts[4][0];print("x(4P)=",x4)
ok_x4=(x4==Fraction(961,400))
def vp(fr,p):
    n,d=fr.numerator,fr.denominator;v=0
    while n%p==0:n//=p;v+=1
    while d%p==0:d//=p;v-=1
    return v
print("v2(x(4P)) =",vp(x4,2),"; x(3P) denominator v3 =",vp(pts[3][0],3),"; x(10P) v23 =",vp(pts[10][0],23))
ok_exc=ok_x4 and vp(x4,2)==-4 and vp(pts[3][0],3)<0 and vp(pts[10][0],23)<0
bad+= not ok_exc
print("exceptional-prime facts:",ok_exc)
print("failures:",bad)
sys.exit(1 if bad else 0)
