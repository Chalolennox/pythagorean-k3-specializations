"""Exact simultaneous formal-group reciprocity controls.
Python 3 + SymPy; modular checks, not full root numbers. Not CI-wired.
"""
from math import lcm,gcd
from sympy.ntheory.modular import crt
def add(A,B,p):
    if A is None:return B
    if B is None:return A
    x,y=A;u,v=B
    if x==u and (y+v)%p==0:return None
    l=((3*x*x-4*x+2)*pow(2*y,-1,p) if x==u else (v-y)*pow(u-x,-1,p))%p
    z=(l*l+2-x-u)%p;return z,(l*(x-z)-y)%p
def order(p):
    A=None;r=0
    while True:
        A=add(A,(1,1),p);r+=1
        if A is None:return r
def xy(n,m):
    def dbl(P):
        x,z=P;return ((x*x-2*z*z)**2%m,4*x*z*(x*x-2*x*z+2*z*z)%m)
    def diff(P,Q):
        x,z=P;y,w=Q;return ((x*y-2*z*w)**2%m,(x*w-y*z)**2%m)
    P,Q=(1,0),(1,1)
    for bit in bin(n)[2:]:
        C=diff(P,Q)
        if bit=='0':P,Q=dbl(P),C
        else:P,Q=C,dbl(Q)
    return P
def gamma(n,m):
    x,z=xy(n,m);assert gcd(z,m)==1
    t=(1-x*pow(z,-1,m))%m
    return (2*t*(1-t*t))%m,t
def vp(n,p):
    assert n
    e=0
    while n%p==0:n//=p;e+=1
    return e
anchors=[197,307,12281]
T=[3,5,7,11,23]+anchors
orders={p:order(p) for p in T};L=lcm(2,*orders.values())
assert L==172528980
print('orders',orders,'L',L)
cal={}
for p in T:
    j=1
    while True:
        a,t=gamma(1+L,p**(j+1))
        if a:break
        j+=1
    s=vp(a,p);assert s>=1
    cal[p]=(s,a//p**s%p)
print('calibration s,unit',cal)
l=vp(L,2);K=max(4,l);K+=K%2
m2=2**(K+3-l);k2=3*2**(K-l)*pow(L//2**l,-1,m2)%m2
for bits in range(8):
    mods=[m2];res=[k2]
    for p in T:
        s,c=cal[p];e=s%2
        bit=(bits>>anchors.index(p)&1) if p in anchors else 0
        b=next(x for x in range(1,p) if pow(x,(p-1)//2,p)==(p-1 if bit else 1))
        mods.append(p**(e+1));res.append(p**e*(b*pow(c,-1,p)%p))
    k=int(crt(mods,res)[0]);n=1+L*k
    assert n>1 and vp(n-1,2)==K and ((n-1)//2**K)%8==3
    def ward_unit(m):
        j=vp(m,2);return m//2**j*(3 if j>=2 else 1)%8
    assert (1+vp(n-1,2)+vp(n+1,2))%2==0
    assert ward_unit(n-1)*ward_unit(n+1)%8==1
    observed=[]
    for p in T:
        s,c=cal[p];e=s%2;v=s+e
        a,t=gamma(n,p**(v+1));assert t%p==0 and a and vp(a,p)==v
        bit=int(pow(a//p**v%p,(p-1)//2,p)==p-1)
        assert bit==((bits>>anchors.index(p)&1) if p in anchors else 0)
        if p in anchors:observed.append(bit)
        assert (t**6-30*t**4-24*t*t-1)%p==p-1
    print('pattern',bits,'n',n,'bits',observed,'depths',[cal[p][0]+cal[p][0]%2 for p in anchors])
p=346414885467478394713;q=1504836637469463028067
assert pow(p%q,(q-1)//2,q)==pow(q%p,(p-1)//2,p)==1
print('actual n7 reciprocity edge zero PASS')
