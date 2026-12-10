"""Exact four-field character identity and local inertia coset counts.
Abstract finite group checks; not computation of class numbers or L-values.
"""
from itertools import product
from fractions import Fraction

for l in (2,3,5,7,11):
    h=(l*l-1)*(l*l-l); G=l*l*h; count=0
    for a,b,c,d in product(range(l),repeat=4):
        if (a*d-b*c)%l==0:continue
        ident=(a,b,c,d)==(1,0,0,1)
        im={(((1-a)*x-b*y)%l,(-c*x+(1-d)*y)%l)
            for x,y in product(range(l),repeat=2)}
        n=l*l//len(im)
        for u in product(range(l),repeat=2):
            chi=(n if u in im else 0)-1
            reg=G if ident and u==(0,0) else 0
            permM=h if ident else 0
            assert Fraction(reg-permM,h)==ident*chi
            assert Fraction(chi)-Fraction(reg-permM,h)==(1-ident)*chi
            count+=1
    assert count==G
    print(l,G,'PASS')

for l in (3,5,7,11,13,17,19,23):
    d=next(d for d in range(2,l) if pow(d,(l-1)//2,l)==l-1)
    n0=n1=0
    for a,b in product(range(l),repeat=2):
        if not (a or b):continue
        norm=(a*a-d*b*b)%l
        assert norm!=0
        det1=((1-a)*(1+a)+d*b*b)%l
        assert (det1==0)==(norm==1)
        n1+=det1==0
        det0=((1-a)**2-d*b*b)%l
        n0+=det0==0
        assert (det0==0)==(a==1 and b==0)
    assert n0==1 and n1==l+1
    for c in range(2,l):
        assert sum((1-a)*(1-c)%l==0 for a in range(1,l))==1
    print(l,'Cartan',n0,'non-Cartan',n1,'ordinary 1/(l-1) PASS')
