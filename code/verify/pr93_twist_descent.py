"""Exact arithmetic checks for moving twist root-number descent (PR93 section39).
The two complete factorizations are inherited from data/factorizations.json;
no new primality proof or independent root-number engine is claimed.
Requires SymPy.
"""
from fractions import Fraction as Q
from math import gcd, prod
from sympy import jacobi_symbol, factorint
P=(Q(1),Q(1))
def add(A,B):
    if A is None:return B
    if B is None:return A
    x,y=A;u,v=B
    if x==u and y==-v:return None
    l=(v-y)/(u-x) if x!=u else (3*x*x-4*x+2)/(2*y)
    w=l*l+2-x-u
    return w,l*(x-w)-y
def D(u,v):return u**6-30*u**4*v**2-24*u*u*v**4-v**6
def sg(x):return 1 if x>0 else -1
arch={5:[2851,12281,2694341003516553346451],
      7:[2479847,6272027,346414885467478394713,1504836637469463028067]}
A=None;count=0;pos=0;neg=0
for n in range(1,61):
    A=add(A,P)
    if n%6 not in (1,5):continue
    t=1-A[0];u,v=t.numerator,t.denominator;d=(1+t)/(1-t);a,b=d.numerator,d.denominator
    F=D(u,v);c=u*u+v*v
    assert v%2==1 and u%8==0 and v%3!=0 and u%3==0
    assert a%8==b%8 and a%3==b%3 and gcd(a*b,6)==1
    assert gcd(a*b,F*c)==1
    assert int(jacobi_symbol(-1,abs(a*b)))==sg(d)
    count+=1;pos+=d>0;neg+=d<0
    if n in arch:
        ps=arch[n];assert prod(ps)==abs(F)
        g=2*u*v*(v*v-u*u)
        ws={k:prod(-int(jacobi_symbol(k*g,p)) for p in ps) for k in (1,-1,3,-3)}
        assert all(int(jacobi_symbol(a*b,p))==int(jacobi_symbol(-3,p)) for p in ps)
        ram=prod(int(jacobi_symbol(-1,p)) for p,e in factorint(abs(a*b)).items() if e%2)
        assert ram==sg(d)
        wm=ram*prod(-int(jacobi_symbol(a*b*g,p)) for p in ps)
        wr=ram*prod(-int(jacobi_symbol(-a*b*g,p)) for p in ps)
        assert wm==sg(d)*ws[-3] and wr==sg(d)*ws[3]
        print(n,'t=',t,'delta=',d,'fixed signs=',ws,'moving=',wm,wr)
print('local and reciprocity certificates:',count,'positive delta',pos,'negative delta',neg,'PASS')
# Non-torsion certificate at n=2 on reflected twist: integral short model.
x,y=Q(350),Q(9800);a4,a6=34300,41160000
assert y*y==x**3+a4*x+a6
l=(3*x*x+a4)/(2*y)
X=l*l-2*x;Y=l*(x-X)-y
assert (X,Y)==(Q(-1119,4),Q(24879,8))
print("nonintegral doubled point PASS")
