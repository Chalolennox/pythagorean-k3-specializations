"""All-depth translated dyadic transitivity certificate; Python 3 + SymPy only."""
import sympy as s
import warnings
warnings.filterwarnings('ignore', category=s.utilities.exceptions.SymPyDeprecationWarning)
x,t,r,z=s.symbols('x t r z')
D=t**6-30*t**4-24*t**2-1
A=lambda x:x*(x*x-2*x+2)
N=8*A(x); Den=(x*x-2)**2

def irreducible(f,degree):
    assert f.degree()==degree
    fac=s.factor_list(f)[1]
    assert len(fac)==1 and fac[0][0].degree()==degree and fac[0][1]==1

# r = x(Q-P); t=((2*y(Q-P))-r-1)/(r-1)^2.
rel=(t*(r-1)**2+r+1)**2-4*A(r)
R1=s.Poly(r**12+180*r**11+8370*r**10+15780*r**9-62469*r**8-142128*r**7+429402*r**6-489924*r**5+264141*r**4-208700*r**3+114048*r**2-29160*r+2916,r,domain=s.QQ)
assert s.expand(s.resultant(D,rel,t)-(r-1)**12*R1.as_expr())==0
irreducible(R1,12)
R0=s.Poly(D.subs(t,1-r),r,domain=s.QQ)
for k,R in enumerate((R0,R1)):
    F=s.Poly(sum(c*N**(R.degree()-i)*Den**i for i,c in enumerate(R.all_coeffs())),x,domain=s.QQ).monic()
    d=F.degree(); assert d==24*(k+1)
    irreducible(F,d)
    def red(a):return s.Poly(a,x,domain=s.QQ).rem(F)
    def mul(a,b):return (a*b).rem(F)
    def evaluate(f,a):
        res=red(0)
        for c in f.all_coeffs():res=mul(res,a)+red(c)
        return res
    rr=mul(red(N),red(Den).invert(F))
    if k==0: tt=red(1)-rr
    else:
        rem=s.Poly(s.rem(D,rel,t),t)
        assert rem.degree()==1
        a,b=rem.all_coeffs();an,bn=s.fraction(s.cancel(-b/a))
        tr=(s.Poly(an,r,domain=s.QQ)*s.Poly(bn,r,domain=s.QQ).invert(R)).rem(R)
        tt=evaluate(tr,rr)
        yr=mul(tt,mul(rr-red(1),rr-red(1)))+rr+red(1)
        yr=yr.mul_ground(s.Rational(1,2))
        assert mul(yr,yr)==evaluate(s.Poly(A(r),r),rr)
    assert evaluate(s.Poly(D,t),tt).is_zero
    Y=mul(red(1)-tt,red(1)+mul(tt,tt));G=mul(tt,red(1)-mul(tt,tt)).mul_ground(2);U=red(x)
    cases=[('u',U),('u*gamma',mul(U,G))]
    if k==0:cases += [('u*Y',mul(U,Y)),('u*Y*gamma',mul(mul(U,Y),G))]
    _,Fi=F.clear_denoms(convert=True)
    for name,a in cases:
        if name=='u':f=s.Poly(F.as_expr().subs(x,z*z),z,domain=s.QQ)
        else:
            den,aa=a.clear_denoms(convert=True)
            f=s.Poly(s.resultant(Fi.as_expr(),den*z*z-aa.as_expr(),x),z).primitive()[1]
        irreducible(f,2*d)
        print('PASS',k,name,'base degree',d,'square-root norm degree',2*d,flush=True)


# Modular tests for translated target Q+T-kP.
from sympy.polys.galoistools import gf_mul, gf_add, gf_sub
from sympy.polys.domains import ZZ
x=s.symbols('x'); D=x**6-30*x**4-24*x*x-1
A=x*(x*x-2*x+2)
N2=(x*x-2)**2; D2=4*A
F=x*x-2*x+2; G=x*x+4*x-4

