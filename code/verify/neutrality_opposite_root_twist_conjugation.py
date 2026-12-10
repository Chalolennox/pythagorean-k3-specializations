"""Exact checks of opposite constant-root twists and disjointness witnesses.
Requires SymPy. No numerical L-function zero computations.
"""
from math import gcd
from sympy import factorint, sqrt_mod, legendre_symbol

def add(P,Q,p):
    if P is None:return Q
    if Q is None:return P
    x,y=P;z,w=Q
    if x==z and (y+w)%p==0:return None
    m=((3*x*x-4*x+2)*pow(2*y,-1,p) if x==z else
       (w-y)*pow(z-x,-1,p))%p
    a=(m*m+2-x-z)%p
    return a,(m*(x-a)-y)%p
def mul(n,P,p):
    Q=None
    while n:
        if n&1:Q=add(Q,P,p)
        P=add(P,P,p);n//=2
    return Q
for p,d,eps,n,t,Q,expected_b in [
    (83,39,0,12,33,(51,48),30),
    (83,39,1,9,18,(66,77),18),
    (491,241,1,11,356,(136,427),13),
    (1619,847,0,325,356,(1264,288),563)]:
    P=(1,1);U=mul(n,P,p)
    assert (add(U,(0,0),p) if eps else U)==Q
    assert d%2 and mul(d,P,p) is None
    assert all(mul(d//int(q),P,p) is not None for q in factorint(d))
    assert (t**6-30*t**4-24*t*t-1)%p==0
    assert (6*t**5-120*t**3-48*t)%p
    b=int(sqrt_mod(2*t*(1-t*t),p))
    assert b==expected_b and Q[1]**2%p==(1-t)*(1+t*t)%p
    assert all(legendre_symbol(a,p)==-1 for a in ([2,5] if p==83 else [10]))
    print(p,d,eps,n,t,Q,b,'PASS')
def vpunit(n,p):
    k=0
    while n%p==0:n//=p;k+=1
    return k,n
def om2(n):
    k,u=vpunit(n,2)
    W=-1 if k%6 in (0,2) or (k%6 in (1,3,4,5) and u%4==3) else 1
    return W*(1 if u%4==1 else -1)
def om3(n):
    k,u=vpunit(n,3)
    W=-1 if (k%6 in (1,2) and u%3==1) or (k%6 in (4,5) and u%3==2) or (k%6==0 and u%9 in (5,7)) or (k%6==3 and u%9 in (2,4)) else 1
    return W*(-1)**k
cnt=0
for u in range(-30,31):
    for v in range(1,31):
        if gcd(u,v)!=1:continue
        G=1323*u**6+38416*v**6
        for d in (1,2,5,10):
            B=d**3*G
            assert om2(B)==1 and om3(B)==(1 if d%3==1 else -1)
            for q,k in factorint(B).items():
                if q>=5 and q%3==2:assert k%6 not in (2,4)
            cnt+=1
assert cnt==4444
print(cnt,'primitive-pair twist tests PASS')
