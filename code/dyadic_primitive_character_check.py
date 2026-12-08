"""Replay depth-three character computations. Python 3.10+, SymPy.
Run from repo root or any directory. Constants read from the depth-three note.
No assumption of primality for residual cofactors. Optional ECM discovery not
needed to verify the factor.
"""
from pathlib import Path
import re
from fractions import Fraction as F
from math import gcd, isqrt
import sympy as s

note = (Path(__file__).resolve().parents[1] / "notes/ROOT_PARITY_DYADIC_SEED_DEPTH_THREE_2026-12-08.md").read_text()
x = s.symbols("x")
h = x**6-6*x**5-15*x**4+100*x**3-189*x**2+162*x-54
G = [s.sympify(re.search(rf"^G{i}=(.*)\.$", note, re.M)[1].replace("^","**"),locals={"x":x}) for i in range(3)]
C = [int(re.search(rf"^C{i}=(\d+)$", note, re.M)[1]) for i in range(6)]
N = (x*x-2)**2
D = 4*x*(x*x-2*x+2)
G += [s.expand(sum(c*N**(4-j)*D**j for j,c in enumerate(s.Poly(g,x).all_coeffs()))) for g in G]
p = 2989159435007
assert C[0]%p==0
assert p%3==2 and p%2 and all(p%j for j in range(3,isqrt(p)+1,2))

def trim(a):
    while a and a[-1]==0:
        a.pop()
    return a

def rem(a,b,c):
    a=a[:]
    v=pow(b[-1],-1,c)
    while len(a)>=len(b):
        k=len(a)-len(b)
        w=a[-1]*v%c
        for j,bj in enumerate(b):
            a[k+j]=(a[k+j]-w*bj)%c
        trim(a)
    return a

def common_root(g,c):
    a=[int(k)%c for k in reversed(s.Poly(h,x).all_coeffs())]
    b=[int(k)%c for k in reversed(s.Poly(g,x).all_coeffs())]
    while b:
        a,b=b,rem(a,b,c)
    a=[k*pow(a[-1],-1,c)%c for k in a]
    assert len(a)==2
    u=-a[0]%c
    assert h.subs(x,u)%c==0 and g.subs(x,u)%c==0
    return u

def add(A,B,c):
    if A is None:return B
    if B is None:return A
    X,Y=A; Z,W=B
    if X==Z:
        if (Y+W)%c==0:return None
        num,den=3*X*X-4*X+2,2*Y
    else:num,den=W-Y,Z-X
    l=num*pow(den,-1,c)%c
    v=(l*l+2-X-Z)%c
    return v,(l*(X-v)-Y)%c

def mul(k,A,c):
    R=None
    while k:
        if k&1:R=add(R,A,c)
        A=add(A,A,c); k//=2
    return R

def Y(u):return u*(u*u-2*u+2)
def gamma(u):
    t=1-u
    return 2*t*(1-t*t)

u=common_root(G[0],p)
U=(u,1194646497123)
S=mul(3,(1,1),p)
assert (U[1]**2-Y(u))%p==0
assert pow(gamma(u)%p,(p-1)//2,p)==1
assert pow(u,(p-1)//2,p)==1
r=249096618524
qs=[2,13,2633,1819339]
assert r==4*13*2633*1819339
for q in qs:
    assert q>1 and all(q%j for j in range(2,isqrt(q)+1))
for A in (S,U):
    assert mul(r,A,p) is None
    assert all(mul(r//q,A,p) is not None for q in qs)
W=add(U,mul(2,S,p),p)
assert mul(2,W,p)==(0,0) and mul(4,W,p) is None
H=isqrt(4*p)
assert (p+1-H+r-1)//r==(p+1+H)//r==12
assert p%4==3 and (12*r)%32==16
print("new prime:",p,"root:",u,"order:",r,"group order:",12*r,"torsion difference:",W)
print("new C0:",C[0]//p)

def dbl(q):
    x,y=q
    l=(3*x*x-4*x+2)/(2*y)
    z=l*l+2-2*x
    return z,l*(x-z)-y

seed=(F(49,9),F(-287,27))
Q=seed
for _ in range(3):Q=dbl(Q)
def red(q,c):
    return tuple(z.numerator*pow(z.denominator,-1,c)%c for z in q)
C[0]//=p
for i,(c,g) in enumerate(zip(C,G)):
    u=common_root(g,c)
    v=u
    mult=1
    for _ in range(2 if i<3 else 3):
        w=(v*v-2)**2*pow(4*Y(v),-1,c)%c
        lam=(-1+(3*v*v-4*v+2)*(v-w)*pow(2*Y(v),-1,c))%c
        mult=mult*lam%c
        v=w
    qx,qy=red(Q,c)
    assert v==qx
    y=qy*pow(mult,-1,c)%c
    assert (y*y-Y(u))%c==0
    b=red(dbl(seed) if i<3 else seed,c)
    V=add((u,y),(b[0],-b[1]%c),c)
    T=mul(2 if i<3 else 4,V,c)
    assert T is not None and T[1]==0 and mul(2,T,c) is None
    assert Y(T[0])%c==0
    if i in (0,3):assert T[0]==0
    else:
        assert gcd(T[0],c)==1
        assert ((T[0]-1)**2+1)%c==0
    vals=[-3,gamma(u),u,-3*gamma(u),-3*gamma(u)*u]
    print(i,len(str(c)),[int(s.jacobi_symbol(z,c)) for z in vals], "T" if T[0]==0 else "nonrational T")