def coeff(f,p):return [int(c)%p for c in s.Poly(f,x).all_coeffs()]
def compose(f,N,D,p):
    r=[f[0]];dp=[1]
    for c in f[1:]:
        dp=gf_mul(dp,D,p,ZZ)
        r=gf_add(gf_mul(r,N,p,ZZ),[c*i%p for i in dp],p,ZZ)
    return r

def add(P,Q,p):
    if P is None:return Q
    if Q is None:return P
    a,b=P;c,d=Q
    if a==c and (b+d)%p==0:return None
    m=((3*a*a-4*a+2)*pow(2*b,-1,p) if a==c else (d-b)*pow(c-a,-1,p))%p
    u=(m*m+2-a-c)%p
    return u,(m*(a-u)-b)%p

def poly(f,p):return s.Poly.from_list(f,x,modulus=p)
def check(p,t,y):
    assert s.isprime(p) and p not in (2,3,23)
    assert int(D.subs(x,t))%p==0 and int(s.diff(D,x).subs(x,t))%p!=0
    Q=((1-t)%p,y)
    assert y and (y*y-int(A.subs(x,Q[0])))%p==0
    assert pow(2*t*(1-t*t)%p,(p-1)//2,p)==1
    return Q

def frob_check(p,e):
    n=1+sum(1 if (v:=i*(i*i-2*i+2)%p)==0 else 2 if pow(v,(p-1)//2,p)==1 else 0 for i in range(p))
    a=p+1-n;u,v=1,0
    for _ in range(e):u,v=-p*v%4,(u+a*v)%4
    assert (u,v)==(1,0)
    print('linear Frobenius certificate',p,n,a,e,flush=True)

def maps(p):
    n,d=coeff(N2,p),coeff(D2,p)
    n4=compose(n,n,d,p);d4=gf_mul(compose(d,n,d,p),d,p,ZZ)
    g,h=coeff(G,p),[4,0]
    n32=compose(n4,g,h,p);d32=gf_mul(compose(d4,g,h,p),h,p,ZZ)
    return n4,d4,n32,d32


first=[[1,11,0,79,57],[1,12,35,12,82],[1,34,68,66,52],[1,16,44,6,57],[1,4,71,79,42],[1,2,54,25,53],[1,21,66,49,8],[1,28,12,53,42]]
last0=[1,2,0,3,6,2,0,6,5];last1=[1,1,0,1,3,1,5,4,3];last2=[1,1,3,4,3,2,3,2,5]
last=[last2,last2,last1,last0,last0,last1,last2,last2]
small=[[1,1,3,5,5],[1,1,3,5,5],[1,0,5,3,3],[1,0,3,5,6]]
for kind,p,t,y,e,hs in [('level4',7,3,1,4,small),('first',83,33,35,4,first),('last',7,3,1,8,last)]:
    if kind!='level4':frob_check(p,e)
    Q=check(p,t,y);R=add(Q,(0,0),p)
    n4,d4,n32,d32=maps(p)
    n,d=coeff(N2,p),coeff(D2,p);g,h=coeff(G,p),[4,0]
    n8=compose(n,g,h,p);d8=gf_mul(compose(d,g,h,p),h,p,ZZ)
    for k,h in enumerate(hs):
        assert R is not None and R[1]
        r=R[0];num,den=(n4,d4) if kind=='first' else (n32,d32) if kind=='last' else (n8,d8)
        f=poly(gf_sub(num,[r*v%p for v in den],p,ZZ),p)
        assert f.degree()=={'first':16,'last':32,'level4':8}[kind] and s.gcd(f,f.diff()).degree()==0
        if kind=='level4':assert poly(gf_sub(n,[r*v%p for v in d],p,ZZ),p).is_irreducible
        hh=poly(h,p);assert hh.degree()==e and hh.is_irreducible and f.rem(hh).is_zero
        N,Den=(coeff(G,p),[4,0]) if kind=='first' else (coeff(F,p),[1,0])
        pull=poly(compose(h,N,Den,p),p)
        assert pull.degree()==2*e and pull.is_irreducible
        print('PASS',kind,'k',k,'R',R,'degrees',e,2*e,flush=True)
        R=add(R,(1,p-1),p)
print('ALL TRANSLATED DYADIC CERTIFICATES PASS')
