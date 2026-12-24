"""Exact stdlib certificate: common 2-Selmer intersection at t=3/4.
Uses Minkowski, Dirichlet, and local Kummer descriptions; no Selmer engine.
"""
from math import isqrt
from fractions import Fraction as Q
from functools import lru_cache
import time
start=time.monotonic()
prime=lambda p:p>=2 and all(p%d for d in range(2,isqrt(p)+1))
f=lambda x:x**3+7*x-120
fp=lambda x:3*x*x+7
F=3**6-30*3**4*4**2-24*3**2*4**4-4**6
assert F==-97543==-23*4241 and prime(23) and prime(4241)
assert f(4)<0<f(5) # strictly increasing, no rational root
assert (-4*7**3-27*120**2)//4==F
# Basis (1,x,y=(x*x+x)/2): x²=-x+2y, xy=60-4x+y,
# y²=60+28x-3y. Thus integral order with squarefree discriminant F.
# Minkowski bound < (4/(3.14))* (6/27)*313 <89.
assert 313**2>abs(F) and Q(400,314)*Q(6,27)*313<89
ps=[p for p in range(2,89) if prime(p)]+[4241]
fac={}
for p in ps:
 if p==2:
  fac[p]=[(0,1,1),(1,1,1),(3,1,1)];continue
 roots=[r for r in range(p) if f(r)%p==0]
 data=[(r,2 if fp(r)%p==0 else 1,1) for r in roots]
 n=3-sum(e for r,e,d in data)
 if n:data.append((-1,1,n))
 assert sum(e*d for r,e,d in data)==3
 fac[p]=data
keys=[(p,r) for p in ps for r,e,d in fac[p] if d<3]
idx={k:i for i,k in enumerate(keys)}
# At 2 the integral basis has three residue maps (x,y)=(0,0),(1,1),(1,0).
# Lift the three distinct branches of f; all surviving roots in each class
# modulo 4 agree up to the last precision bit (f' may have valuation 1).
rs=[0,1,3];m=4
for j in range(2,66):
 rs=[a for r in rs for a in (r,r+m) if f(a)%(2*m)==0];m*=2
