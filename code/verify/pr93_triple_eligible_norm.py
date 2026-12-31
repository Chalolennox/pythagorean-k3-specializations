"""Exact eligible-prime collisions at lags 1,2 and one-coordinate triple norm.

Run: python code/verify/pr93_triple_eligible_norm.py
Requires SymPy. All primalities checked are <2**64.
"""
from fractions import Fraction
from math import prod
import warnings
import sympy as s

warnings.filterwarnings("ignore", category=s.utilities.exceptions.SymPyDeprecationWarning)
t, u = s.symbols("t u")

def D(x):
    return x**6-30*x**4-24*x**2-1

def psi(x,y):
    return (x*y-1)**2+4*(x+y-1)

def gamma(x):
    return 2*x*(1-x*x)

def leg(a,p):
    a=int(a)%p
    if not a: return 0
    v=pow(a,(p-1)//2,p)
    assert v in (1,p-1)
    return 1 if v==1 else -1

def gcd_mod(p,*polys):
    result=s.Poly(polys[0],t,modulus=p)
    for pol in polys[1:]:
        result=s.gcd(result,s.Poly(pol,t,modulus=p))
    return result

def roots(poly,p,var=t):
    P=s.Poly(poly,var,modulus=p)
    assert not P.is_zero
    out=[]
    for f,e in s.factor_list(P)[1]:
        if f.degree()==1:
            a,b=map(int,f.all_coeffs())
            out.append((-b*pow(a,-1,p))%p)
    return sorted(out)

def add(R,S,p):
    if R is None:return S
    if S is None:return R
    x,y=R;X,Y=S
    if x==X:
        if (y+Y)%p==0:return None
        m=(3*x*x-4*x+2)*pow(2*y,-1,p)%p
    else:m=(Y-y)*pow(X-x,-1,p)%p
    z=(m*m+2-x-X)%p
    return z,(m*(x-z)-y)%p

def mul(n,p):
    R=None;S=(1,1)
    while n:
        if n&1:R=add(R,S,p)
        S=add(S,S,p);n//=2
    return R

def prime_factors(N):
    N=abs(int(N))
    f=s.factorint(N)
    assert prod(p**e for p,e in f.items())==N
    assert all(p<2**64 and s.isprime(p) for p in f)
    return f

def eligible(x,p):
    return int(D(x))%p==0 and leg(gamma(x),p)==1

def run():
    R=s.resultant(D(u),psi(t,u),u)
    lin=s.Poly(s.subresultants(D(u),psi(t,u),u)[-2],u)
    A=lin.coeff_monomial(u);B=lin.coeff_monomial(1)
    print("R",R)
    f1=prime_factors(s.resultant(D(t),R,t))
    assert f1=={2:18,3:30,7:1,103:1,113:3,13085561:2}
    print("lag1 resultant",f1)
    for p in f1:
        if p<5:continue
        g=gcd_mod(p,D(t),R)
        rr=roots(g.as_expr(),p)
        for a in rr:
            z=1-a
            # Both branches require z or 2z to be a square.
            assert (leg(z,p)==leg(2*z,p)==-1 or
                    leg(gamma(a),p)==-1)
        print("lag1",p,"roots",rr,
              [(leg(1-a,p),leg(2*(1-a),p),leg(gamma(a),p)) for a in rr])
    f2=prime_factors(s.resultant(R,A,t))
    assert f2=={2:12,3:24,47:2,947:2,36997:2,2325076196570957:2}
    print("lag2 distinct resultant",f2)
    for p in f2:
        if p<5:continue
        g=gcd_mod(p,R,A,B)
        for a in roots(g.as_expr(),p):
            z=1-a
            cand=roots(s.gcd(s.Poly(psi(a,u),u,modulus=p),
                             s.Poly(D(u),u,modulus=p)).as_expr(),p,u)
            chars=[leg(gamma(b),p) for b in cand]
            plausible=(leg(z,p)>=0 or leg(2*z,p)>=0) and leg(z*(z*z-2*z+2),p)>=0
            assert not plausible or chars.count(1)<2
            print("lag2 distinct",p,a,"curve",leg(z*(z*z-2*z+2),p),
                  "classes",leg(z,p),leg(2*z,p),"neighbor roots",cand,"chars",chars)
    # t=1 gives D(-1)=-54. t^2=-1 gives the repeated root u=2-t.
    assert D(-1)==-54
    assert s.rem(D(2-t),t*t+1,t)==772*t+20
    assert prime_factors(s.resultant(t*t+1,D(2-t),t))=={2:5,18637:1}
    p=18637;a=-20*pow(772,-1,p)%p
    b=(2-a)%p
    assert (a,b)==(3766,14873)
    assert leg(1-a,p)==-1 and leg(2*(1-a),p)==1 and eligible(b,p)
    r=9368
    assert mul(r,p) is None
    for q in prime_factors(r):assert mul(r//q,p) is not None
    assert add(mul(r//2,p),(0,0),p)==((1-a)%p,0)
    assert add(((1-a)%p,0),(1,1),p)[0]==(1-b)%p
    assert add(((1-a)%p,0),(1,-1%p),p)[0]==(1-b)%p
    print("repeated-root actual exception",p,"center index",r//2,"mod",r)
    # p=23 never contributes on either branch.
    p=23
    assert mul(10,p) is None and mul(5,p)==(0,0)
    for i in range(10):
        Q=mul(i,p)
        if Q is not None:assert not eligible((1-Q[0])%p,p)
    assert prime_factors(s.discriminant(D(t),t))=={2:6,3:18,23:2}
    assert s.Poly(D(t),t).is_irreducible
    # A single sextic-field principal ideal, with a cubic generator.
    G=(t-u)*psi(t,u)
    S=s.resultant(D(u),G,u)
    assert s.expand(S-D(t)*R)==0
    # Nontrivial quadratic splitting extension: root 88 mod113 is ineligible
    # at an unramified prime.
    assert int(D(88))%113==0 and leg(gamma(88),113)==-1
    a,b=31,49
    H=(a-b*u)*((a*u-b)**2+4*b*(a+b*u-b))
    N=s.resultant(D(u),H,u)
    assert N==b**18*S.subs(t,s.Rational(a,b))
    factors=prime_factors(N)
    assert factors=={2:3,3:10,23:1,83:1,823:1,1379423:1,2060749:1,5982317269:1}
    split=[]
    for p in factors:
        if p<5 or p==23:continue
        g=s.gcd(s.Poly(D(u),u,modulus=p),s.Poly(H,u,modulus=p))
        for x in roots(g.as_expr(),p,u):
            if leg(gamma(x),p)==1:split.append(p)
    assert sorted(split)==[823,5982317269]
    print("center 3P+T norm",N,"factors",factors,"eligible",sorted(split))
    print("PASS")

if __name__=="__main__": run()
