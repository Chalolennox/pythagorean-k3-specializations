#!/usr/bin/env python3
"""AI-authored (ChatGPT), 2026-12-05; no human review.
Python 3 + SymPy. Run beside R1.gmp.raw and r1_primitive_residual.gmp.raw.
Consolidates the separately executed seed/pair/triple replay scripts.
The original scripts were rerun successfully; this consolidated version
is not separately claimed executed. Triple gcd may take tens of seconds.
"""
from functools import lru_cache
from fractions import Fraction as F
from math import gcd,prod
from pathlib import Path
from hashlib import sha256
import sympy as s

def raw(path,digest,bits):
    b=Path(path).read_bytes()
    assert sha256(b).hexdigest()==digest
    assert int.from_bytes(b[:4],"big",signed=True)==len(b)-4
    n=int.from_bytes(b[4:],"big")
    assert n.bit_length()==bits
    return n
R=raw("R1.gmp.raw","70cc7f4f6d2fe7cafeb62db2f279275e6a14c17333b2c7e6751ac17d801589d7",111614673)
C=raw("r1_primitive_residual.gmp.raw","8d9c602b23f3a218b3fd27591646196d0d3966c0a18a5eccb8ed0e7f2d631fa8",111076162)
ps=[599,27269502419,505725298418800171,941088050120417071,949422469729513196700385704989772978754361]
u,v=360706316862320,1115133122044881
N=abs(u**6-30*u**4*v**2-24*u*u*v**4-v**6)
assert prod(ps)==N and R==(C*599*N)<<538200
assert gcd(C,2*N)==1
@lru_cache(None)
def prove(p):
    if p==2:return True
    assert p>2 and p%2
    fac=s.factorint(p-1)
    assert prod(int(q)**int(e) for q,e in fac.items())==p-1
    assert all(prove(int(q)) for q in fac)
    for a in range(2,1000):
        if pow(a,p-1,p)==1 and all(gcd(pow(a,(p-1)//int(q),p)-1,p)==1 for q in fac):
            print("Lucas",p,"witness",a,"factorization",fac,flush=True)
            return True
    raise ValueError(p)
for p in ps:
    assert prove(p)
    t=u*pow(v,-1,p)%p
    assert pow(2*t*(1-t*t)%p,(p-1)//2,p)==p-1
    print("seed",p,"ineligible",flush=True)

x,z,w=s.symbols("x z w")
def h(x):return x**6-6*x**5-15*x**4+100*x**3-189*x**2+162*x-54
def f(x):return x**3-2*x*x+2*x
def add(A,B):
    if A is None:return B
    if B is None:return A
    x,y=A;z,w=B
    if x==z and y==-w:return None
    t=(3*x*x-4*x+2)/(2*y) if x==z else (w-y)/(z-x)
    v=t*t+2-x-z
    return v,t*(x-v)-y
def xpoint(n):
    P=(F(1),F(1));R=None
    for i in range(n):R=add(R,P)
    return R[0].numerator,R[0].denominator
num=((w+x+z-2)*(x-z)**2-f(x)-f(z))**2-4*f(x)*f(z)
G=s.div(s.expand(num),(x-z)**2,x,z,w)[0]
assert s.expand(G*(x-z)**2-num)==0
def specialize(A,B):
    return s.expand(sum(c*A**i[0]*B**(2-i[0]) for i,c in s.Poly(G,w).terms()))
A,B=xpoint(18)
L=s.resultant(h(x),s.resultant(h(z),specialize(A,B),z),x)
assert abs(int(L)).bit_length()==14650
assert gcd(C,int(L))==gcd(C,B)==1
print("PAIR",14650,"bits; gcds PASS",flush=True)
K=s.resultant(h(z),G,z)
L=s.Poly(s.resultant(h(x),K,x),w)
assert L.degree()==66
content,L=L.primitive();lead=L.LC();Lsf=L.sqf_part()
assert Lsf.degree()==36
A,B=xpoint(27)
M=s.Poly(s.resultant(h(x),specialize(A,B),x),z)
assert M.degree()==12
T=s.resultant(Lsf.as_expr().subs(w,z),M.as_expr(),z)
assert abs(int(T)).bit_length()==197676
for label,a in [("content",content),("lead",lead),("B",B),("triple",T)]:
    assert gcd(C,int(a))==1
    print(label,"gcd 1 PASS",flush=True)
print("PASS")
