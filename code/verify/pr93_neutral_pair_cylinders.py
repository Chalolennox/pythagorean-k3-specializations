"""Deterministic replay of simultaneous inert-prime cylinders for neutral pairs."""
from math import gcd
from sympy import primerange
C = [46647,11663,-92304,-11634,-54,-11640,92376,11665,-46665]
def dbl(P,m):
    x,z=P
    return ( (x*x-2*z*z)**2 %m, 4*x*z*(x*x-2*x*z+2*z*z)%m )
def add(P,Q,m):
    x,z=P; y,w=Q
    return ((x*y-2*z*w)**2%m,(x*w-y*z)**2%m)
def mul(n,m):
    a,b=(1,0),(1,1)
    for bit in bin(n)[2:]:
        c=add(a,b,m)
        if bit=='0': a,b=dbl(a,m),c
        else: a,b=c,dbl(b,m)
    assert gcd(gcd(*a),m)==1
    return a
def val(n,p,e):
    m=p**e; x,v=mul(n,m); u=(v-x)%m
    return ((u+v)%m,sum(c*pow(u,8-i,m)*pow(v,i,m) for i,c in enumerate(C))%m)
def vp(a,p,e):
    if a==0:return e
    z=0
    while a%p==0:z+=1;a//=p
    return z
def order(p):
    for r in range(1,2*p+4):
        if mul(r,p)[1]==0:return r
    raise AssertionError(p)
witnesses=[
(2,520559077570242210066913514062968835757222696396859078728914470649442098183911351,3312448904150396405540713920020923093618459463825885202090102516875631912996784800),
(4,1912446595465787425205737458427493433589990489825604735379311646450165240035,22163606258346171477410661945404568466375063403428953797930662217900201162400)]
for k,n,m in witnesses:
    assert n%2==1 and m%2==0
    assert m%729==0
    count=0
    for p in primerange(3,1001):
        if p%4!=3:continue
        e=6 if p==3 else 3
        vv=tuple(vp(a,p,e) for a in val(n,p,e)+val(n+k,p,e))
        assert all(v<e and v%2==0 for v in vv),(k,p,vv)
        r=order(p)
        assert m%(r*p**(e-1) if any(vv) else r)==0,(k,p,r)
        if any(vv): print(k,p,vv)
        count+=1
    assert count==87
    print(k,count,"PASS")
assert order(31)==8
assert mul(8,31**3)==(21311,961)
for k in [2,4]:
    allowed=[n for n in range(1,248,2) if all(vp(a,31,2)!=1 for a in val(n,31,2)+val(n+k,31,2))]
    expected=[119,121,123,125] if k==4 else sorted([121,123,125]+list(range(7,248,8)))
    assert allowed==expected
print("31-adic masks PASS")
