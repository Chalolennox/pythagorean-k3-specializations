"""Translated middle progression: finite sign clocks and ineligible depth switches.
Exact arithmetic only. No large orbit factorization or CI claim.
"""
from math import lcm, gcd
from fractions import Fraction

def add(A,B,p):
    if A is None: return B
    if B is None: return A
    x,y=A; u,v=B
    if x==u and (y+v)%p==0: return None
    slope=((3*x*x-4*x+2)*pow(2*y,-1,p) if x==u
           else (v-y)*pow(u-x,-1,p))%p
    z=(slope*slope+2-x-u)%p
    return z,(slope*(x-z)-y)%p

def mul(n,P,p):
    A=None
    while n:
        if n&1: A=add(A,P,p)
        P=add(P,P,p); n//=2
    return A

def xy(n,m):
    def dbl(P):
        x,z=P
        return (x*x-2*z*z)**2%m,4*x*z*(x*x-2*x*z+2*z*z)%m
    def diff(P,Q):
        x,z=P; y,w=Q
        return (x*y-2*z*w)**2%m,(x*w-y*z)**2%m
    P,Q=(1,0),(1,1)
    for b in bin(n)[2:]:
        C=diff(P,Q)
        if b=='0': P,Q=dbl(P),C
        else: P,Q=C,dbl(Q)
    return P

def D(k,m):
    x,z=xy(864*k+3,m)
    t=(1-2*z*pow(x,-1,m))%m
    return (t**6-30*t**4-24*t*t-1)%m

def prime(n):
    return all(n%d for d in range(2,int(n**0.5)+1))

eligible={}; switches=[]
for p in range(5,1001):
    if not prime(p): continue
    R=mul(864,(1,1),p)
    Q=add(mul(3,(1,1),p),(0,0),p)
    A=Q; r=0; es=[]; ins=[]
    while True:
        if A is not None:
            t=(1-A[0])%p
            if (t**6-30*t**4-24*t*t-1)%p==0:
                g=pow(2*t*(1-t*t)%p,(p-1)//2,p)
                assert g in (1,p-1)
                (es if g==1 else ins).append(r)
        A=add(A,R,p); r+=1
        if A==Q: break
    if es: eligible[p]=(r,es)
    if p==23: continue
    for k in ins:
        d0,d1=D(k,p*p),D(k+r,p*p)
        assert d0%p==d1%p==0
        a=d0//p; c=((d1-d0)//p)%p
        if c==0: continue
        j=(-a*pow(c,-1,p))%p; kr=k+r*j
        d2,d3=D(kr,p**3),D(kr+r*p,p**3)
        assert d2%(p*p)==d3%(p*p)==0
        assert ((d3-d2)//(p*p))%p==c
        switches.append((p,r,k,a,c,kr,d2//(p*p),d3//(p*p)))
        break
assert eligible=={83:(13,[1,11]),397:(49,[34]),491:(241,[111,212]),
617:(155,[48,93]),673:(169,[2,49,93,140]),811:(397,[244,255]),
907:(473,[41,409])}
assert [r[0] for r in switches]==[83,163,307,491,631,811,823]
print('eligible clocks',eligible)
print('depth switches p,r,k,a,c,kr,d2/p^2,d3/p^2',switches)
L=lcm(*(r for r,h in eligible.values()))
assert L==58087565190655
moduli=[169,49,241,155,397,473]
assert all(gcd(a,b)==1 for i,a in enumerate(moduli) for b in moduli[i+1:])
# 83 and 673 cannot both be eligible in the same residue.
h0=sum(((k%13 in [1,11]) ^ (k in [2,49,93,140])) for k in range(169))
assert h0==30
mean=Fraction(169-2*h0,169)
for p in [397,491,617,811,907]:
    r,h=eligible[p]; mean*=Fraction(r-2*len(h),r)
density=(1-mean)/2
assert density==Fraction(1735391145767,8298223598665)
print('period',L,'mean',mean,'odd density',density,float(density))
def crt(residues):
    return sum(a*(L//m)*pow(L//m,-1,m) for a,m in zip(residues,moduli))%L
base=crt([0]*6); assert base==0
for p,(r,h) in eligible.items():
    a=[0]*6
    if p in [83,673]: a[0]=h[0]
    else: a[moduli.index(r)]=h[0]
    k=crt(a)
    bits=[ell for ell,(s,hs) in eligible.items() if k%s in hs]
    assert bits==[p]
    print('eligible singleton',p,'k mod L',k)
print('PASS')
