"""Exact symbolic and rational checks; no independent Selmer engine."""
from fractions import Fraction as Q
from math import lcm
import sympy as s
u,v,x=s.symbols('u v x');a=v*v-u*u;b=u*u+v*v
F=u**6-30*u**4*v*v-24*u*u*v**4-v**6
f=x**3+4*a/b*x-16*u*v/b;r=6*u*v/a;d=-8*u*v*F/(a**3*b)
m=9*u*v-3*a*x/2;N=-27*u*v*F/b
assert s.cancel(f.subs(x,r)-d)==0
assert s.cancel(f.subs(x,-2*r)+8*d)==0
assert s.cancel(d*(r-x)-(4/(9*a*a))**2*m*N)==0
assert s.cancel(s.resultant(f,m,x)-N)==0
D=F.subs(v,1);assert s.gcd(D,s.diff(D,u))==1
for expr in [u,1-u*u,1+u*u]:assert s.degree(s.gcd(D,expr),u)==0
print('symbolic identities, separability and support: PASS')
u,v=3,4;a=v*v-u*u;b=u*u+v*v;F=u**6-30*u**4*v*v-24*u*u*v**4-v**6

def x3(A,B,X,Y):
    assert Y*Y==X**3+A*X+B
    scale=1
    for q,k in [(A,4),(B,6),(X,2),(Y,3)]:
        for p,e in s.factorint(q.denominator).items():scale=lcm(scale,int(p)**((e+k-1)//k))
    A*=scale**4;B*=scale**6;X*=scale**2;Y*=scale**3
    assert all(z.denominator==1 for z in [A,B,X,Y])
    m=(3*X*X+A)/(2*Y);x2=m*m-2*X;y2=m*(X-x2)-Y
    m=(y2-Y)/(x2-X);return m*m-X-x2

d=Q(-6*a*b);X=Q(2*F,a);Y=Q(6*u*v*F,a*a)
L=x3(12*a*F*d*d,-16*F*F*d**3,d*X,d*d*Y)
d=Q(-8*u*v*F,a**3*b);X=Q(6*u*v,a)
M=x3(Q(4*a,b)*d*d,Q(-16*u*v,b)*d**3,d*X,d*d)
assert L==Q(893567495702100,607277449)
assert M==Q(3041693545310035200,1027651249)
print('nonintegral x(3Q):',L,M,'PASS')
count=0
for p in s.primerange(5,500):
    chi=lambda z: pow(z%p,(p-1)//2,p)
    for t in range(p):
        if (t**6-30*t**4-24*t*t-1)%p:continue
        a=1-t*t;b=1+t*t
        assert a*b*t%p
        assert chi(-6*a*b)==chi(2)
        assert chi(-6*t*pow(b,-1,p))==chi(2*t*pow(a,-1,p))
        assert chi(2*t*pow(a,-1,p)*(-8*t)*pow(a**3*b,-1,p))==chi(-b)
        count+=1
print('nodal residue checks:',count,'PASS')
