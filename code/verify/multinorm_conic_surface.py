# python3 -B code/verify/multinorm_conic_surface.py
# Python 3.10+, SymPy, assertions enabled. Observed runtime about 1.1 s.
# Python 3 + SymPy. Exact local norm certificates, then interpolation.
from fractions import Fraction as Q
from sympy import factorint, primerange, legendre_symbol, sqrt_mod, symbols, Rational, interpolate, expand, gcd, diff, degree, sign
from math import isqrt, prod

def vunit(a,p):
    a=Q(a); n,d=a.numerator,a.denominator; k=0
    while n%p==0: n//=p;k+=1
    while d%p==0: d//=p;k-=1
    m=p if p!=2 else 8
    return k,n*pow(d,-1,m)%m

def hilbert(a,b,p):
    if p==0:return -1 if a<0 and b<0 else 1
    r,u=vunit(a,p);s,v=vunit(b,p)
    if p==2:return (-1)**(((u-1)*(v-1)//4+r*(v*v-1)//8+s*(u*u-1)//8)%2)
    return int((-1)**((r*s*((p-1)//2))%2)*int(legendre_symbol(u,p))**(s%2)*int(legendre_symbol(v,p))**(r%2))

# Prime factors from main:data/factorizations.json; large primalities reused.
rows={3:(-40,9,[307,7743563]),6:(-2047837,2965284,[631,6907,69736487,42860533277935211047396357]),9:(360706316862320,1115133122044881,[599,27269502419,505725298418800171,941088050120417071,949422469729513196700385704989772978754361])}
T=[Rational(0)];AA=[1];BB=[0]
for n,(u,v,ps) in rows.items():
    F=u**6-30*u**4*v*v-24*u*u*v**4-v**6
    X=abs(F);assert F<0 and X==prod(ps) and isqrt(v)**2==v
    d=2*u;df=factorint(abs(d));print(n,'d factor',df,flush=True)
    H0=prod(p for p in ps if hilbert(d,p,p)==-1)
    assert all(p%3==1 for p in ps if H0%p==0)
    S=sorted({2,3,*map(int,df),*ps})
    bad=[p for p in S+[0] if hilbert(d,Q(X,H0),p)==-1]
    print('H0',H0,'bad before',bad,flush=True)
    found=None
    for q in [1,*map(int,primerange(7,200000))]:
        if q!=1 and (q%3!=1 or q in S or int(legendre_symbol(d,q))!=1):continue
        if all(hilbert(d,Q(X,H0*q),p)==1 for p in S+[0]+([q] if q!=1 else [])):
            found=q;break
    assert found
    assert found == {3:1, 6:67, 9:1471}[n]
    hps=[p for p in ps if H0%p==0]+([found] if found!=1 else [])
    A,B=1,0
    for p in hps:
        for r0 in sqrt_mod(-3,p,all_roots=True):
            a,b=p,int(r0)
            while b*b>p:a,b=b,a%b
            delta=p-b*b
            if delta>=0 and delta%3==0 and isqrt(delta//3)**2==delta//3:
                x,y=b,isqrt(delta//3);break
        else:raise RuntimeError(p)
        A,B=A*x-3*B*y,A*y+B*x
    H=H0*found;assert A*A+3*B*B==H
    assert all(hilbert(d,Q(X,H),p)==1 for p in S+[0]+([found] if found!=1 else []))
    print('q',found,'H',H,'A,B',A,B,flush=True)
    T.append(Rational(u,v));AA.append(A);BB.append(B)
t=symbols('t')
A=interpolate(list(zip(T,AA)),t);B=interpolate(list(zip(T,BB)),t)
H=expand(A*A+3*B*B);D=t**6-30*t**4-24*t*t-1
assert [degree(A),degree(B),degree(H)]==[3,3,6]
assert all(degree(g)==0 for g in [gcd(A,B),gcd(H,diff(H,t)),gcd(H,D)])
assert H.subs(t,0)==1 and all(sign(D.subs(t,z))==-1 for z in T[1:])
assert [A.subs(t,z) for z in T]==AA and [B.subs(t,z) for z in T]==BB
print('degree-6 interpolation, coprime and squarefree checks: PASS')
