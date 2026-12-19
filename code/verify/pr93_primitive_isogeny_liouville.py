"""Exact replay of primitive isogeny splitting and parity reduction; SymPy factorint for finite examples."""
from fractions import Fraction as Q
from math import gcd,isqrt,prod
from sympy import factorint,mobius,legendre_symbol

def strip(n,ps=(2,3)):
    n=abs(n)
    for p in ps:
        while n%p==0:n//=p
    return n
def ch(a,p):return int(legendre_symbol(a,p))
def factors(n):
    f={int(p):int(e) for p,e in factorint(n).items()}
    assert prod(p**e for p,e in f.items())==n
    return f
def primitive(seq,r):
    x=Q(1)
    for d in range(1,r+1):
        if r%d==0:x*=Q(seq[d])**int(mobius(r//d))
    assert x.denominator==1
    return strip(x.numerator,tuple(factors(r)))

w=[0,1,2,3,-20]
for n in range(5,101):
    m=n//2
    w.append(w[m+2]*w[m]**3-w[m-1]*w[m+1]**3 if n%2 else w[m]*(w[m+2]*w[m-1]**2-w[m-2]*w[m+1]**2)//2)
for n in range(1,101,2):
    assert w[n]%8==n%8
    v=0;m=n
    while m%3==0:m//=3;v+=1
    assert w[n]%3**v==0 and w[n]//3**v%3!=0
print('odd signed congruence and 3-depth: 50 indices PASS')
W={r:strip(w[r]) for r in range(1,23)}
D={r:primitive(W,r) for r in W}
for r in range(1,15):
    for p,e in factors(D[r]).items():
        assert p>=5 and gcd(r,p)==1 and W[r]%p**e==0
        assert all(W[d]%p for d in range(1,r))
        if p%8==3:assert r%2==1
        if p%8==5:assert r%4==0
    if r%2:
        im=Q(1);sig=1
        for d in range(1,r+1):
            if r%d==0:
                mu=int(mobius(r//d));im*=Q(W[d])**mu
                sig*=(-1 if w[d]<0 else 1)**abs(mu)
        assert im.denominator==1 and im.numerator%D[r]==0
        removed=im.numerator//D[r]
        fr=factors(r);cr=next(iter(fr)) if len(fr)==1 and 3 not in fr else 1
        assert D[r]%8==(sig*cr*pow(removed,-1,8))%8
print('primitive extraction, residue restrictions and odd core congruence: orders <=14 PASS')

def add(A,B):
    if A is None:return B
    if B is None:return A
    x,y=A;u,v=B
    if x==u and y==-v:return None
    l=(3*x*x+8*x-4)/(2*y) if x==u else (v-y)/(u-x)
    z=l*l-4-x-u;return z,l*(x-z)-y
R=(Q(2),Q(4));Qn=None
Cs={};Bs={};Hs={};Zs={}
for n in range(1,12):
    Qn=add(Qn,R)
    if n%2==0:continue
    X=Qn[0];z=X/2;c,d=isqrt(z.numerator),isqrt(z.denominator)
    assert z==Q(c*c,d*d) and c%2==d%2==1
    t=Q(d**4-c**4,2*c*c*d*d)
    assert t==Q(w[n-1]*w[n+1],w[n]**2)
    H=(c**4+d**4)//2;Z=isqrt(t.denominator-t.numerator)
    assert H**2==t.numerator**2+t.denominator**2 and Z**2==t.denominator-t.numerator
    Cs[n]=strip(c);Bs[n]=strip(d);Hs[n]=strip(H);Zs[n]=strip(Z)
    assert all(p%8 in (1,3) for p in factors(Cs[n]))
    assert all(p%8 in (1,7) for p in factors(Bs[n]))
    assert all(p%8==1 for p in factors(Hs[n]))
    assert all(p%8 in (1,7) for p in factors(Zs[n]))
    if n>1:
        U=strip(t.numerator);V=strip(c*d);hh=Hs[n]
        assert gcd(U,V)==gcd(U,hh)==gcd(V,hh)==1
        Qcoord=prod(-ch(-1,p)**e for p,e in factors(U).items())*prod(-ch(-1,p) for p in factors(V))*prod(-ch(2,p) for p in factors(hh))
        M=U*V*hh
        assert M==strip(c*d*(d**8-c**8)//4)
        lam=(-1)**sum(factors(M).values())
        chi=(-1)**((U*V-1)//2)
        correction=(-1)**(sum(e%2==0 for e in factors(U).values())+sum(e%2==0 and p%4==1 for p,e in factors(V).items())+sum(e%2==0 for e in factors(hh).values()))
        assert Qcoord==lam*chi*correction
for r in range(1,12,2):
    c,d,h,z=(primitive(s,r) for s in (Cs,Bs,Hs,Zs))
    assert D[r]==c*d and D[2*r]==h*z
    assert gcd(c,d)==gcd(h,z)==1
    f=factors(h)
    gamma=len(f)%2
    beta2=sum(p%4==1 for p in factors(D[2*r]))%2
    tau=sum(p%4==1 for p in factors(z))%2
    assert beta2==gamma^tau
    print('odd order',r,'primitive hypotenuse',h,'gamma(2r)',gamma,'primitive T',z,'beta(2r)',beta2,'T bit',tau)
print('isogeny primitive decomposition and quartic coordinate parity PASS')
