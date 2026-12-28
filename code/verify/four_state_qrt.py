#!/usr/bin/env python3
"""Reconstructed compact replay of near-original four-state QRT experiment."""
from fractions import Fraction as Q
from math import gcd
from sympy import primerange
B=149
pattern=[(1,0,0),(0,1,0),(0,0,1),(1,1,1)]
selected={7:(0,3),149:(1,20),83:(2,18)}
primes=list(map(int,primerange(5,B+1)))
def leg(x,p):
    a=pow(x%p,(p-1)//2,p);assert a in (0,1,p-1)
    return -1 if a==p-1 else a
def channel(t,p):
    if (t**6-30*t**4-24*t*t-1)%p or leg(2*t*(1-t*t),p)!=1:return None
    assert p!=23
    d=leg(69,p)
    if d==-1:return 0
    assert d==1
    h=leg(30-t*t+2*pow(t,-1,p),p);assert h in (-1,1)
    return 1 if h==-1 else 2
def crt(a,m,b,p):return (a+m*((b-a)*pow(m,-1,p)%p))%(m*p)
def modq(x,p):return x.numerator*pow(x.denominator,-1,p)%p
M=144;aa=0;bb=2;seeds=[1]*4
for p in primes:
    if p in selected:
        j,h=selected[p];assert channel(h,p)==j
        z=[h if b[j] else 1 for b in pattern];v={}
        for i,x in enumerate(z):
            y=x*x*(z[(i-1)%4]+z[(i+1)%4])%p
            assert x not in v or v[x]==y
            v[x]=y
        ap=(v[h]-v[1])*pow(h-1,-1,p)%p;bp=(v[1]-ap)%p
    else:z=[1]*4;ap,bp=0,2
    aa=crt(aa,M,ap,p);bb=crt(bb,M,bp,p)
    seeds=[crt(a,M,b,p) for a,b in zip(seeds,z)];M*=p
ell=151;L=M*ell;q=1+L*10**12
base=[Q(3,4),Q(-40,9)]
aa=crt(aa,M,2,ell);bb=crt(bb,M,-4,ell)
def centered(x):return (x+L//2)%L-L//2
eps=Q(centered(aa-2),q);delta=Q(centered(bb+4),q)
a=2+eps;b=-4+delta
assert abs(eps)<Q(1,2*10**12) and abs(delta)<Q(1,2*10**12)
seq=[]
for i,t in enumerate(base):
    h=crt(seeds[i],M,modq(t,ell),ell)
    seq.append(Q(h+round((t*q-h)/L)*L,q))
def I(s,t):return s*s*t*t-a*s*t-b*(s+t)
K=I(*seq);assert modq(K,ell)==3
a2=(a*a+4*K)/4;a4=a*b*b/2;a6=b**4/4
r2,r4,r6=[modq(x,ell) for x in (a2,a4,a6)]
assert (r2,r4,r6)==(4,16,64)
disc=(r2*r2*r4*r4-4*r4**3-4*r2**3*r6-27*r6*r6+18*r2*r4*r6)%ell
assert disc==149
def add(U,V):
    if U is None:return V
    if V is None:return U
    x,y=U;u,v=V
    if x==u and (y+v)%ell==0:return None
    m=((3*x*x+2*r2*x+r4)*pow(2*y,-1,ell) if x==u else (v-y)*pow(u-x,-1,ell))%ell
    w=(m*m-r2-x-u)%ell
    return w,(m*(x-w)-y)%ell
P=(0,modq(b*b/2,ell));U=None
for n in range(1,75):
    U=add(U,P)
    assert (U is None)==(n==74)
def hits(t):
    h=[0]*3
    for p in primes:
        if p==23:assert (t**6-30*t**4-24*t*t-1)%p!=0;continue
        j=channel(t,p)
        if j is not None:h[j]+=1
    return tuple(x%2 for x in h)
def step(s,t):return ((modq(a,M)*t+modq(b,M))*pow(t,-2,M)-s)%M
for i,t in enumerate(seeds):
    assert t%144==1 and gcd(t,M)==1 and hits(t)==pattern[i]
    assert step(seeds[(i-1)%4],t)==seeds[(i+1)%4]
s,t=seeds[:2]
for n in range(2,61):
    assert t==seeds[(n-1)%4];s,t=t,step(s,t)
for n in range(2,6):
    s,t=seq[-2:];seq.append((a*t+b)/(t*t)-s);assert I(*seq[-2:])==K
def pt(s,t):return b*t,b*(2*t*t*s-a*t-b)/2
print("eps delta K-3",float(eps),float(delta),float(K-3))
for n,t in enumerate(seq,1):
    assert modq(t,M)==seeds[(n-1)%4]
    A=(1-t*t)/(1+t*t);B=2*t/(1+t*t);assert A*A+B*B==1
    print(n,float(t),pattern[(n-1)%4])
for i in range(1,len(seq)-1):
    X,Y=pt(seq[i-1],seq[i]);assert Y*Y==X**3+a2*X*X+a4*X+a6
    m=(Y-b*b/2)/X;XX=m*m-a2-X;YY=m*(X-XX)-Y
    assert (XX,YY)==pt(seq[i],seq[i+1])
print("PASS all finite-cutoff checks; full sign not evaluated")
