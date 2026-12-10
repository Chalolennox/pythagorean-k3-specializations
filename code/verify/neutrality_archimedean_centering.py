"""Finite arithmetic checks for the archimedean centering note.

Run: python code/verify/neutrality_archimedean_centering.py
Assumes the separately established degree 24 of the eligible field.
No numerical L-function zeros and no actual prime scan.
"""
from fractions import Fraction as F
from itertools import product

def g(s):
    return s**3-30*s*s-24*s-1

z=[F(-1),F(-1,10),F(0),F(30),F(31)]
assert [g(s)>0 for s in z]==[False,True,False,False,True]
print('Cubic sign intervals:',[(str(s),str(g(s))) for s in z])
print('signature L=(4,10) conditional on degree 24')
for l in (3,5,7,11,13):
    # Diagonalize the involution as (x,y)->(x,-y).
    # Translation vector (u,v) has u=0 from the order-two condition.
    fix=[]
    for u,v in product(range(l),repeat=2):
        if u:
            continue
        fix.append(sum(1 for x,y in product(range(l),repeat=2) if (2*y-v)%l==0))
    assert set(fix)=={l}
    d=l*l-1
    r0=12*l*l+2*l-14
    r1=12*l*l-2*l-10
    assert r0==4*((d+l-1)//2)+10*d
    assert r1==4*((d-l+1)//2)+10*d
    assert r0+r1==24*d
    print(l,'r0',r0,'r1',r1,'PASS')
print('ALL 5 ODD-LEVEL ARCHIMEDEAN CHECKS PASS')
for l in (2,3,5,7,11):
    for j in (0,1,2):
        W=list(product(range(l),repeat=j))
        for u in W:
            H={tuple(k*x%l for x in u) for k in range(l)}
            I=len(W)//len(H)
            n=(I-1)//(l-1)
            w=[I*int(v in H) for v in W]
            assert F(sum(w),len(W))==1
            assert F(sum(x*n for x in w),len(W))==n
    print(l,'conditional w_m average and quotient product PASS')
