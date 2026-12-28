# python3 -B code/verify/full_multinorm_integer_witnesses.py
# Python 3.10+, standard library, assertions enabled. Observed runtime about 0.03 s.
"""Exact full-sextic support-primitive integer witnesses, original orbit."""
from math import gcd, prod
from fractions import Fraction as Q
# n, A,B,C,E,k, correction, complete archived prime list
ROWS = [
    (3,1,0,82824,19741,4,1,[307,7743563]),
    (6,460,89,71684712571940833268650528,11929478130443493336303,227349095,2,[631,6907,69736487,42860533277935211047396357]),
    (9,19414181619745779908,10379235288132057157,4392933115612692799982662129707988489148,163227189529659372976459680397907,2705706132708,1,[599,27269502419,505725298418800171,941088050120417071,949422469729513196700385704989772978754361])
]
t={1:Q(0),2:Q(3,4)}
for n in range(2,9):
    t[n+1]=(2*t[n]-4)/t[n]**2-t[n-1]
for n,A,B,C,E,k,e,ps in ROWS:
    u,v=t[n].numerator,t[n].denominator
    F=u**6-30*u**4*v**2-24*u**2*v**4-v**6
    assert abs(F)==prod(ps) and k!=0
    assert (A*A+3*B*B)*(C*C-2*u*E*E)==e*abs(F)*k*k
    assert gcd(A,B,F)==gcd(C,E,F)==gcd(k,F)==1
    print(n, 'PASS', 'H=', A*A+3*B*B)
