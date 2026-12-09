"""Exact modular certificates for division levels 2,3,5,7 and degree obstruction at 4."""
import sympy as s
from sympy.polys.galoistools import gf_factor, gf_add, gf_mul, gf_sub
from sympy.polys.domains import ZZ
x=s.symbols('x'); A=x**3-2*x*x+2*x
psi3=3*x**4-8*x**3+12*x*x-4
V=2*x**6-8*x**5+20*x**4-40*x**2+32*x-16
psi5=16*A**2*V-psi3**3
psi6b=psi3*(psi5-V**2)
psi7=psi5*psi3**3-16*A**2*V**3
psi8b=V*(psi6b*psi3**2-psi5**2)
MAPS={2:((x*x-2)**2,4*A),3:(x*psi3**2-4*A*V,psi3**2),5:(x*psi5**2-4*A*V*psi6b,psi5**2),7:(x*psi7**2-4*A*psi6b*psi8b,psi7**2)}
D=x**6-30*x**4-24*x*x-1

def add(P,Q,p):
    if P is None:return Q
    if Q is None:return P
    a,b=P;c,d=Q
    if a==c and (b+d)%p==0:return None
    m=((3*a*a-4*a+2)*pow(2*b,-1,p) if a==c else (d-b)*pow(c-a,-1,p))%p
    u=(m*m+2-a-c)%p
    return u,(m*(a-u)-b)%p

def coeff(f,p):return [int(c)%p for c in s.Poly(f,x).all_coeffs()]
def comp(f,N,D,p):
    r=[f[0]];dp=[1]
    for c in f[1:]:
        dp=gf_mul(dp,D,p,ZZ);r=gf_add(gf_mul(r,N,p,ZZ),[c*i%p for i in dp],p,ZZ)
    return r

def maps(m,p):
    if m!=4:return tuple(coeff(f,p) for f in MAPS[m])
    N,D=maps(2,p)
    return comp(N,N,D,p),gf_mul(comp(D,N,D,p),D,p,ZZ)

def check_point(p,t,y):
    assert s.isprime(p) and p not in (2,3,23)
    assert int(D.subs(x,t))%p==0 and int(s.diff(D,x).subs(x,t))%p!=0
    xx=(1-t)%p;assert y*y%p==xx*(xx*xx-2*xx+2)%p and y%p
    assert pow(2*t*(1-t*t)%p,(p-1)//2,p)==1
    return xx,y

def degrees(m,k,p,t,y):
    R=check_point(p,t,y)
    for _ in range(k):R=add(R,(1,p-1),p)
    if R is None or R[1]==0:return None
    N,D=maps(m,p);f=gf_sub(N,[i*R[0]%p for i in D],p,ZZ)
    fac=gf_factor(f,p,ZZ)[1]
    assert all(e==1 for g,e in fac)
    ds=sorted(len(g)-1 for g,e in fac);assert sum(ds)==m*m
    return ds

def subset(ds):
    a={0}
    for d in ds:a|={i+d for i in a}
    return a-{0,sum(ds)}

for m,ps,ts,ys,patterns in [(2,(7,7),(3,3),([1,1],[1,1]),([4],[4])),(3,(7,47),(3,9),([1,1,6],[7]*3),([3]*3,[1,8])),(5,(7,71),(3,16),([6]*5,[60,60,60,11,60]),([1,24],[5]*5)),(7,(47,83),(9,18),([40,7,40,40,40,40,40],[77]*7),([7,42],[1,16,16,16]))]:
    for k in range(m):
        ds=[degrees(m,k,p,t,y[k]) for p,t,y in zip(ps,ts,ys)]
        assert ds==list(patterns),(m,k,ds)
        assert not subset(ds[0])&subset(ds[1])
    print('transitivity certificate PASS',m)

for q,p,e in [(3,47,4),(5,7,12),(7,83,8)]:
    N=1+sum(1 if (v:=a*(a*a-2*a+2)%p)==0 else 2 if pow(v,(p-1)//2,p)==1 else 0 for a in range(p))
    a=p+1-N
    assert s.Poly(x**e+1,x,modulus=q).rem(s.Poly(x*x-a*x+p,x,modulus=q)).is_zero
    print('scalar certificate PASS',q,p,N,a,e)

remaining=[set(range(1,16)) for _ in range(4)];count=0
for p in s.primerange(5,300):
    if p==23:continue
    squares={y*y%p:y for y in range(1,p)}
    for t in range(p):
        u=t*t%p;xx=(1-t)%p
        if ((u-30)*u-24)*u%p!=1 or 2*t*(1-u)%p not in squares:continue
        y=squares.get(xx*(xx*xx-2*xx+2)%p)
        if y is None:continue
        for yy in (y,-y%p):
            for k in range(4):
                ds=degrees(4,k,p,t,yy)
                if ds is None:continue
                count+=1;remaining[k]&=subset(ds)
assert remaining==[{8}]*4
print('level4 possible proper factor degrees',remaining,'tests',count)
