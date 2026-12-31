"""Relative 4P Selmer pairing replay.
Local images from the archived common Selmer certificate. Recompute all
17 global witness localizations and pair them with both local spaces.
Standard library only; no independent local Selmer or class-group solver.
"""
from math import gcd,isqrt
from fractions import Fraction as Q
u,v,h=-561,400,689
a=v*v-u*u;b=u*u+v*v;F=u**6-30*u**4*v*v-24*u*u*v**4-v**6;D=-2*u*v*h
P=[2,3,5,7,11,13,17,23,31,53,4372373,146767982243]
roots={2:[0,1,3],3:[0],5:[0,4,1],7:[4,2,1],11:[0],13:[0],17:[0,15,2],23:[1],31:[20,7,4],53:[0],4372373:[1909618],146767982243:[95157622062]}
spaces=[([0,72,130,202,288,360,418,490],[0,72,130,202,288,360,418,490]),([0,1],[0,1]),([0,10,34,40],[0,20,40,60]),([0,27,45,54],[0,30,39,57]),([0,1],[0,1]),([0,3],[0,3]),([0,5,17,20],[0,20,40,60]),([0,1],[0,1]),([0,10,34,40],[0,10,34,40]),([0,3],[0,3]),([0,1],[0,1]),([0,3],[0,3])]
f=lambda x:x**3+a*x+D
fp=lambda x:3*x*x+a
def vp(n,p):
 if not n:return 10000
 e=0
 while n%p==0:n//=p;e+=1
 return e
def sc(q,p):
 q=Q(q); e=vp(q.numerator,p)-vp(q.denominator,p); assert abs(e)<45
 q/=Q(p)**e;m=8 if p==2 else p;w=q.numerator*pow(q.denominator,-1,m)%m
 if p==2:return e%2|((w in (3,7))<<1)|((w in (3,5))<<2)
 return e%2|((pow(w,(p-1)//2,p)==p-1)<<1)
def lift(p,r):
 m=p
 for _ in range(1,72):
  r+=m*((-f(r)//m)*pow(fp(r),-1,p)%p);m*=p
 assert f(r)%m==0
 return r
rs=[0,1,3];m=4
for _ in range(2,83):
 rs=[x for r in rs for x in (r,r+m) if f(x)%(2*m)==0];m*=2
R={p:[lift(p,r) for r in roots[p]] for p in P if p!=2};R[2]=[next(x for x in rs if x%4==r) for r in (0,1,3)]
def norm(A,B,C=0):return A**3-2*A*A*C*a+A*B*B*a+3*A*B*C*D+A*C*C*a*a-B**3*D-B*C*C*a*D+C**3*D*D
def full(A,B,C,N):
 z=off=0
 for p in P:
  rr=R[p]
  if len(rr)==3:
   bits=3 if p==2 else 2
   row=[sc(N*(A+B*r+C*r*r),p) for r in rr];assert row[0]^row[1]^row[2]==0
   z|=sum(x<<(bits*i) for i,x in enumerate(row))<<off;off+=bits*3
  else:
   r=rr[0];w=-3*r*r-4*a
   U=N*(A-B*Q(r,2)+C*Q(r*r+w,4));V=N*(B*Q(1,2)-C*Q(r,2))
   def vq(x):return vp(x.numerator,p)-vp(x.denominator,p) if x else 10000
   va,vb=vq(U),vq(V)
   if vp(w,p)==1:
    k=min(2*va,2*vb+1);j=k//2;uu=(U if k%2==0 else V)/Q(p)**j/Q(w,p)**j
   else:
    assert sc(w,p)==2
    k=min(va,vb);uu=(U*U-V*V*w)/Q(p)**(2*k)
   z|=(k%2|(sc(uu,p)&2))<<off;off+=2
 return z
def pair(x,y):
 z=0
 for p in P:
  bits=3 if p==2 else 2;n=len(R[p])
  for _ in range(n):
   A=x&((1<<bits)-1);B=y&((1<<bits)-1);x>>=bits;y>>=bits
   e=A&1;f=B&1;u=(A>>1)&1;v=(B>>1)&1
   if p==2:z^=u*v^e*((B>>2)&1)^f*((A>>2)&1)
   elif n==3:z^=e*v^f*u^((p%4==3)*e*f)
   else:z^=e*v^f*u
 assert x==y==0
 return z
def insert(B,x):
 while x:
  j=x.bit_length()-1
  if j in B:x^=B[j]
  else:B[j]=x;return True
 return False
def rank(xs):
 B={}
 for x in xs:insert(B,x)
 return len(B)
ws=[(-4927,1,-119151458816),(-2025,1,-8299678800),(-689,1,-529703200),(0,1,-309223200),(47333,1,106037830642744),(3447,2,36349516875),(8448,7,432812186400),(23738,17,10795545110350),(15069,29,-6080638771200),(43581,29,69561128414400),(-34151,1,-39825022491280),(-6050,1,-220818286150),(-2903,1,-24324836464),(-2769,1,-21111723360),(-1647,1,-4522064736),(104,1,-324189320)]
B={}
for A,C,N in ws:
 assert norm(A,C)==N and gcd(A,C)==1
 t=abs(N)
 for p in P:
  while t%p==0:t//=p
 assert isqrt(t)**2==t
 assert insert(B,full(A,C,0,N))
c0=(3*u*v*h,-a,0);c=full(*c0,norm(*c0));assert insert(B,c)
assert len(B)==17 and all(pair(x,y)==0 for x in B.values() for y in B.values())
def localbasis(which):
 out=[];off=0
 for p,(A,C) in zip(P,spaces):
  S=A if which==0 else C if which==1 else set(A)&set(C)
  bb={}
  for j in sorted(S):
   if insert(bb,j):out.append(j<<off)
  off+=9 if p==2 else 6 if len(R[p])==3 else 2
 return out
ranks=[]
for i in range(3):
 S=localbasis(i)
 pr=rank(sum(pair(x,y)<<j for j,y in enumerate(S)) for x in B.values())
 ranks.append((len(S),pr))
 print('space',i,'dim',len(S),'pairing rank',pr,'Wperp intersection',len(S)-pr)
assert ranks==[(18,15),(18,14),(14,13)]
pairs=[(x,y) for x in (2,3) for y in (3,4) if 4-(x-1)-(y-1)>=0 and (4-(x-1)-(y-1))%2==0]
assert pairs==[(2,4),(3,3)]
assert all(4-(x-1)-(y-1)==0 for x,y in pairs)
print('relative possibilities',pairs,'mixed dimension 0')
print('PASS')
