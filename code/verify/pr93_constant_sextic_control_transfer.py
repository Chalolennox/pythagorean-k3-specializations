"""Constant-root sextic controls: common quadratic-twist formula.
Requires SymPy. Direct factorization tests use published local root tables;
not an independent root-number implementation. No large orbit factorization.
"""
from math import gcd
from fractions import Fraction as F
from sympy import factorint
def val(a,p):
    e=0
    while a%p==0:a//=p;e+=1
    return e,a
def w2(b):
    e,a=val(b,2);return -1 if e%6 in (0,2) or a%4==3 else 1
def w3(b):
    e,a=val(b,3);e%=6
    return -1 if (e in (1,2) and a%3==1) or (e in (4,5) and a%3==2) or (e==0 and a%9 in (5,7)) or (e==3 and a%9 in (2,4)) else 1
def W(b):
    r=-w2(b)*w3(b)
    for p,e in factorint(abs(b)).items():
        if p<5:continue
        if e%6 in (1,3,5):r*=1 if p%4==1 else -1
        if e%6 in (2,4):r*=1 if p%3==1 else -1
    return r
def predict(u,v,d):
    e2,b2=val(d,2);e3,b3=val(d,3)
    A=(-1 if b2%4==3 else 1) if u%2 and e2%2==0 else 1
    z=1 if b3%3==1 else -1
    sig=1 if d>0 else -1
    return sig*A*(z if v%3 else (-1)**e3),-sig*A*z
count=0
for u in range(-8,9):
    for v in range(1,9):
        if gcd(u,v)!=1:continue
        G=27*u**6+16*v**6;H=1323*u**6+38416*v**6
        assert W(G)==1 and W(H)==-1
        for d in range(-30,31):
            if not d:continue
            assert (W(d**3*G),W(d**3*H))==predict(u,v,d)
            count+=1
assert count==5220
print('exact factorized twist checks',count,'PASS')
def add(A,B):
    if A is None:return B
    if B is None:return A
    x,y=A;z,w=B
    if x==z and y==-w:return None
    lam=(3*x*x-4*x+2)/(2*y) if A==B else (w-y)/(z-x)
    q=lam*lam+2-x-z
    return q,lam*(x-q)-y
P=(F(1),F(1));Q=None
poly=[46647,11663,-92304,-11634,-54,-11640,92376,11665,-46665]
for n in range(1,13):
    Q=add(Q,P);t=1-Q[0];u,v=t.numerator,t.denominator
    H=sum(c*u**(8-i)*v**i for i,c in enumerate(poly));d=-(u+v)*H
    a,b=predict(u,v,d);c,e=predict(u,v,-d)
    print(n,'dsgn',1 if d>0 else -1,'v2',val(d,2)[0],'v3',val(d,3)[0],'chi3',1 if val(d,3)[1]%3==1 else -1,'twisted',a,b,'reflected',c,e)
    if n%2:
        e3,z3=val(d,3)
        D=d*2**int(z3%3==2)*3**(e3%2)
        assert predict(u,v,D)==((1,-1) if d>0 else (-1,1))
