"""Python 3 standard library. Partial 4P common Selmer certificate.
Does not compute the S-class group; no exact global Selmer dimension claimed.
"""
from fractions import Fraction as Q
from math import gcd,isqrt
u,v=-561,400;a=v*v-u*u;b=u*u+v*v;h=689;F=u**6-30*u**4*v*v-24*u*u*v**4-v**6
D=-2*u*v*h
f=lambda x:x**3+a*x+D
fp=lambda x:3*x*x+a
M=Q(-8*u*v*F,a**3*b);L=Q(-6*a*b)
P=[2,3,5,7,11,13,17,23,31,53,4372373,146767982243]
def vp(x,p):
 if not x:return 999999
 x=Q(x);n,d=x.numerator,x.denominator;e=0
 while n%p==0:n//=p;e+=1
 while d%p==0:d//=p;e-=1
 return e
def sc(x,p):
 e=vp(x,p);assert abs(e)<40,(x,p,e)
 x=Q(x)/Q(p)**e;mod=8 if p==2 else p;w=x.numerator*pow(x.denominator,-1,mod)%mod
 if p==2:return (e%2)|((w in (3,7))<<1)|((w in (3,5))<<2)
 return (e%2)|((pow(w,(p-1)//2,p)==p-1)<<1)
def lift(p,r,k=72):
 m=p
 for i in range(1,k):
  r+=m*((-f(r)//m)*pow(fp(r),-1,p)%p);m*=p
 assert f(r)%m==0
 return r
rs=[0,1,3];m=4
for i in range(2,83):
 rs=[x for r in rs for x in (r,r+m) if f(x)%(2*m)==0];m*=2
r2=[next(x for x in rs if x%4==r) for r in (0,1,3)]
assert all((x-r2[(0,1,3).index(x%4)])%(m//2)==0 for x in rs)
assert b==h*h and F==-4372373*146767982243
assert all(q%d for q in (4372373,146767982243) for d in range(2,isqrt(q)+1))
assert -4*a**3-27*D*D==4*F
assert any(all(f(r)%p for r in range(p)) for p in (3,5,7,11,13,17,19,23,29,31,37))
roots={2:[0,1,3],3:[0],5:[0,4,1],7:[4,2,1],11:[0],13:[0],17:[0,15,2],23:[1],31:[20,7,4],53:[0],4372373:[1909618],146767982243:[95157622062]}
for p,rr in roots.items():
 if p==2:continue
 assert len(set(rr))==len(rr) and all(f(r)%p==0 and fp(r)%p for r in rr)
 if p<1000:assert set(rr)=={r for r in range(p) if f(r)%p==0}
 else:
  r=rr[0];assert f((-r*pow(2,-1,p))%p)%p==0 and fp((-r*pow(2,-1,p))%p)%p==0
# Integral basis (1,alpha,beta=(alpha^2+alpha)/2); disc=F squarefree.
assert D%4==0 and (a+1)%2==0 and (-D-a-1)%4==0
print('parameters',a,b,F,D,'M',M,'L',L,'roots',roots)
def span(V):
 S={0}
 for x in V:S|={x^y for y in S}
 return S
def add(S,x):return S|{x^y for y in S}
def split_vec(vals,p):
 codes=[sc(x,p) for x in vals];assert codes[0]^codes[1]^codes[2]==0,codes
 bits=3 if p==2 else 2
 return sum(x<<(bits*j) for j,x in enumerate(codes))
def qsc(X,w,p):
 A,B=X;va,vb=vp(A,p),vp(B,p)
 if vp(w,p)==1:
  k=min(2*va,2*vb+1);j=k//2;U=(A if k%2==0 else B)/Q(p)**j/Q(w,p)**j
  return (k%2)|(sc(U,p)&2)
 else:
  assert sc(w,p)==2
  k=min(va,vb);U=(A*A-B*B*w)/Q(p)**(2*k)
  return (k%2)|(sc(U,p)&2)
def evalquad(A,B,C,R,w):return (A-B*Q(R,2)+C*Q(R*R+w,4),B*Q(1,2)-C*Q(R,2))
def local(p):
 if p==2:rr=r2
 else:rr=[lift(p,r) for r in roots[p]]
 if len(rr)==3:
  E=[M*Q(2*r,h) for r in rr];K=[L*(6*a*r*r+18*h*u*v*r+4*a*a) for r in rr];N=8 if p==2 else 4
  def localspace(RR):
   e=min(vp(r,p) for r in RR);scale=Q(p)**(2*(e//2));RR=[r/scale for r in RR]
   assert abs(vp(scale,p))<16
   S=span(split_vec([r-y if i!=j else (r-RR[(i+1)%3])*(r-RR[(i+2)%3]) for j,y in enumerate(RR)],p) for i,r in enumerate(RR))
   candidates=list(map(Q,range(-2*p-5,2*p+6)))
   for r in RR:
    k=max(vp(r-z,p) for z in RR if z!=r)
    for j in range(max(0,k-3),k+6):
     if j>=30:continue
     for z in range(1,min(16,p*2)):
      if z%p:candidates.append(r+z*Q(p)**j)
   for X in candidates:
    if len(S)==N:break
    vals=[X-r for r in RR]
    if any(abs(vp(y,p))>=40 for y in vals):continue
    c=[sc(y,p) for y in vals]
    if c[0]^c[1]^c[2]==0:S=add(S,split_vec(vals,p))
   assert len(S)==N,(p,RR,S)
   return S
  B,C=localspace(E),localspace(K)
  return B,C,rr,None
 else:
  assert len(rr)==1;R=rr[0];w=-3*R*R-4*a
  if p>1000:return None,None,R,w # previous odd-F common-line theorem
  def localspace(A,B,C):
   r=A+B*R+C*R*R;Y=evalquad(A,B,C,R,w)
   e=min(vp(r,p),vp(Y[0],p),vp(Y[1],p));scale=Q(p)**(2*(e//2));r/=scale;Y=tuple(y/scale for y in Y)
   assert abs(vp(scale,p))<16
   Z=(r-Y[0],-Y[1]);q=qsc(Z,w,p)
   if q:return {0,q}
   candidates=list(map(Q,range(-2*p-5,2*p+6)))
   for j in range(0,12):
    for z in range(1,min(16,2*p)):
     if z%p:candidates.append(r+z*Q(p)**j)
   for X in candidates:
    if abs(vp(X-r,p))>=40:continue
    Z=(X-Y[0],-Y[1]);N=Z[0]**2-Z[1]**2*w
    if abs(vp(N,p))>=40:continue
    if sc((X-r)*N,p)==0:
     q=qsc(Z,w,p)
     if q:return {0,q}
   raise RuntimeError((p,r,Y))
  return localspace(0,M*Q(2,h),0),localspace(4*L*a*a,18*L*h*u*v,6*L*a),R,w
def norm(A,B,C):return A**3-2*A*A*C*a+A*B*B*a+3*A*B*C*D+A*C*C*a*a-B**3*D-B*C*C*a*D+C**3*D*D
def lv(A,B,C,N,p,R,w):
 if w is None:return split_vec([N*(A+B*r+C*r*r) for r in R],p)
 return qsc(tuple(N*y for y in evalquad(A,B,C,R,w)),w,p)
loc={};cc=(3*u*v*h,-a,0);cn=norm(*cc)
print('c',cc,cn)
for p in P:
 B,C,R,w=local(p)
 c=lv(*cc,cn,p,R,w)
 if B is None:B=C={0,c};assert c
 J=B&C;assert c in J,(p,B,C,c)
 bits=3 if p==2 else 2
 if w is None:val={sum(((z>>(bits*i))&1)<<i for i in range(3)) for z in J}
 else:val={z&1 for z in J}
 print(p,'M',sorted(B),'L',sorted(C),'common',sorted(J),'c',c,'val',sorted(val))
 loc[p]=(J,R,w,val)
S=[2,3,11,13,17,23,53,4372373,146767982243]
def ob(A,B,C,N):
 z=0;off=0
 for p,(J,R,w,vs) in loc.items():
  v=lv(A,B,C,N,p,R,w);res=min(v^j for j in J);z|=res<<off;off+=9 if p==2 else 6 if w is None else 2
 return z
def insert(basis,row):
 while row:
  k=row.bit_length()-1
  if k in basis:row^=basis[k]
  else:basis[k]=row;return True
 return False
basis={}
ws=[(-4927,1,-119151458816,4231,52781139645503),(-2025,1,-8299678800,665,17592875221028),(-689,1,-529703200,155,52781948883977),(0,1,-309223200,5,17592186044434),(47333,1,106037830642744,13237,2199028519981),(3447,2,36349516875,6475,35202929000502),(8448,7,432812186400,20245,37383428919314),(23738,17,10795545110350,14945,54975586653220),(15069,29,-6080638771200,3815,17852289033),(43581,29,69561128414400,145985,37401284313106)]
for A,B,N,r,z in ws:
 assert gcd(A,B)==1 and N==norm(A,B,0)
 T=abs(N)
 for p in S:
  while T%p==0:T//=p
 assert T==r*r and ob(A,B,0,N)==z and insert(basis,z)
 print('witness',A,B,N,r,z)
assert ob(*cc,cn)==0 and len(basis)==10
assert len(S)==9 and sum(3 if loc[p][2] is None else 2 for p in S)==20
assert sum(len(loc[p][3]).bit_length()-1 for p in P)==9
assert all(loc[p][3]=={0} for p in P if p not in S)
print('full S valuation dimension 11; restricted dimension 9; obstruction rank 10')
print('reduced common dimension <= 1 + dim Cl(O_{A,S})[2]')
print('PASS')

print('forbidden valuation tests at 2 and 17')
T=[]
for A,B,N,r,z in ws:
 q=0
 for i,p in enumerate([2,17]):
  J,R,w,vs=loc[p];q|=(lv(A,B,0,N,p,R,w)&1)<<i
 T.append(q)
print(T)
Vbasis={}
for q in T:insert(Vbasis,q)
assert len(Vbasis)==2
Cbas={};Rbas={}
for i,(q,(_,_,_,_,z)) in enumerate(zip(T,ws)):
 while q:
  k=q.bit_length()-1
  if k in Cbas:q^=Cbas[k][0];z^=Cbas[k][1]
  else:Cbas[k]=(q,z);break
 if not q:assert insert(Rbas,z)
assert len(Rbas)==8
print('restriction rank 2; restricted obstruction rank 8; valuation image in Cl/2 unchanged')