r2={r:next(x for x in rs if x%4==r) for r in (0,1,3)}
for r in r2:
 assert all((x-r2[r])%(m//2)==0 for x in rs if x%4==r)
def norm(a,b,c):
 A,D,G=a,60*c,60*(b+c);B,E,H=b,a-b-4*c,-4*b+28*c;C,F,I=c,2*b+c,a+b-3*c
 return A*(E*I-F*H)-D*(B*I-C*H)+G*(B*F-C*E)
def vp(n,p):
 if not n:return 1000
 e=0
 while n%p==0:e+=1;n//=p
 return e
@lru_cache(None)
def lift(p,r,k):
 m=p
 for j in range(1,k):
  r+=m*((-f(r)//m)*pow(fp(r),-1,p)%p);m*=p
 assert f(r)%m==0
 return r
def rel(a,b,c):
 N=abs(norm(a,b,c));row=0;assert N
 for p in ps:
  if N%p:continue
  e=vp(N,p);N//=p**e;rem=e;other=[]
  for r,ram,d in fac[p]:
   if p==2:
    assert e<60
    x=r2[r];j=vp(a+b*x+c*((x*x+x)//2),2)
   elif r!=-1 and ram==1:
    x=lift(p,r,e+1);j=vp(2*a+2*b*x+c*(x*x+x),p)
   else:other.append((r,d));continue
   assert j<=rem
   rem-=j
   if j%2:row^=1<<idx[p,r]
  if other:
   assert len(other)==1
   r,d=other[0];assert rem%d==0
   if rem//d%2 and d<3:row^=1<<idx[p,r]
  else:assert rem==0
 assert N==1
 return row
def insert(basis,row):
 while row:
  j=row.bit_length()-1
  if j in basis:row^=basis[j]
  else:basis[j]=row;return True
 return False
basis={}
for p in ps:insert(basis,sum((e%2)<<idx[(p,r)] for r,e,d in fac[p] if d<3))
relations=[(-5,-5,-5),(-5,-5,-4),(-5,-5,-2),(-5,-5,-1),(-5,-5,1),(-5,-5,2),(-5,-5,3),(-5,-5,5),(-5,-4,-3),(-5,-4,-1),(-5,-3,2),(-5,-2,-5),(-5,-1,-4),(-5,-1,1),(-5,3,5),(-4,-4,-2)]
for a,b,c in relations:assert insert(basis,rel(a,b,c))
# All relations have zero bit on one extra prime above 4241, and full rank
# in the other columns, including every Minkowski generator.
assert len(keys)==31 and len(basis)==30
extra=idx[4241,3055]
assert all((row>>extra)&1==0 for row in basis.values())
assert set(basis)==set(range(31))-{extra}
print('Minkowski ideal-relation rank: 30/31; all small generators zero modulo 2')
print('Class group modulo 2: trivial')
# Check the common zero condition at 7 directly on torsion Kummer images.
u,v=3,4;a=v*v-u*u;b=u*u+v*v
dM=Q(-8*u*v*F,a**3*b);dL=Q(-6*a*b)
def unit(q,p):
 e=vp(q.numerator,p)-vp(q.denominator,p);h=q/Q(p)**e
 return e,h.numerator*pow(h.denominator,-1,p)%p
assert unit(dM,7)[0]==-3 and unit(dL,7)[0]==1
def torsion_space(roots,h,p):
 rows={0}
 for i,r in enumerate(roots):
  vbits=ubits=0;der=1
  for j,s in enumerate(roots):
   if i!=j:
    vbits|=1<<j;ubits|=int(pow(h*(r-s)%p,(p-1)//2,p)==p-1)<<j
    der=der*(r-s)%p
  ubits|=int(pow(der,(p-1)//2,p)==p-1)<<i
  rows.add(vbits|(ubits<<3))
 assert len(rows)==4 and all(x^y in rows for x in rows for y in rows)
 return rows
r=[1,2,4]
BM=torsion_space([2*x*pow(5,-1,7)%7 for x in r],unit(dM,7)[1],7)
BL=torsion_space([(42*x*x+1080*x+196)%7 for x in r],unit(dL,7)[1],7)
assert BM&BL=={0}
print('Common Kummer image at 7: zero')
S=[2,3,5,23,4241]
# S has 11 primes in the cubic field. Norm-square forces 5 independent
# parity conditions, one per rational prime, leaving at most 6 dimensions.
assert sum(len(fac[p]) for p in S)==11

def localvec(a,b,c,N,p):
 r=next(r for r,e,d in fac[p] if r!=-1 and e==1)
 R=lift(p,r,32);w2=-3*R*R-28
 A=N*(8*a-4*b*R+c*(R*R+w2-2*R));B=N*(4*b+2*c*(1-R))
 va,vb=vp(A,p),vp(B,p)
 if p in (23,4241):
  assert vp(w2,p)==1
  k=min(2*va,2*vb+1);h=k//2;assert h<28
  base=(A if k%2==0 else B)//p**h
  uu=base*pow(8,-1,p)*pow(w2//p,-h,p)%p
 else:
  assert pow(w2%p,(p-1)//2,p)==p-1
  h=min(va,vb);k=h;assert h<28
  uu=((A//p**h)**2-(B//p**h)**2*w2)%p
 assert uu%p
 return (k%2)|(int(pow(uu,(p-1)//2,p)==p-1)<<1)
cc=(540,-21,0);cn=norm(*cc)
C={p:localvec(*cc,cn,p) for p in (3,5,23,4241)}
assert C=={3:1,5:3,23:1,4241:1}
print('Common nonzero class c, local vectors:',C)
def obs(a,b,c,N):
 tmp=abs(N)
 for p in S:
  while tmp%p==0:tmp//=p
 assert tmp==1 and norm(a,b,c)==N
 vals=[(N*(2*a+2*b*r+c*(r*r+r))*pow(2,-1,7))%7 for r in (1,2,4)]
 assert all(vals) and pow(vals[0]*vals[1]*vals[2]%7,3,7)==1
 bits=sum(int(pow(v,3,7)==6)<<i for i,v in enumerate(vals[:2]))
 for i,p in enumerate((3,5,23,4241),2):
  q=localvec(a,b,c,N,p)
  if q not in (0,C[p]):bits|=1<<i
 return bits
assert obs(*cc,cn)==0
witnesses=[(-40,-40,18,102400,4),(-40,-32,22,11923200,1),(-40,-32,40,106168320,34),(-40,-8,11,1884160,60),(-40,-6,6,81920,59),(-40,7,1,16560,12)]
ob={}
for a,b,c,N,row in witnesses:
 assert obs(a,b,c,N)==row and insert(ob,row)
 print('witness:',(a,b,c,N),'obstruction mask:',row)
assert len(ob)==6
# Dirichlet: norm-square units modulo squares have dimension 1 (signature 1,1).
# Cl[2]=0 => ambient norm-square dimension <=7. Six independent tests
# leave at most one dimension. The common class c supplies it.
print('Ambient dimension <=7; obstruction rank 6; common dimension 1; reduced dimension 0')
print('PASS')
print('elapsed seconds:',round(time.monotonic()-start,3))
