"""Exact elementary checks for prime-Smith side-experiment synthesis."""
from math import gcd,isqrt
from fractions import Fraction as F
from sympy import factorint

c=0
for t,n in [(0,1),(0,2),(1,1),(1,2),(1,3),(0,5),(1,7)]:
    for x in range(-20,21):
        for y in range(1,21):
            g=gcd(x,y)
            N=x*x+t*x*y+n*y*y
            assert gcd(x,-n*y,y,x+t*y)==g
            assert N%g**2==0
            assert gcd(x//g,-n*y//g,y//g,(x+t*y)//g)==1
            assert x*(x+t*y)+n*y*y==N
            c+=1
print('quadratic multiplication Smith/content checks',c,'PASS')
for M in [100,1000,10000]:
    sf=[m for m in range(1,M+1) if all(e==1 for e in factorint(m).values())]
    for S in [1,2,5,10,30,100]:
        count=sum(isqrt(M//s) for s in sf if s<=S)
        assert count*count<=4*M*S
print('18 squarefree-kernel count checks PASS')
for d in [F(1,100),F(1,200),F(1,1000)]:
    exponent=-F(1,20)+F(33,5)*d
    assert exponent==(F(1,2)+4*d)*F(7,5)-F(3,4)+d
    print('delta',d,'rank5 exponent',exponent)
