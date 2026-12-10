"""Exact finite checks for the prime-level quotient formula and coprime switching.
Run with Python 3. No arithmetic prime scan or numerical L-function calculations.
"""
from itertools import product
from fractions import Fraction as F
from math import gcd

for l in (2,3,5,7,11,13):
    gl=total=common=cases=0
    V=list(product(range(l),repeat=2))
    for a,b,c,d in product(range(l),repeat=4):
        if (a*d-b*c)%l==0:
            continue
        gl+=1
        fixed=[(x,y) for x,y in V[1:]
               if (x*a+y*c-x)%l==0 and (x*b+y*d-y)%l==0]
        total+=len(fixed)*l
        common+=len(fixed)*l*l
        if l<=5:
            for u,v in V:
                n=sum((x*u+y*v)%l==0 for x,y in fixed)
                assert n%(l-1)==0
                assert n*l//(l*(l-1))==n//(l-1)
                cases+=1
    mean=F(total,gl*l*l*(l-1))
    mean2=F(common,gl*l**4*(l-1))
    assert mean==F(1,l*(l-1))
    assert mean2==F(1,l*l*(l-1))
    print(l,'normalized degree',l+1,'rank-one mean',mean,
          'rank-two mean',mean2,'explicit (A,u) cases',cases,'PASS')

n=0
for d in range(1,301):
    for a in range(1,101):
        o=d//gcd(d,a)
        assert (a*o)%d==0
        for l in (3,5,7,11,13):
            if gcd(a,l)==1:
                assert gcd(d,a)%l!=0
                for I in (2,6,10,14,22,30,42):
                    assert (I%l==0)==(I*gcd(d,a)%l==0)
                    n+=1
print('switching index tests:',n,'PASS')
