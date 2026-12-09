"""Exact Frobenius certificates for all dyadic levels, conditional only on proved level 4.
Run with Python 3 + SymPy. Polynomial operations are over finite fields.
"""
import sympy as s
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

first=[[1,34,13,16,39],[1,35,35,8,50],[1,29,63,64,54],[1,22,64,4,55],[1,13,77,37,45],[1,35,13,18,24],[1,25,71,79,80],[1,10,68,29,19]]
last0=[1,2,0,3,6,2,0,6,5];last1=[1,1,0,1,3,1,5,4,3];last2=[1,1,3,4,3,2,3,2,5]
last=[last0,last1,last2,last2,last1,last0,last0,last1]
for kind,p,t,y,e,hs in [('first',83,18,77,4,first),('last',7,3,6,8,last)]:
    frob_check(p,e);Q=check(p,t,y);R=Q
    n4,d4,n32,d32=maps(p)
    for k,h in enumerate(hs):
        assert R is not None and R[1]
        r=R[0];n,d=(n4,d4) if kind=='first' else (n32,d32)
        f=poly(gf_sub(n,[r*v%p for v in d],p,ZZ),p)
        assert f.degree()==(16 if kind=='first' else 32) and s.gcd(f,f.diff()).degree()==0
        hh=poly(h,p);assert hh.degree()==e and hh.is_irreducible and f.rem(hh).is_zero
        N,Den=(coeff(G,p),[4,0]) if kind=='first' else (coeff(F,p),[1,0])
        pull=poly(compose(h,N,Den,p),p)
        assert pull.degree()==2*e and pull.is_irreducible
        print('PASS',kind,'k',k,'R',R,'degrees',e,2*e,flush=True)
        R=add(R,(1,p-1),p)
print('ALL DYADIC FROBENIUS CERTIFICATES PASS')
