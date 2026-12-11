"""Exact checks for the CM class-polynomial budget and damping exponents."""
from fractions import Fraction as F
from math import isqrt
from sympy import factorint

for D in (100,1000,10000,100000):
    n=0; mass=F(0)
    for a in range(1,isqrt(D//3)+1):
        cnt=0
        for b in range(-a,a+1):
            cmax=(D+b*b)//(4*a)
            cnt+=max(0,cmax-a+1)
        assert cnt<=2*D
        n+=cnt; mass+=F(cnt,a)
    assert mass<=2*D*sum((F(1,a) for a in range(1,isqrt(D//3)+1)),F(0))
    print('reduced triple count and weighted bound',D,n,float(mass),'PASS')

# Necessary discriminant relation, not an endomorphism-ring computation.
js={-3:0,-4:1728,-7:-3375,-8:8000,-11:-32768,-12:54000,-16:287496,-19:-884736,-27:-12288000,-28:16581375,-43:-884736000,-67:-147197952000,-163:-262537412640768000}
checks=0
for D,j in js.items():
    assert j!=128
    for p in factorint(abs(128-j)):
        p=int(p)
        if not 5<=p<=100000:continue
        sq={x*x%p for x in range(p)}
        N=1+sum(1 if (v:=x*(x*x-2*x+2)%p)==0 else 2 if v in sq else 0 for x in range(p))
        tr=p+1-N
        if tr%p==0:continue
        assert (tr*tr-4*p)%D==0 and (k:=(tr*tr-4*p)//D)>0 and isqrt(k)**2==k
        checks+=1
        print('class-number-one ordinary reduction',D,p,tr,'PASS')
assert checks==13
print('class number one checks',checks)
for u in [F(1,4),F(2,3),F(3,4),F(9,10),F(1)]:
    a=-F(1,2)+(u+1)/4;b=F(1,2)+(u-3)/4
    assert a==b==(u-1)/4
    print('moment',u,'exponent',a,'PASS')
for d in [F(101,100),F(11,10),F(6,5),F(4,3),F(3,2)]:
    assert -F(1,2)+(3-d)/4==(1-d)/4<0
    print('damping',d,'exponent',(1-d)/4,'PASS')
