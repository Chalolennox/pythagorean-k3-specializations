"""Exact residue and formal-series tests for unramified relative norm quotient.
Requires SymPy, mpmath. Gamma tests numerical, not zero computations.
"""
import sympy as s
import mpmath as mp
from fractions import Fraction
u,w=s.symbols('u w')
g=lambda z:z**3-30*z**2-24*z-1
assert s.expand(g(1+3*u)/27)==u**3-9*u**2-9*u-2
assert s.expand((u**3-9*u**2-9*u-2).subs(u,w-1))==w**3-12*w**2+12*w-3
for t0 in (1,2):
    unit=2*t0*2%3
    if t0==1:
        assert unit==1 and (1+t0*t0)*pow(2*t0*(1+t0)%3,-1,3)%3==2
    else:
        assert unit==2 and (1-t0)*(1+t0*t0)%3==1
    print('3-adic squareclasses',t0,unit,'PASS')
for m in range(1,101):
    r=4*m;n=24*m*m;c=(n-r)//2
    assert 2*(r+c-1)-(n-1)==r-1
    assert 2*(r+c)-n==r and 2*c-n==-r
print('100 signature/trivial order tests PASS')
for f in range(1,13,2):
    coeff=[Fraction(0) for _ in range(61)]
    for j in range(1,60//f+1):
        coeff[j*f]=(1-(-1)**j)*Fraction(1,j)
    assert all(c==0 for i,c in enumerate(coeff) if i%2==0)
    assert coeff[f]==2
print('6 odd residue-degree log series checks PASS')
mp.mp.dps=45
R=lambda s:mp.sqrt(mp.pi)*mp.gamma(s/2)/mp.gamma((s+1)/2)
for z in [mp.mpc('.3','.7'),mp.mpc('1.2','3.1'),mp.mpc('.5','10'),mp.mpc('2.7','-1.1')]:
    assert abs(R(1-z)/R(z)-mp.tan(mp.pi*z/2))<mp.mpf('1e-42')
    assert abs(R(z+2)/R(z)-z/(z+1))<mp.mpf('1e-42')
print('8 numerical gamma ratio checks PASS (not a proof)')
