"""Exact algebraic/dyadic replay for notes/full_circle_nodal_transfer.md.
Python 3 + SymPy; no independent local-root-number engine or orbit factorization.
"""
from fractions import Fraction as Q
from math import gcd,isqrt
import sympy as s
t=s.symbols('t'); A=(1-t*t)/(1+t*t);B=2*t/(1+t*t)
x=144-6*B/A; d=s.cancel(x**3+4*A*x-8*B)
D=t**6-30*t**4-24*t*t-1;p=767397887;r=719407763
assert all(p%i for i in range(2,isqrt(p)+1))
assert s.resultant(D,8*t*t+t-8,t)==p
assert s.gcd(s.Poly(D,t,modulus=p),s.Poly(8*t*t+t-8,t,modulus=p)).monic().as_expr()==t+47990124
assert s.rem(s.fraction(s.cancel(d-144*(144-9*B/A)**2))[0],D,t)==0
assert pow(6912*27648%p,(p-1)//2,p)==1
def ev(f):
    a,b=s.fraction(s.cancel(f))
    return int(a.subs(t,r))%p*pow(int(b.subs(t,r))%p,-1,p)%p
assert ev(d)==0 and ev(s.diff(d,t))==17266164
N=s.Poly(s.fraction(d)[0]/64,t);assert N.is_irreducible
assert N.count_roots(-s.oo,s.oo)==2
assert N.count_roots(Q(-1043,1000),Q(-1041,1000))==1
assert N.count_roots(Q(958,1000),Q(960,1000))==1
S2={(0,1),(1,0),(4,9),(8,1),(9,4),(12,9),(15,0),(15,8)}
def loc(q):
    a,b=q.numerator,q.denominator;e=0
    while a%2==0:a//=2;e+=1
    while b%2==0:b//=2;e-=1
    return e,a*pow(b,-1,8)%8
def mod(q,m):return q.numerator*pow(q.denominator,-1,m)%m
def w(a,b):return -1 if (mod(a,16),mod(b,16)) in S2 else 1
counts=[0,0,0]
for v in range(1,65):
    for u in range(-64,65):
        if gcd(u,v)!=1 or abs(u)==v:continue
        T=Q(u,v);a=(1-T*T)/(1+T*T);b=2*T/(1+T*T)
        X=144-6*b/a;dd=X**3+4*a*X-8*b;e,h=loc(dd)
        if u%2==0 or v%2==0:
            chart=0 if u%2==0 else 1;U=T if chart==0 else 1/T;j=mod(U,8)
            assert (e,h)==(6,((1 if chart==0 else -1)-j)%8)
            ref=w(a,b)*w(a,-b);f=5 if chart==0 else 6
            C=(ref if h in (3,7) else 1)*((-1)**f if h in (3,5) else 1)*(-1 if h in (3,7) else 1)
            assert C==([1,1,-1,-1] if chart==0 else [-1,1,-1,1])[j//2]
            counts[chart]+=1
        else:
            ex,hx=loc(-6*b/a);assert (e-ex)%2==0 and h==hx
            if e%2==0:
                assert (w(a,b)*w(a,-b) if h in (3,7) else 1)*(-1 if h in (3,7) else 1)==1
            counts[2]+=1
assert counts==[1695,1694,1648]
print('resultant, prime, gcd, split, derivative, real roots, irreducibility PASS')
print('dyadic exact rational checks:',counts,'total',sum(counts))
