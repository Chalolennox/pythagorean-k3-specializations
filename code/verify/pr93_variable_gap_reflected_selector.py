"""Exact direct moving selector checks; archived prime certificates are inputs."""
from fractions import Fraction as Q
from math import gcd
import json
import sympy as s
t=s.symbols('t')
D=t**6-30*t**4-24*t**2-1
b=(-t)*(t**3-30*t+2)
j=s.rem(b*b-2*b+2,D,t)
assert s.resultant(D,j,t)==3443630039081
print('q residue',j,'resultant',s.resultant(D,j,t))

def add(A,B,p=None):
    if A is None:return B
    if B is None:return A
    x,y=A;u,v=B
    if p:
        if x==u and (y+v)%p==0:return None
        l=((3*x*x-4*x+2)*pow(2*y,-1,p) if x==u else (v-y)*pow(u-x,-1,p))%p
        z=(l*l+2-x-u)%p;return z,(l*(x-z)-y)%p
    if x==u and y==-v:return None
    l=(3*x*x-4*x+2)/(2*y) if x==u else (v-y)/(u-x)
    z=l*l+2-x-u;return z,l*(x-z)-y

def ch(a,p):return {0:0,1:1,p-1:-1}[pow(a%p,(p-1)//2,p)]
P=(Q(1),Q(1));A=None;pts={}
for n in range(1,25):A=add(A,P);pts[n]=A
E={}
for k in range(1,13):
    a,den=pts[k][0].as_integer_ratio();z=1-t
    H=s.rem((den*z-a)**2*b*b-2*((den*z+a)*(a*z+2*den)-4*a*den*z)*b+(a*z-2*den)**2,D,t)
    R=int(s.resultant(D,H,t));assert R!=0;E[k]=R
    print('gap',k,'bits',abs(R).bit_length())
es=json.load(open('data/factorizations.json'))['entries']; count=neg=0
for e in es:
    if e['orbit']!='nP' or e['status']!='complete' or e['n']%2==0:continue
    n=e['n'];u,v=(1-pts[n][0]).as_integer_ratio()
    F=u**6-30*u**4*v*v-24*u*u*v**4-v**6
    assert abs(F)==int(e['N'])
    for p in map(int,e['primes']):
        tn=u*pow(v,-1,p)%p;bv=(-tn*(tn**3-30*tn+2))%p
        if ch(bv,p)!=1:continue
        char=ch(bv*bv-2*bv+2,p);count+=1;neg+=char==-1
        print('archived',n,p,tn,bv,char)
assert (count,neg)==(6,5)
for p,n in [(2089,377),(2477,25),(197,59),(197,33),(1901,823),(1901,85),(1229,329),(1229,137),(12113,2125),(11369,263)]:
    A=None;orb=[None]
    while True:
        A=add(A,(1,1),p)
        if A is None:break
        orb.append(A)
    r=len(orb);tn=(1-orb[n%r][0])%p;bv=(-tn*(tn**3-30*tn+2))%p
    if ch(bv,p)!=1:continue
    hits=[h for h in range(1,r) if orb[h][0]==bv]
    even=[(h-n)%r for h in hits if r%2 or (h-n)%2==0]
    print('witness',p,n,tn,bv,ch(bv*bv-2*bv+2,p),r,hits,even)
checks=0
for n in range(3,13,2):
    u,v=(1-pts[n][0]).as_integer_ratio();F=u**6-30*u**4*v*v-24*u*u*v**4-v**6;N=abs(F)
    bm=(-u)*(u**3-30*u*v*v+2*v**3)
    for k,R in E.items():
        a,d=pts[n+k][0].as_integer_ratio()
        G=gcd(N,a*v**4-d*bm)
        assert R%G==0;checks+=1
print('actual gcd divisibility checks',checks,'PASS')
for p,n,r,k in [(2089,377,527,678),(12113,2125,3069,2674)]:
    m=p*p;w=[0,1,2,3,-20];half=pow(2,-1,m)
    for i in range(5,n+k+2*r+2):
        j=i//2
        w.append((w[j+2]*w[j]**3-w[j-1]*w[j+1]**3 if i%2 else w[j]*(w[j+2]*w[j-1]**2-w[j-2]*w[j+1]**2)*half)%m)
    def tn(i):return w[i-1]*w[i+1]*pow(w[i]*w[i],-1,m)%m
    a=tn(n);b0=(-a*(a**3-30*a+2))%m
    xx=lambda i:(1-tn(i))%m
    s0=(xx(n+k)-b0)%m;s1=(xx(n+k+2*r)-b0)%m
    assert s0%p==s1%p==0
    s0//=p;s1//=p;slope=(s1-s0)%p
    assert w[r]%p==0 and w[r]%m and slope
    j0=(-s0*pow(slope,-1,p))%p
    print('lift',p,n,r,k,w[r],s0,s1,slope,j0,k+2*r*j0)
