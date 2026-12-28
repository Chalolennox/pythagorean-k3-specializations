#!/usr/bin/env python3
"""Finite replay of second-character bridge; not an all-n proof."""
from fractions import Fraction as Q
from math import gcd
from sympy import symbols, resultant, jacobi_symbol, legendre_symbol

def D(t): return t**6-30*t**4-24*t*t-1
def B(t): return t*(-t**3+30*t+2)
def L(a,p): return int(legendre_symbol(a%p,p))
def add(A,C,p=None):
    if A is None: return C
    if C is None: return A
    x,y=A;u,v=C
    z=y+v
    if x==u and (z==0 if p is None else z%p==0): return None
    num,den=(3*x*x-4*x+2,2*y) if x==u else (v-y,u-x)
    m=num/den if p is None else num*pow(den,-1,p)%p
    w=m*m+2-x-u; h=m*(x-w)-y
    return (w,h) if p is None else (w%p,h%p)
def kappa(n): return -1 if n%10 in (1,2,8,9) else 1

t=symbols('t'); assert resultant(D(t),B(t),t)==3**9*23
assert D(409)%529==0 and B(409)%529==7*23
assert (6*409**5-120*409**3-48*409)%23==9
assert L(7,23)==-1 and L(9,23)==1
print('PASS resultant and 23-adic lift')
A=None
for n in range(1,11):
    A=add(A,(1,1),23)
    assert (A is None)==(n==10)
    if A is None: assert kappa(n)==1;continue
    t=(1-A[0])%23
    assert (D(t)%23==0)==(n in (2,8))
    if n not in (2,8): assert kappa(n)==-L(t+5,23)*L(D(t),23)
print('PASS order-ten local table')
for p,n,t,c,d in [(83,12,33,1,1),(149,16,20,1,-1),(197,33,34,-1,1),(631,67,142,-1,-1)]:
    A=None
    for _ in range(n): A=add(A,(1,1),p)
    assert (1-A[0])%p==t and D(t)%p==0 and L(69,p)==c and L(B(t),p)==d
    assert L(B(t),p)*L(B(-t),p)==c
    print('PASS witness',p,n,t,c,d)
A=None;P=(Q(1),Q(1));hits=[]
for n in range(1,41):
    A=add(A,P); t=1-A[0];u,v=t.numerator,t.denominator
    F=u**6-30*u**4*v*v-24*u*u*v**4-v**6;F0=F;e=0
    assert gcd(F,6)==1
    while F0%23==0: F0//=23;e+=1
    N=abs(F0);b=u*(-u**3+30*u*v*v+2*v**3)
    assert gcd(b,N)==1
    S=int(jacobi_symbol(b,N));C=int(jacobi_symbol(69,N));R=(-1)**e*C
    H=L(F0,23) if e else L(u+5*v,23)
    sign=1 if F>0 else -1
    assert R==L(F,3)*L(F0,23)
    assert S==-sign*L(F,3)*H
    assert S*R==sign*kappa(n)
    if e: hits.append((n,e))
print('PASS rational checks n=1..40; 23-adic hits',hits)
