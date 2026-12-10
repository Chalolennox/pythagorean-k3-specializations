"""Exhaustive finite affine checks for nonabelian companion obstruction."""
from itertools import product
from fractions import Fraction
for l in (3,5,7,11):
    D=(l*l-1)*(l*l-l)
    hcount=ss=sa=ip=0
    gcount=0
    for a,b,c,d in product(range(l), repeat=4):
        if (a*d-b*c)%l==0: continue
        identity=(a,b,c,d)==(1,0,0,1)
        h=not identity and ((a-1)*(d-1)-b*c)%l==0
        hcount+=h
        image={(((a-1)*x+b*y)%l,(c*x+(d-1)*y)%l) for x,y in product(range(l),repeat=2)}
        nf=l*l//len(image)
        su=0
        for u in product(range(l),repeat=2):
            chi=(nf if u in image else 0)-1
            g=0 if identity else chi
            assert g==l*int(h and u in image)-int(h)
            su+=g; ss+=g*g;sa+=abs(g);ip+=g*chi;gcount+=1
        assert su==0
    assert gcount==D*l*l
    assert hcount==l**3-2*l-1
    var=Fraction(ss,gcount*l*l)
    assert var==Fraction(hcount,D)*Fraction(l-1,l*l)
    assert Fraction(sa,gcount*l)==2*var
    assert Fraction(ip,gcount)==1-Fraction(1,l*(l-1))
    print(l,gcount,hcount,var,Fraction(ip,gcount),'PASS')
