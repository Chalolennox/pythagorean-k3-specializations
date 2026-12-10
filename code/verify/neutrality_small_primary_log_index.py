"""Exact ambient local logarithmic-index checks; no reduction-prime scan."""
from fractions import Fraction as F
from itertools import product
from math import gcd

def expected(l,k):
    D=(l*l-1)*(l*l-l)
    p0=F(1,D*l*l)
    p1=F(l**3-2*l-1,D*l)+F(l*l-1,D*l*l)
    r0=F(1,l**6)
    r1=F((l*l-1)*(l**3-1),(l-1)*l**6)
    def rank1(k):return sum(F(1,l**(2*j)) for j in range(k))
    R=F(0)
    for j in range(1,k):R=r1*rank1(j)+r0*(2+R)
    return p1*rank1(k)+p0*(2+R)
for l,k in [(2,1),(2,2),(2,3),(3,1),(3,2),(5,1),(7,1)]:
    m=l**k;total=cnt=0
    vals={l**i:i for i in range(2*k+1)}
    for a,b,c,d in product(range(m),repeat=4):
        if (a*d-b*c)%l==0:continue
        x,y,z,t=a-1,b,c,d-1
        base=gcd(m*m,m*gcd(gcd(x,y),gcd(z,t)),x*t-y*z)
        for u,v in product(range(m),repeat=2):
            I=gcd(base,m*u,m*v,x*v-z*u,y*v-t*u)
            total+=vals[I];cnt+=1
    e=F(total,cnt)
    assert e==expected(l,k),(l,k,e,expected(l,k))
    print(l,k,cnt,e,'PASS')
