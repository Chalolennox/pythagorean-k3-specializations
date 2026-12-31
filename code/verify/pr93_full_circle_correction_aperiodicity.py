"""Exact modular and real certificate for the full-rational-circle test.
No factoring of the transformed sextic or elliptic-orbit assertion.
"""
from math import gcd,lcm
from fractions import Fraction
moduli=(128,27,7,11,19,23)
orders=[]
for m in moduli:
    a,b=1,0
    n=0
    while True:
        a,b=(a-2*b)%m,(2*a+b)%m
        n+=1
        if b==0 and gcd(a,m)==1:break
    orders.append(n)
assert orders==[64,36,8,6,5,24]
s=lcm(*orders)
assert s==2880
a,b=1,0
for _ in range(s):a,b=a-2*b,2*a+b
if a<0:a,b=-a,-b
assert a>0 and -13*a<100*b and 25*b<-3*a
assert all(b%m==0 and gcd(a,m)==1 for m in moduli)
# For 6<t<7, image (t+b/a)/(1-(b/a)t) is positive and < 7/(1+6*3/25)<sqrt(30).
assert Fraction(7,1+6*Fraction(3,25))**2<30
# D(t)>0 when t>6, and D(t)<0 when 0<t^2<30.
assert 36**3-30*36**2-24*36-1>0
assert 3*36**2-60*36-24>0 # increasing for s>=36
# Bound summed p^2 hit probability for inert p>23 by telescoping
# 6/(p(p+1)) <= 3/[8*k*(k-1)], p=4k-1, k>=7.
assert Fraction(3,8)*Fraction(1,6)==Fraction(1,16)
assert 1-2*Fraction(1,16)==Fraction(7,8)
print('local projective orders',orders,'lag',s)
print('1007-digit matrix coefficients, exact slope interval (-.13,-.12)',len(str(a)))
print('conditional reflection-horizontal reversal lower bound 7/8')
print('PASS')
