# python3 -B code/verify/rational_conic_norm_comparison.py
# Python 3.10+, SymPy, assertions enabled. Observed runtime about 0.6 s.
"""Rational conic comparison: exact primitive control norm and small target-support scan."""
from fractions import Fraction as Q
from math import gcd,isqrt
from sympy import factorint,legendre_symbol,Poly,symbols
r=symbols("r")
P=r**12+90*r**10+111*r**8-468*r**6+111*r**4+90*r**2+1
assert Poly(P,r).is_irreducible
def control(t):
    u,v=t.numerator,t.denominator
    U,V=u*u-v*v,u*u+v*v
    h=isqrt(V);assert h*h==V
    F=U**3-27*u*u*v*v*V
    C,E,d=9*u*v*h,U,3*U
    assert C*C-d*E*E==-3*F
    if abs(t)<1:
        assert 3*(C*C-d*E*E)==9*abs(F)
    return F
t={1:Q(0),2:Q(3,4)}
for n in range(2,12):t[n+1]=(2*t[n]-4)/t[n]**2-t[n-1]
for n in (2,3,5,6,9,12):control(t[n])
count=good=0
for b in range(2,21):
    for a in range(1,b):
        if gcd(a,b)>1:continue
        for sign in (1,-1):
            T=Q(sign*2*a*b,b*b-a*a)
            u,v=T.numerator,T.denominator
            F=control(T)
            ps=[p for p in factorint(abs(F)) if p not in (2,3,23)]
            count+=1
            good+=not any(p%3==2 and legendre_symbol(2*u*v,p)==-1 for p in ps)
assert (count,good)==(254,139)
print(count,good,count-good)
