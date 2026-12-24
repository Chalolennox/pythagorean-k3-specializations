"""Exact stdlib replay, using the preceding common-Selmer class-group certificate.
See notes/individual_selmer_2p_absolute_signs.md.
"""
from fractions import Fraction as Q
from math import prod
F=-97543
f=lambda x:x**3+7*x-120
fp=lambda x:3*x*x+7
def norm(a,b,c):
 A,D,G=a,60*c,60*(b+c);B,E,H=b,a-b-4*c,-4*b+28*c;C,F,I=c,2*b+c,a+b-3*c
 return A*(E*I-F*H)-D*(B*I-C*H)+G*(B*F-C*E)
def vp(n,p):
 if not n:return 1000
 e=0
 while n%p==0:n//=p;e+=1
 return e
def insert(B,x):
 while x:
  k=x.bit_length()-1
  if k in B:x^=B[k]
  else:B[k]=x;return True
 return False
def rank(xs):
 B={}
 for x in xs:insert(B,x)
 return len(B)
def span(xs):
 B={0}
 for x in xs:B|={y^x for y in B}
 return B
S=[2,3,5,7,23,4241]
def smooth(N):
 if N==0:return False
 N=abs(N)
 for p in S:
  while N%p==0:N//=p
 return N==1
def lift(p,r,k):
 m=p
 for j in range(1,k):
  r+=m*((-f(r)//m)*pow(fp(r),-1,p)%p);m*=p
 assert f(r)%m==0
 return r
r7=[lift(7,r,32) for r in (1,2,4)]
def vec7(a,b,c,N):
 rows=0
 for j,x in enumerate(r7):
  y=N*(2*a+2*b*x+c*(x*x+x));e=vp(y,7);assert e<28
  h=y//7**e*pow(2,-1,7)%7
  rows|=(e%2)<<j;rows|=(pow(h,3,7)==6)<<(j+3)
 return rows
extras=[(-20,-20,-11,-4121600),(-20,-20,-8,-2293760)]
assert rank([vec7(*w)&7 for w in extras])==2
print('extra valuation witnesses',extras,[vec7(*w)&7 for w in extras])
W=[(-40,-40,18,102400),(-40,-32,22,11923200),(-40,-32,40,106168320),(-40,-8,11,1884160),(-40,-6,6,81920),(-40,7,1,16560),(540,-21,0,norm(540,-21,0))]+extras
assert all(norm(a,b,c)==N and smooth(N) for a,b,c,N in W)
ps=[3,5,23,4241]
def localvec(a,b,c,N,p):
 r=next(r for r in range(p) if f(r)%p==0 and fp(r)%p)
 R=lift(p,r,32);w2=-3*R*R-28
 A=N*(8*a-4*b*R+c*(R*R+w2-2*R));B=N*(4*b+2*c*(1-R));va,vb=vp(A,p),vp(B,p)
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
C={p:localvec(*W[6],p) for p in ps};print('C',C)
assert C=={3:1,5:3,23:1,4241:1}
rs=[0,1,3];m=4
for j in range(2,100):
 rs=[a for r in rs for a in (r,r+m) if f(a)%(2*m)==0];m*=2
r2=[next(x for x in rs if x%4==r) for r in (0,1,3)]
assert all((x-r)%(m//2)==0 for r in r2 for x in rs if x%4==r%4)
def sc2(q):
 q=Q(q);e=vp(q.numerator,2)-vp(q.denominator,2);assert abs(e)<80
 h=q/Q(2)**e;u=h.numerator*pow(h.denominator,-1,8)%8
 return e%2|((u%4==3)<<1)|((u in (3,5))<<2)
def vec2(a,b,c,N):return sum(sc2(N*Q(2*a+2*b*x+c*(x*x+x),2))<<(3*j) for j,x in enumerate(r2))
dM=Q(-8*3*4*F,7**3*25);dL=Q(-6*7*25)
rootsM=[dM*Q(2*x,5) for x in r2];rootsL=[dL*(42*x*x+1080*x+196) for x in r2]
coeffM=(4*Q(7,25)*dM**2,-8*Q(24,25)*dM**3)
coeffL=(12*7*F*dL**2,-16*F**2*dL**3)
def torsion2(roots):
 rows=[]
 for j,r in enumerate(roots):
  der=prod(r-s for i,s in enumerate(roots) if i!=j)
  rows.append(sum(sc2(der if i==j else r-s)<<(3*i) for i,s in enumerate(roots)))
 assert rank(rows)==2
 return rows
def local2(roots,coeff):
 rows=torsion2(roots);a,b=coeff
 for x in range(-5000,5001):
  y2=x**3+a*x+b
  if y2==0 or sc2(y2)!=0:continue
  row=sum(sc2(x-s)<<(3*i) for i,s in enumerate(roots))
  if rank(rows+[row])==3:
   print('2-adic point x',x,'row',row,'torsion',rows);return span(rows+[row])
 raise ValueError('no point')
M2=local2(rootsM,coeffM);L2=local2(rootsL,coeffL)
def torsion7(roots,d):
 e=vp(d.numerator,7)-vp(d.denominator,7);h=d/Q(7)**e;h=h.numerator*pow(h.denominator,-1,7)%7
 rows=[]
 for i,r in enumerate(roots):
  der=1;vb=ub=0
  for j,s in enumerate(roots):
   if i!=j:vb|=1<<j;ub|=(pow(h*(r-s)%7,3,7)==6)<<j;der=der*(r-s)%7
  ub|=(pow(der,3,7)==6)<<i;rows.append(vb|(ub<<3))
 return span(rows)
M7=torsion7([2*x*pow(5,-1,7)%7 for x in (1,2,4)],dM);L7=torsion7([(42*x*x+1080*x+196)%7 for x in (1,2,4)],dL)
print('local2',sorted(M2),sorted(L2),'local7',sorted(M7),sorted(L7))
Vs=[(vec2(*w),vec7(*w),*[localvec(*w,p) for p in ps]) for w in W]
print('vectors',Vs)
assert Vs==[(427,0,2,0,0,0),(108,40,0,0,1,0),(455,48,0,3,0,2),(166,0,2,1,2,2),(504,24,0,1,2,2),(418,0,3,1,1,0),(418,0,1,3,1,1),(83,3,0,0,0,0),(130,5,0,1,0,2)]
sols={}
for name,Q2,Q7 in [('M',M2,M7),('L',L2,L7)]:
 sol=[]
 for mask in range(512):
  V=[0]*6
  for i,row in enumerate(Vs):
   if mask>>i&1:V=[x^y for x,y in zip(V,row)]
  if V[0] in Q2 and V[1] in Q7 and all(x in (0,C[p]) for x,p in zip(V[2:],ps)):sol.append(mask)
 print(name,'solutions',sol,'dimension',(len(sol)).bit_length()-1)
 assert 64 in sol
 sols[name]=sol
assert sols=={"M":[0,64,155,219,295,359,444,508],"L":[0,64,293,357]}
assert set(sols["M"])&set(sols["L"])=={0,64}
print("PASS")
