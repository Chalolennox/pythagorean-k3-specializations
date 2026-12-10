"""Exact p83 disjointness witnesses and split/inert exposure scan.
Requires SymPy. No numerical L-function computations.
"""
from fractions import Fraction
from sympy import primerange, symbols, sqrt, factor, resultant

def add(P,Q,p):
    if P is None:return Q
    if Q is None:return P
    x,y=P;z,w=Q
    if x==z and (y+w)%p==0:return None
    s=((w-y)*pow(z-x,-1,p) if x!=z else (3*x*x-4*x+2)*pow(2*y,-1,p))%p
    a=(s*s+2-x-z)%p
    return a,(s*(x-a)-y)%p

def times(n,P,p):
    Q=None
    while n:
        if n&1:Q=add(Q,P,p)
        P=add(P,P,p);n//=2
    return Q

p=83;P=(1,1);T=(0,0)
assert p%3==2 and times(39,P,p) is None
assert times(13,P,p) is not None and times(3,P,p) is not None
for eps,n,Q,t,b in [(0,12,(51,48),33,30),(1,9,(66,77),18,18)]:
    U=times(n,P,p)
    assert (add(U,T,p) if eps else U)==Q
    assert t==(1-Q[0])%p
    assert (t**6-30*t**4-24*t*t-1)%p==0
    assert (6*t**5-120*t**3-48*t)%p!=0
    assert Q[1]**2%p==(1-t)*(1+t*t)%p!=0
    assert b*b%p==2*t*(1-t*t)%p!=0
    assert (1323*t**6+38416)%p!=0
    for a in range(1,13):
        for k in range(39):
            j=(n-k)*pow(2**a,-1,39)%39
            assert times(2**a,times(j,P,p),p)==times((n-k)%39,P,p)
    print('p83 witness',eps,n,Q,t,b,'PASS')

t=symbols('t');D=t**6-30*t**4-24*t*t-1;G=1323*t**6+38416
assert factor(D,extension=sqrt(-3))==D
assert resultant(D,G,t)==7**12*101**4*46838347**2
print('symbolic factor and resultant PASS')

stats=[{c:[0,0,Fraction(0)] for c in (1,-1)} for _ in range(2)]
for pp in primerange(5,5001):
    p=int(pp)
    if p==23:continue
    P=(1,1);Q=P;d=1;rs=[[],[]]
    while Q is not None:
        for eps in (0,1):
            U=add(Q,(0,0),p) if eps else Q
            if U is None:continue
            t=(1-U[0])%p;s=t*t%p
            if ((s-30)*s*s-24*s-1)%p:continue
            g=2*t*(1-s)%p
            if g and pow(g,(p-1)//2,p)==1:rs[eps].append(d)
        Q=add(Q,P,p);d+=1
    if p==83:
        assert (d,rs)==(39,[[12,16,23,27],[9,30]])
    c=1 if p%3==1 else -1
    for eps in (0,1):
        if rs[eps]:
            st=stats[eps][c];st[0]+=1;st[1]+=len(rs[eps]);st[2]+=Fraction(len(rs[eps]),d)
assert [stats[e][c][:2] for e in (0,1) for c in (1,-1)]==[[23,60],[21,48],[25,60],[23,54]]
for eps in (0,1):
    for c in (1,-1):
        a,b,f=stats[eps][c]
        print(eps,c,a,b,float(f))
print('split/inert scan PASS')
