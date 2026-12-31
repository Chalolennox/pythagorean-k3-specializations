"""Python 3 standard library. Exact local squareclass and rank-nine witness certificate at 3P."""
from fractions import Fraction as Q
from functools import lru_cache
from math import isqrt
from time import monotonic
start=monotonic()
u,v=-40,9;a=v*v-u*u;b=u*u+v*v;F=u**6-30*u**4*v*v-24*u*u*v**4-v**6
assert (a,b,F)==(-1519,1681,-2377273841)
assert F==-307*7743563 and all(p%d for p in (307,7743563) for d in range(2,isqrt(p)+1))
M=Q(-8*u*v*F,a**3*b);L=Q(-6*a*b)
f=lambda x:x**3-1519*x+29520
fp=lambda x:3*x*x-1519
assert all(f(r)%11 for r in range(11))

def vp(x,p):
 if not x:return 1000
 x=Q(x);n=x.numerator;d=x.denominator;e=0
 while n%p==0:n//=p;e+=1
 while d%p==0:d//=p;e-=1
 return e

def sc(x,p):
 e=vp(x,p);assert -10<=e<40
 x=Q(x)/Q(p)**e;h=x.numerator*pow(x.denominator,-1,p)%p
 assert h
 return (e%2)|((pow(h,(p-1)//2,p)==p-1)<<1)

@lru_cache(None)
def lift(p,r):
 m=p
 for j in range(1,48):
  assert f(r)%m==0
  r+=m*((-f(r)//m)*pow(fp(r),-1,p)%p);m*=p
 assert f(r)%m==0
 return r

def span(xs):
 S={0}
 for x in xs:S|={x^y for y in S}
 return S

def vec(vals,p):
 c=[sc(x,p) for x in vals];assert c[0]^c[1]^c[2]==0
 return sum(x<<(2*j) for j,x in enumerate(c))

SP={3:{0,10,34,40},5:{0,20},41:{0,60},31:{0}}
R={p:[lift(p,r) for r in range(p) if f(r)%p==0] for p in SP}
for p in (3,5,31,41):
 r=R[p];assert len(r)==3
 E=[M*Q(2*x,41) for x in r]
 K=[L*(6*a*x*x+738*u*v*x+4*a*a) for x in r]
 def torsion(rr):
  return span(vec([x-y if i!=j else (x-rr[(i+1)%3])*(x-rr[(i+2)%3]) for j,y in enumerate(rr)],p) for i,x in enumerate(rr))
 A=torsion(E);B=torsion(K)
 if p!=31:
  # Rational x in the short twist model, with square RHS in Q_p.
  x={3:15,5:2,41:5043}[p]
  B=span(list(B)+[vec([x-y for y in K],p)])
 assert len(A)==len(B)==4 # exact, dim E(Q_p)/2 = dim E(Q_p)[2] = 2
 assert A&B==SP[p]
 print('p=',p,'M=',sorted(A),'L=',sorted(B),'common=',sorted(A&B))

def norm(a,b,c):return a**3+3038*a*a*c-1519*a*b*b+88560*a*b*c+2307361*a*c*c-29520*b**3+44840880*b*c*c+871430400*c*c*c

def lv(A,B,C,N,p):
 r=lift(p,{307:9,7743563:1131654}[p]);w2=-3*r*r+6076;assert vp(w2,p)==1
 x=N*(4*A-2*B*r+C*(r*r+w2));y=N*(2*B-2*C*r)
 va,vb=vp(x,p),vp(y,p);k=min(2*va,2*vb+1);h=k//2;assert h<40
 base=(x if k%2==0 else y)//p**h
 uu=base*pow(4,-1,p)*pow(w2//p,-h,p)%p
 assert uu%p;return k%2|((pow(uu,(p-1)//2,p)==p-1)<<1)
cc=(-44280,1519,0);cn=norm(*cc)
C={p:lv(*cc,cn,p) for p in (307,7743563)};assert C=={307:1,7743563:3}
print('common class at ramified primes:',C)

def obs(A,B,Cc,N):
 m=0;offset=0
 for p in (31,3,5,41):
  x=vec([N*(A+B*r+Cc*r*r) for r in R[p]],p)
  y=min(x^s for s in SP[p]);m|=y<<offset;offset+=6
 for p in (307,7743563):
  x=lv(A,B,Cc,N,p);m|=(x not in (0,C[p]))<<offset;offset+=1
 return m
assert obs(*cc,cn)==0
piv={}
def insert(x):
 while x:
  j=x.bit_length()-1
  if j in piv:x^=piv[j]
  else:piv[j]=x;return True
 return False
S=[2,3,5,41,307,7743563]
ws=[(369,-40,0,1042705809,50331682),(-882,-19,0,1350,36218112),(-510,-11,0,377610,37487906),(-45,-1,0,6750,19563810),(-17,-1,0,50430,16938082),(0,-1,0,29520,163840),(9,-1,0,16578,53093642),(22,-1,0,6750,5305418),(1640,-99,1,2646969840,38052170)]
for A,B,Cc,N,m in ws:
 assert norm(A,B,Cc)==N
 q=abs(N)
 for p in S:
  while q%p==0:q//=p
 assert q==1 and obs(A,B,Cc,N)==m and insert(m)
 print('witness',A,B,Cc,N,m)
assert len(piv)==9
print('obstruction rank 9; c norm',cn)
print('Combined with C++ ideal certificate: ambient <=10; common dimension 1; reduced dimension 0')
print('PASS; elapsed',round(monotonic()-start,3),'s')
