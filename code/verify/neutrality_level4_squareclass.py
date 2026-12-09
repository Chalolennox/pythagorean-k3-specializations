"""Exact level-four transitivity certificate; Python 3 + SymPy only."""
import sympy as s
import warnings
warnings.filterwarnings('ignore', category=s.utilities.exceptions.SymPyDeprecationWarning)
x,t,r,z=s.symbols('x t r z')
D=t**6-30*t**4-24*t**2-1
A=lambda x:x*(x*x-2*x+2)
N=(x*x-2)**2; Den=4*A(x)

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

# At a degree-one prime of L over 7, all four k have an intermediate
# quartic factor whose pullback by phi is irreducible of degree eight.
p=7; t0=3;Q=(5,6);P=(1,1)
assert int(D.subs(t,t0))%p==0 and int(s.diff(D,t).subs(t,t0))%p!=0
assert Q[1]**2%p==A(Q[0])%p and pow(2*t0*(1-t0*t0)%p,(p-1)//2,p)==1

def add(P,Q):
    if P is None:return Q
    if Q is None:return P
    a,b=P;c,d=Q
    if a==c and (b+d)%p==0:return None
    m=((3*a*a-4*a+2)*pow(2*b,-1,p) if a==c else (d-b)*pow(c-a,-1,p))%p
    u=(m*m+2-a-c)%p
    return u,(m*(a-u)-b)%p
G=x*x+4*x-4;g=4*x
# [2] after dual: numerator and denominator of the x-map.
N8=(G**2-2*g*g)**2;D8=4*G*(G**2-2*G*g+2*g*g)*g
witnesses=[x**4+3*x*x+5*x+6,x**4+5*x*x+3*x+3,x**4+x**3+3*x*x+5*x+5,x**4+x**3+3*x*x+5*x+5]
R=Q
for k,h in enumerate(witnesses):
    assert R is not None and R[1]
    f2=s.Poly(N-R[0]*Den,x,modulus=p);assert f2.is_irreducible
    f8=s.Poly(N8-R[0]*D8,x,modulus=p);h=s.Poly(h,x,modulus=p)
    assert f8.degree()==8 and s.gcd(f8,f8.diff()).degree()==0
    assert h.is_irreducible and f8.rem(h).is_zero
    # Homogeneous pullback along phi: x'=(x^2-2x+2)/x.
    F=x*x-2*x+2
    pulled=s.Poly(sum(c*F**(4-i)*x**i for i,c in enumerate(h.all_coeffs())),x,modulus=p)
    assert pulled.degree()==8 and pulled.is_irreducible
    print('PASS last quadratic',k,'R',R,'factor',h.as_expr(),flush=True)
    R=add(R,(1,p-1))
print('ALL LEVEL FOUR CERTIFICATES PASS',flush=True)
