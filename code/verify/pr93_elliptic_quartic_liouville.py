from fractions import Fraction as Q
from math import isqrt,gcd
from sympy import symbols, factor_list, gcd as pgcd, diff, resultant, expand, legendre_symbol
x=symbols('x'); G=x**24-126*x**20+111*x**16-36*x**12+111*x**8-126*x**4+1
h=(x**4+2*x*x-1)/2; P=x*(1-x**8)
assert factor_list(G)==(1,[(G,1)])
assert pgcd(G,diff(G,x))==pgcd(G,P)==pgcd(G,h)==pgcd(P,h)==pgcd(P,diff(P,x))==1
assert resultant(G,h,x)==54**4
assert G.subs(x,7)%19==0 and diff(G,x).subs(x,7)%19==9
assert h.subs(x,7)%19==14 and legendre_symbol(14,19)==-1
r=symbols('r');D=lambda t:t**6-30*t**4-24*t*t-1
F12=r**12-6*r**10-15*r**8+100*r**6-189*r**4+162*r**2-54
assert expand(D(1-r*r))==F12 and factor_list(F12)==(1,[(F12,1)])
print('G and F12 irreducible; gcds PASS; resultant',resultant(G,h,x),'Hensel witness (19,7,14,9)')
for p in (19,83,467):
    roots=[]
    for a in range(1,p):
        if int(G.subs(x,a))%p:continue
        hh=(a**4+2*a*a-1)*pow(2,-1,p)%p
        roots.append((a,int(legendre_symbol(hh,p))))
    dr=[a for a in range(p) if D(a)%p==0]
    print('prime',p,'D roots',len(dr),'G roots',len(roots),'quartic accessible roots',sum(e==1 for _,e in roots),roots)
    assert (len(dr),len(roots),sum(e==1 for _,e in roots))=={19:(2,4,0),83:(6,8,4),467:(2,4,2)}[p]

def add(A,B):
    if A is None:return B
    if B is None:return A
    x,y=A;u,v=B
    if x==u and y==-v:return None
    l=(3*x*x+8*x-4)/(2*y) if x==u else (v-y)/(u-x)
    z=l*l-4-x-u;return z,l*(x-z)-y
R=(Q(2),Q(4)); A=None
for n in range(1,22):
    A=add(A,R)
    if n%2==0:continue
    X,Y=A; z=X/2;c,d=isqrt(z.numerator),isqrt(z.denominator)
    assert z==Q(c*c,d*d) and gcd(c,d)==1 and c%2==d%2==1
    w=c*d;Z=isqrt((c**4+2*c*c*d*d-d**4)//2);H=(c**4+d**4)//2
    assert 2*Z*Z==c**4+2*c*c*d*d-d**4
    u=(d**4-c**4)//2;v=w*w
    assert u==w*w-Z*Z and H*H==u*u+v*v
    F=u**6-30*u**4*v*v-24*u*u*v**4-v**6
    assert F==Z**12-6*Z**10*w*w-15*Z**8*w**4+100*Z**6*w**6-189*Z**4*w**8+162*Z**2*w**10-54*w**12
    assert c*d*(d**8-c**8)//4==w*(w*w-Z*Z)*H
    a=Q(c,d);r=Q(Z,w);s=Q(H,w*w)
    assert s*s==(r*r-1)**2+1 and a*a==s+r*r-1
    assert 64*a**12*D(1-r*r)==G.subs(x,a)
    assert a*(1-a**8)==4*a**5*(1-r*r)*s
    if n==3:print('3P: c,d,w,Z,H,F,P',c,d,w,Z,H,F,w*u*H)
print('11 odd specializations n<=21: integer and quotient identities PASS')
from sympy import jacobi_symbol
E=[0,1,2,3,-20]
for n in range(5,101):
    m=n//2
    E.append(E[m+2]*E[m]**3-E[m-1]*E[m+1]**3 if n%2 else E[m]*(E[m+2]*E[m-1]**2-E[m-2]*E[m+1]**2)//2)
assert all(a%12==n%12 for n,a in enumerate(E))
for n in range(1,51,2):
    assert E[2*n]%(2*E[n])==0 and (E[2*n]//(2*E[n]))%12==1
print('EDS congruence modulo 12: n<=100; odd duplication ratios: n<=49 PASS')
A=None; signs=[]
for n in range(1,22):
    A=add(A,R)
    if n%2==0:continue
    a=A[0]/2;c,d=isqrt(a.numerator),isqrt(a.denominator);w=c*d
    Z=isqrt((c**4+2*w*w-d**4)//2);H=(c**4+d**4)//2
    u=w*w-Z*Z;v=w*w;F=u**6-30*u**4*v*v-24*u*u*v**4-v**6
    assert w==abs(E[n]) and Z*H==abs(E[2*n]//(2*E[n]))
    assert gcd(Z*H,6)==1 and F%8==7 and F%3
    j=jacobi_symbol(Z,abs(F));assert j==jacobi_symbol(3,Z)==jacobi_symbol(3,H)==(-1 if n%3==0 else 1)
    signs.append(int(j))
print('Z reciprocity n=1,3,...,21:',signs,'PASS')
