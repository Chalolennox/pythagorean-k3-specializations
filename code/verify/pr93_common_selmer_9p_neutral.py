"""Python 3 stdlib; 9P local common Kummer conditions.
Large F primalities imported from archived complete factorization, not reproved.
No class group or global Selmer computation.
"""
from fractions import Fraction as Q
from math import prod,isqrt
P=(Q(1),Q(1));R=None
def add(R,P):
 if R is None:return P
 x,y=R;z,w=P
 if x==z and y==-w:return None
 m=(3*x*x-4*x+2)/(2*y) if x==z else (w-y)/(z-x)
 X=m*m+2-x-z;return X,m*(x-X)-y
for n in range(1,10):R=add(R,P)
t=1-R[0];u,v=t.numerator,t.denominator;a=v*v-u*u;b=u*u+v*v;h=isqrt(b);F=u**6-30*u**4*v*v-24*u*u*v**4-v**6;D=-2*u*v*h
assert (u,v)==(360706316862320,1115133122044881) and h*h==b
f=lambda x:x**3+a*x+D
fp=lambda x:3*x*x+a
assert all(f(x)%29 for x in range(29))
U={2:4,5:1,11:1,13:1,17:1,23:1,31:1,53:1,49081:1};V={3:4,593:2,6257:2};AA={7:2,1831:2,2143:2,37313:1,65537:1,603521:1};B={41:2,170537:2,167622593:2};FF=[599,27269502419,505725298418800171,941088050120417071,949422469729513196700385704989772978754361]
for n,fac in [(u,U),(v,V),(a,AA),(b,B)]:
 assert n==prod(p**e for p,e in fac.items());assert all(all(p%d for d in range(2,isqrt(p)+1)) for p in fac)
