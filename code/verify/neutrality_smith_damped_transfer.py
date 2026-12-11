"""Exact finite-quotient coefficient and exponent checks for Smith damped transfer."""
from math import gcd
from sympy import divisors, mobius
from fractions import Fraction as F

cases=0; sharp=0
for a in range(1,10):
    for b in range(a,37,a):
        rs=list(map(int,divisors(b)))
        for x in range(a):
            for y in range(b):
                A=gcd(gcd(a,b),gcd(x,y))
                K=gcd(a*b,gcd(a*y,b*x))
                assert K%(A*A)==0
                w={e:gcd(a,e)*gcd(b,e) if x%gcd(a,e)==0 and y%gcd(b,e)==0 else 0 for e in rs}
                for r in rs:
                    c=sum(int(mobius(r//e))*w[e] for e in rs if r%e==0)
                    assert abs(c)<=r*gcd(r,A)
                    assert abs(c)**3<=r**4*A**2
                    cases+=1
                    sharp+=abs(c)==r*gcd(r,A)
print('Smith primitive coefficient checks',cases,'sharp',sharp,'PASS')
for delta in [F(27,20),F(7,5),F(3,2),F(2),F(5,2)]:
    theta=F(3,10)
    small=-F(1,2)+theta*(3-delta)
    large=theta*(F(4,3)-delta)
    assert small==large and small<0
    print(delta,small,large,'PASS')
assert F(3,10)*(F(2,3)+1)-F(1,2)==0
assert 1+F(3,10)*(F(2,3)-4)==0
