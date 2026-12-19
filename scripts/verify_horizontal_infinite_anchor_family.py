"""Finite checks for an infinite family of mutually separated horizontal predictions."""
from fractions import Fraction as F
from math import gcd,isqrt,lcm
from sympy import factorint,isprime,jacobi_symbol
# rational curve and local finite-curve arithmetic
def add(A,B,p=None):
    if A is None:return B
    if B is None:return A
    x,y=A;z,w=B
    if x==z and ((y+w)%p==0 if p else y==-w):return None
    if p:
        m=((y-w)*pow((x-z)%p,-1,p) if x!=z else (3*x*x-4*x+2)*pow(2*y%p,-1,p))%p
        u=(m*m+2-x-z)%p
        return u,(m*(x-u)-y)%p
    m=(y-w)/(x-z) if x!=z else (3*x*x-4*x+2)/(2*y)
    u=m*m+2-x-z
    return u,m*(x-u)-y
def mul(n,p):
    if n<0:
        A=mul(-n,p);return None if A is None else (A[0],-A[1]%p)
    A=None;B=(1,1)
    while n:
        if n&1:A=add(A,B,p)
        B=add(B,B,p);n//=2
    return A
def neg(A,p):
    return None if A is None else (A[0],-A[1]%p)
def order(p):
    # Find an annihilating multiple within Hasse's interval via baby-step giant-step.
    B=isqrt(4*p);lo=p+1-B;hi=p+1+B
    step=isqrt(hi-lo+1)+1
    dic={};A=None
    for j in range(step):
        dic.setdefault(A,j);A=add(A,(1,1),p)
    stepP=mul(step,p);Q=neg(mul(lo,p),p)
    for i in range((hi-lo)//step+1):
        if Q in dic:
            r=lo+i*step+dic[Q]
            if r<=hi:
                assert mul(r,p) is None
                for ell in factorint(r):
                    while r%ell==0 and mul(r//ell,p) is None:r//=ell
                assert mul(r,p) is None
                assert all(mul(r//ell,p) is not None for ell in factorint(r))
                return r
        Q=add(Q,neg(stepP,p),p)
    raise AssertionError(p)
P=(F(1),F(1));Q=None;t={}
for n in range(1,5):
    Q=add(Q,P);t[n]=1-Q[0]
assert t[2]==F(3,4) and t[3]==F(-40,9) and t[4]==F(-561,400)
def sextic(t):
    u,v=t.numerator,t.denominator
    return u**6-30*u**4*v**2-24*u**2*v**4-v**6
def raw(i,j):
    a,b=t[i],t[j];ui,vi=a.numerator,a.denominator;uj,vj=b.numerator,b.denominator
    N=abs(sextic(a)*sextic(b));L=uj*vi-ui*vj
    assert gcd(N,ui*vi*uj*vj*L)==1
    c=b/a*(b-a)
    return int(jacobi_symbol(c.numerator,N)*jacobi_symbol(c.denominator,N))
assert raw(2,3)==raw(2,4)==1
# When one endpoint is fixed, all raw-unit obstructions are at its own
# F*u*v primes; any common L zero on F forces F of the fixed endpoint zero.
bad=set()
for i in (3,4):
    a=t[i]; N=abs(sextic(a)*a.numerator*a.denominator)
    f=factorint(N)
    assert all(isprime(p) for p in f)
    print('fixed endpoint',i,'prime factors',f)
    bad.update(f)
assert bad=={2,3,5,11,17,307,7743563,4372373,146767982243}
rs={}
for p in sorted(bad-{2}):
    assert isprime(p)
    rs[p]=order(p)
    print('p',p,'order',rs[p])
M=lcm(*rs.values())
print('M',M)
# Verify exact projective local coincidence at a=2 mod M, including the negated anchor.
for p,r in rs.items():
    assert M%r==0
    assert mul(2+M,p)==mul(2,p)
    assert mul(3-(M+5),p)==mul(-2,p)
print('progression h=5 mod M')
# Existing certified rational enclosures: 0<beta<alpha<1/3.
alo=F(4821562479,16310924966);ahi=F(477465708401,1614387789944)
blo=F(830992704,8155462483);bhi=F(41151815891,403596947486)
assert 0<blo<bhi<alo<ahi<F(1,3)
print('density of selected gaps between',float((alo-bhi)/M),float((ahi-blo)/M))
print('PASS')
assert M==33729781621685262282313200
from sympy import symbols,resultant,Poly
x=symbols('x');D=x**6-30*x**4-24*x**2-1;H=Poly(D.subs(x,1-x),x);g=Poly(x**3-30*x**2-24*x-1,x)
f=x**3-2*x**2+2*x
assert g.is_irreducible and H.is_irreducible and resultant(H.as_expr(),f,x)==-3456
assert H.degree()==6 and H.gcd(H.diff()).degree()==0
print('PASS degree-twelve divisor certificate')
