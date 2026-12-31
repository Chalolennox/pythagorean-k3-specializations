"""Exact small witnesses and joint reciprocity replay. No large prime cutoff scan."""
from fractions import Fraction as Q
from math import gcd,isqrt
from sympy import symbols,discriminant,resultant,factor_list,jacobi_symbol,legendre_symbol
x=symbols('x');G=x**24-126*x**20+111*x**16-36*x**12+111*x**8-126*x**4+1
h=(x**4+2*x*x-1)/2
assert factor_list(G)==(1,[(G,1)])
assert abs(discriminant(G,x))==2**204*3**72*23**8
assert resultant(G,h,x)==54**4
assert G.subs(x,7)%19==0 and h.subs(x,7)%19==14 and legendre_symbol(14,19)==-1
print('degree24 field, discriminant, h norm and nonsquare witness PASS')
D=lambda t:t**6-30*t**4-24*t*t-1
B=lambda t:t*(-t**3+30*t+2)
def ch(a,p):
    q=pow(a%p,(p-1)//2,p)
    assert q in (0,1,p-1)
    return -1 if q==p-1 else q
def add(A,B,p):
    if A is None:return B
    if B is None:return A
    x,y=A;u,v=B
    if x==u and (y+v)%p==0:return None
    l=((3*x*x+8*x-4)*pow(2*y,-1,p) if x==u else (v-y)*pow(u-x,-1,p))%p
    z=(l*l-4-x-u)%p;return z,(l*(x-z)-y)%p
def depth(p,n):
    m=p*p; w=[0,1,2,3,-20]; half=pow(2,-1,m)
    for i in range(5,n+2):
        k=i//2
        w.append((w[k+2]*w[k]**3-w[k-1]*w[k+1]**3 if i%2 else w[k]*(w[k+2]*w[k-1]**2-w[k-2]*w[k+1]**2)*half)%m)
    t=w[n-1]*w[n+1]*pow(w[n]**2,-1,m)%m
    assert D(t)%p==0
    return (D(t)%m)//p
rows=[(2089,377,(-1,-1,-1),512),(2477,25,(-1,-1,1),937),(197,59,(-1,1,-1),98),(197,33,(-1,1,1),63),(1901,823,(1,-1,-1),1232),(1901,85,(1,-1,1),911),(1229,329,(1,1,-1),1032),(1229,137,(1,1,1),835),(12113,2125,(1,1,-1),6601),(11369,263,(1,1,1),437)]
for p,n,expected,e in rows:
    assert p%4==1 and n%2==1 and all(p%d for d in range(2,isqrt(p)+1))
    A=None
    for i in range(n):A=add(A,(2,4),p)
    X,Y=A;t=(pow(X,-1,p)-X*pow(4,-1,p))%p
    a=next(i for i in range(1,p) if 2*i*i%p==X)
    b=Y*pow(2*X,-1,p)*a%p
    assert (2*b*b-a**4-2*a*a+1)%p==0 and D(t)%p==0 and int(G.subs(x,a))%p==0
    tri=ch(69,p),ch(B(t),p),ch(b,p)
    assert tri==expected and depth(p,n)==e and e!=0
    if p in (12113,11369):assert (ch(2*t*(1-t*t),p),ch(2,p),ch(3,p))==(1,1,-1)
    print('witness',p,n,'t,x,y',t,a,b,'triple',tri,'eligibility',ch(2*t*(1-t*t),p),'D/p',e)
print('all eight triples realized at exact depth one; extra pair agrees on eligibility, 2,3,-1 PASS')
w=[0,1,2,3,-20]
for n in range(5,43):
    k=n//2
    w.append(w[k+2]*w[k]**3-w[k-1]*w[k+1]**3 if n%2 else w[k]*(w[k+2]*w[k-1]**2-w[k-2]*w[k+1]**2)//2)
for n in range(1,42,2):
    t=Q(w[n-1]*w[n+1],w[n]**2);u,v=t.numerator,t.denominator
    z=isqrt(v-u);assert z*z==v-u
    F=u**6-30*u**4*v*v-24*u*u*v**4-v**6;N=abs(F)
    assert gcd(N,138)==1
    C=int(jacobi_symbol(69,N));S=int(jacobi_symbol(u*(-u**3+30*u*v*v+2*v**3),N)) if N>1 else 1
    J=int(jacobi_symbol(z,N))
    assert C*J==-ch(F,23)
    assert S*J==(1 if F>0 else -1)*(1 if n%5==0 else -1)
print('combined laws: 21 odd indices n<=41 PASS')
