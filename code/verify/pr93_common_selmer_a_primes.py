"""Stdlib-only exact residue checks for the common Selmer condition at p|a.
No independent local/global Selmer engine. Python 3.8+. Observed runtime 1.32 s.
"""
from fractions import Fraction as Q
from math import isqrt

def prime(p):
    return p>=2 and all(p%q for q in range(2,isqrt(p)+1))

def unit(x,p):
    x=Q(x);n,d=x.numerator,x.denominator;e=0
    assert n
    while n%p==0:n//=p;e+=1
    while d%p==0:d//=p;e-=1
    return e,n*pow(d,-1,p)%p

def chi(x,p):
    assert x%p
    return int(pow(x%p,(p-1)//2,p)==p-1)

def torsion_lines(roots,h,p):
    # F2 squareclass vectors, low 3 bits valuation, high 3 bits unit.
    rows={0}
    for i,r in enumerate(roots):
        val=bits=0;der=1
        for j,s in enumerate(roots):
            if i!=j:
                val|=1<<j;bits|=chi(h*(r-s),p)<<j;der=der*(r-s)%p
        bits|=chi(der,p)<<i
        rows.add(val|(bits<<3))
    assert len(rows)==4 and all(x^y in rows for x in rows for y in rows)
    return rows

counts={}
for p in range(5,500):
    if not prime(p):continue
    for k in (1,3,5):
        for sign in (-1,1):
            u=sign+p**k;v=1;a=1-u*u;b=u*u+1
            F=u**6-30*u**4-24*u*u-1
            dM=Q(-8*u*F,a**3*b);dL=Q(-6*a*b)
            eM,hM=unit(dM,p);eL,hL=unit(dL,p)
            assert (eM,eL)==(-3*k,k)
            ratio=hL*pow(hM,-1,p)*b*9*u%p
            assert chi(ratio,p)==chi(-1,p)
            assert ratio==-(pow(a//p**k,2,p)*b*pow(2*u,-1,p))**2%p
            roots=[x for x in range(p) if (x**3-8*sign)%p==0]
            assert len(roots)==(3 if p%3==1 else 1)
            if len(roots)==3:
                new=[9*u*b*r%p for r in roots]
                common=torsion_lines(roots,hM,p)&torsion_lines(new,hL,p)
                assert len(common)==(1 if p%12==7 else 4)
                key='split-zero' if p%12==7 else 'split-equal'
            else:
                assert pow(ratio,(p*p-1)//2,p)==1
                key='quadratic-equal'
            counts[key]=counts.get(key,0)+1
print('odd a-valuation residue checks:',counts)

P=(Q(1),Q(1))
def add(P,R):
    if P is None:return R
    if R is None:return P
    x,y=P;z,w=R
    if x==z and y==-w:return None
    m=(3*x*x-4*x+2)/(2*y) if x==z else (w-y)/(z-x)
    X=m*m+2-x-z;return X,m*(x-X)-y
R=add(P,P)
for n,p in [(2,7),(3,31)]:
    t=1-R[0];u,v=t.numerator,t.denominator;a=v*v-u*u
    assert p%24==7 and unit(a,p)[0]==1
    print('original branch:',n,'t=',t,'p=',p,'v_p(a)=1')
    R=add(R,P)
print('PASS')
