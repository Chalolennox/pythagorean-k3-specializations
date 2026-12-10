"""Exact projected relative cyclic spectrum identities and p83 coefficient.
No numerical L-function zero computation.
"""
from itertools import product
from math import log, sqrt, pi
for l in (3,5,7,11):
    cnt=0
    for a,b,c,d in product(range(l),repeat=4):
        if (a*d-b*c)%l==0:continue
        ident=(a,b,c,d)==(1,0,0,1)
        img={(((1-a)*x-b*y)%l,(-c*x+(1-d)*y)%l)
             for x,y in product(range(l),repeat=2)}
        h=int(len(img)<l*l and not ident)
        fixed=l*l//len(img)
        for yes,mult in [(True,len(img)),(False,l*l-len(img))]:
            if not mult:continue
            chi=fixed*yes-1
            g=(1-ident)*chi
            H=int(h and yes)
            assert g==l*H-h
            assert abs(g)<=l-1
            cnt+=mult
    print(l,cnt,'cyclic projection identities PASS')
for f in range(1,25):
    for k in range(1,25):
        assert 1-(-1)**(f*k)==(2 if f%2 and k%2 else 0)
print('576 odd-degree/odd-power projection checks PASS')
p=83
roots=[]
for t in range(p):
    if (t**6-30*t**4-24*t*t-1)%p:continue
    ys=[y for y in range(p) if (y*y-(1-t)*(1+t*t))%p==0]
    bs=[b for b in range(p) if (b*b-2*t*(1-t*t))%p==0]
    if ys and bs:
        assert len(ys)==len(bs)==2
        assert (6*t**5-120*t**3-48*t)%p!=0
        roots.append((t,ys,bs))
n=sum(len(y)*len(b) for _,y,b in roots)
assert n==12 and p%3==2
print('p83',roots,'degree-one count',n,'Landau Fourier coefficient',-n*log(p)/(pi*sqrt(p)), 'each-sign GRH lower bound',n*log(p)/(2*pi*sqrt(p)),'PASS')
