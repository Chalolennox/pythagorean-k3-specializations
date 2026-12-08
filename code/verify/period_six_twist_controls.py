#!/usr/bin/env python3
"""Exact period-six and aperiodic twist controls. Python standard library."""
from fractions import Fraction as Q

def add(U,V,a,b):
    if U is None:return V
    if V is None:return U
    x,y=U;z,w=V
    if x==z and y==-w:return None
    m=(3*x*x+2*a*x+b)/(2*y) if x==z else (w-y)/(z-x)
    s=m*m-a-x-z
    return s,m*(x-s)-y

def local(d):
    u,v=d.numerator,d.denominator;e=0
    while u%3==0:u//=3;e+=1
    while v%3==0:v//=3;e-=1
    return e,1 if u*v%3==1 else -1

U=V=None
for n in range(1,25):
    U=add(U,(Q(2),Q(4)),4,-4)
    V=add(V,(Q(1),Q(1)),-2,2)
    X=U[0];z=X/2;t=1-V[0]
    assert t==(1-z*z)/(2*z)
    D=t**6-30*t**4-24*t*t-1
    q=(2*t*t+1)/(t*t+1)
    d=2*X*q;e=X*D
    a,b=local(d),local(e)
    eps=1 if n%6 in (0,1,5) else -1
    s=1 if D>0 else -1
    assert d>0 and a[0]%2==b[0]%2==0
    assert a[1]==b[1]==eps
    print(n,eps,s,b[1]*s)
print("PASS exact 24 steps; root signs by coprime quadratic twist theorem")
