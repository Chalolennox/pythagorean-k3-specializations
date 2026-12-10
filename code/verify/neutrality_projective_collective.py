"""Exact finite checks of symmetric projective-slope majorants.
Run: python code/verify/neutrality_projective_collective.py
No prime scan or numerical zeros.
"""
from fractions import Fraction
from itertools import product

for ell in (2,3,5,7,11):
    classes={}
    for a,b,c,d in product(range(ell),repeat=4):
        if (a*d-b*c)%ell==0:
            continue
        j=2 if (a,b,c,d)==(1,0,0,1) else int(((a-1)*(d-1)-b*c)%ell==0)
        classes[j]=classes.get(j,0)+1
    total=sum(classes.values())*ell**4
    means=[0,0]
    second=[0,0]
    cross=0
    for j,count in classes.items():
        W=list(product(range(ell),repeat=j))
        zero=(0,)*j
        m=count*ell**(4-2*j)
        for u,v in product(W,repeat=2):
            span={tuple(k*x%ell for x in u) for k in range(ell)}
            span2={tuple((a*x+b*y)%ell for x,y in zip(u,v))
                   for a,b in product(range(ell),repeat=2)}
            dim=j-int(u!=zero)
            w=ell**dim*int(v in span)
            cp=ell**j*int(u==zero)-1
            c=w-1
            h=int(j>0)
            da=int(j==2)
            Sminus=Fraction(cp,ell)
            Splus=c+Sminus
            M=Sminus+Fraction(h,ell)
            R=Splus+Fraction(h,ell)+da
            H=int(j==1 and u==zero)
            common_order=ell**j//len(span2)
            assert R==ell*Fraction(common_order-1,ell-1)
            assert M>=H>=0 and M+da>=int(dim>0)
            assert R>=w*int(dim>0)>=0
            assert R>=ell*int(common_order>1)
            means[0]+=m*M
            means[1]+=m*R
            second[0]+=m*Sminus*Sminus
            second[1]+=m*Splus*Splus
            cross+=m*Sminus*Splus
    n=Fraction(means[0],total)
    p=Fraction(means[1],total)
    assert n==Fraction(ell*ell-2,ell*(ell-1)**2*(ell+1))
    assert p==Fraction(1,ell*(ell-1))
    assert Fraction(second[0],total)==Fraction(1,ell*ell)
    assert Fraction(second[1],total)==Fraction(ell+1,ell*ell)
    assert Fraction(cross,total)==Fraction(1,ell*ell)
    print(ell,n,p,Fraction(second[0],total),Fraction(second[1],total),
          Fraction(cross,total),'PASS')
print('ALL FIVE PROJECTIVE SPECTRUM CHECKS PASS')