assert -F==prod(FF) and len(set(FF))==5
chi=lambda x,p: 1 if pow(x%p,(p-1)//2,p)==1 else -1
print('t=',t,'F squarefree from archived factors; irreducible mod29')
for p in FF:
 r=6*u*v*pow(a,-1,p)%p
 assert r not in (2,-1%p) and (2+2*r)%p and chi(2*u*v*a,p)==-1 and chi(2+2*r,p)==1
 print('F',p,'split',chi(2*u*v*a,p),'Q_E cluster unit',chi(2-r,p),'chi2',chi(2,p))
assert [chi(2-6*u*v*pow(a,-1,p),p) for p in FF]==[-1,-1,1,1,1]
Y=4*R[1]/(1+t*t)
assert Y*Y==8+8*Q(a,b)-16*Q(u*v,b)
rows=[]
for p,k in U.items():
 if p>=5:rows.append((p,'u',1,1))
for p,k in V.items():
 if p>=5:
  assert k==2 and p%4==1;rows.append((p,'v',1,0))
for p,k in AA.items():
 d=2 if p%3==1 else 1
 assert k%2==0 or p%12!=7
 rows.append((p,'a',d,d if k%2 else 0))
for p,k in B.items():
 assert k==2;rows.append((p,'b',1,1))
for p in FF:rows.append((p,'F',1,1))
assert (sum(x[2] for x in rows),sum(x[3] for x in rows))==(27,19)
print('tame local dimension 27, valuation dimension 19, no a exclusion')
def vp(x,p):
 x=Q(x);n,d=x.numerator,x.denominator
 if n==0:return 9999
 e=0
 while n%p==0:n//=p;e+=1
 while d%p==0:d//=p;e-=1
 return e
def sc(x,p):
 e=vp(x,p);assert abs(e)<90
 x=Q(x)/Q(p)**e;mod=8 if p==2 else p;w=x.numerator*pow(x.denominator,-1,mod)%mod
 if p==2:return e%2|((w in (3,7))<<1)|((w in (3,5))<<2)
 return e%2|((chi(w,p)==-1)<<1)
def lift(p,r,k=180):
 m=p
 for i in range(1,k):
  assert f(r)%m==0
  r+=m*((-f(r)//m)*pow(fp(r),-1,p)%p);m*=p
 assert f(r)%m==0
 return r
def span(xs):
 S={0}
 for x in xs:S|={x^y for y in S}
 return S
M=Q(-8*u*v*F,a**3*b);L=Q(-6*a*b)
roots=[lift(3,r) for r in range(3) if f(r)%3==0];assert len(roots)==3
def space3(rr):
 e=min(vp(r,3) for r in rr);scale=Q(3)**(2*(e//2));rr=[r/scale for r in rr]
 def vec(x):
  s=[sc(y,3) for y in x];assert s[0]^s[1]^s[2]==0
  return sum(z<<(2*j) for j,z in enumerate(s))
 S=span(vec([x-y if i!=j else (x-rr[(i+1)%3])*(x-rr[(i+2)%3]) for j,y in enumerate(rr)]) for i,x in enumerate(rr))
 candidates=list(map(Q,range(-100,101)))
 for r in rr:
  for k in range(-2,20):
   for j in (1,2,4,5):candidates.append(r+j*Q(3)**k)
 for x in candidates:
  if len(S)==4:break
  vals=[x-r for r in rr]
  if any(abs(vp(y,3))>=90 for y in vals):continue
  s=[sc(y,3) for y in vals]
  if s[0]^s[1]^s[2]==0:S=span(list(S)+[vec(vals)])
 assert len(S)==4
 return S
E=[M*Q(2*r,h) for r in roots];K=[L*(6*a*r*r+18*h*u*v*r+4*a*a) for r in roots]
B3,C3=space3(E),space3(K);J3=B3&C3
v3={sum(((x>>(2*i))&1)<<i for i in range(3)) for x in J3}
print('3: M',sorted(B3),'L',sorted(C3),'common',sorted(J3),'valuation',sorted(v3))
R2=lift(2,0);assert vp(R2,2)>=2
s2=a+3*R2*R2//4;assert s2%8==1
rr=[1,3,5,7];m=8
for j in range(3,160):
 rr=[x for r in rr for x in (r,r+m) if (x*x-s2)%(2*m)==0];m*=2
s=rr[0]
def mul(x,y):return x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]
def norm(x):return x[0]**2+x[1]**2
def div(x,y):
 n=norm(y);z=mul(x,(y[0],-y[1]));return Q(z[0],n),Q(z[1],n)
def sub(x,y):return x[0]-y[0],x[1]-y[1]
def sq(x):
 if x==(0,0):return True
 k=vp(norm(x),2)
 if k%2:return False
 assert abs(k)<100
 pi=(Q(1),Q(1));z=x
 for _ in range(abs(k)):z=div(z,pi) if k>0 else mul(z,pi)
 assert vp(norm(z),2)==0
 return any(vp(norm(sub(z,mul((i,j),(i,j)))),2)>=5 for i in range(8) for j in range(8) if (i+j)%2)
reps=[(Q(1),Q(0))]
for x in [(Q(1),Q(1))]+[(Q(i),Q(j)) for i in range(8) for j in range(8) if (i+j)%2]:
 if not any(sq(div(x,y)) for y in reps):reps+= [mul(x,y) for y in reps]
assert len(reps)==16
def qclass(x):
 hits=[i for i,y in enumerate(reps) if sq(div(x,y))];assert len(hits)==1;return hits[0]
def ev(A,B,C):
 x,y=Q(-R2,2),Q(s)
 return A+B*x+C*(x*x-y*y), B*y+2*C*x*y
def space2(A,B,C):
 r=A+B*R2+C*R2*R2;q=ev(A,B,C)
 e=min(vp(r,2),vp(q[0],2),vp(q[1],2));scale=Q(2)**(2*(e//2));r/=scale;q=tuple(z/scale for z in q)
 S=span([qclass(sub((r,0),q))])
 candidates=list(map(Q,range(-200,201)))
 for z in [r,q[0]]:
  for k in range(-2,35):
   for j in (1,3,5,7):candidates.append(z+j*Q(2)**k)
 for X in candidates:
  if len(S)==4:break
  Z=sub((X,0),q);N=norm(Z)
  if abs(vp(X-r,2))>=60 or abs(vp(N,2))>=60:continue
  if sc((X-r)*N,2)==0:S=span(list(S)+[qclass(Z)])
 assert len(S)==4,(S,r,q)
 return S
B2=space2(0,M*Q(2,h),0);C2=space2(4*L*a*a,18*L*h*u*v,6*L*a)
J2=B2&C2;v2={vp(norm(reps[j]),2)%2 for j in J2}
print('2: M',sorted(B2),'L',sorted(C2),'common',sorted(J2),'valuation',sorted(v2))
print('total common dimension',27+len(J2).bit_length()-1+len(J3).bit_length()-1,'total allowed valuation dimension',19+len(v2).bit_length()-1+len(v3).bit_length()-1)
print('PASS')
