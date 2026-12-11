"""Replay exact quadratic-order marked-annihilator determinant checks."""
from math import gcd
from fractions import Fraction as F
from sympy import divisors
checks=0; independent=0
for t,k in [(0,1),(0,2),(1,1),(1,2),(1,3)]:
    D=4*k-t*t
    for x in range(-8,9):
        for y in range(1,9):
            if gcd(x,y)!=1: continue
            n=x*x+t*x*y+k*y*y
            if n<2: continue
            w=(-x*pow(y,-1,n))%n
            assert (w*w-t*w+k)%n==0
            for d in divisors(n):
                d=int(d)
                for a in range(-4,5):
                    for b in range(-4,5):
                        if (a+b*w)%d: continue
                        N=a*a+t*a*b+k*b*b
                        det=x*b-y*a
                        assert det%d==0
                        tr=2*x*a+t*(x*b+y*a)+2*k*y*b
                        assert 4*n*N-tr*tr==D*det*det
                        if det:
                            assert 4*n*N>=D*d*d
                            independent+=1
                        checks+=1
assert (checks,independent)==(47512,45086)
print('exact cyclic quotient annihilator checks:',checks,'independent:',independent,'PASS')
for e in [F(1,20),F(1,100),F(1,1000)]:
    delta=e/100; eta=e/10; eps=e/10
    assert delta<eta
    assert -e+9*delta+2*eta+eps<0
    assert -e+11*delta+3*eta+eps<0
    print('margin',e,'original',-e+9*delta+2*eta+eps,'scaled',-e+11*delta+3*eta+eps)
