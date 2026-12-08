from sympy import *
from sympy.polys.numberfields import round_two,prime_decomp
from itertools import product
import ast, math, csv, sys
from pathlib import Path
from fractions import Fraction
x=symbols('x'); f=Poly(x**6-30*x**4-24*x*x-1,x); Z,disc=round_two(f); B=Z.QQ_matrix.to_Matrix(); Bi=B.inv();
# Standalone certificate; Python 3 + SymPy. No external data.
assert f.is_irreducible and disc==24681024
assert f.count_roots(-oo,oo)==2
# Rational upper bound for Minkowski constant, pi>3.14159
assert (Rational(720,6**6)*(4/Rational(314159,100000))**2)**2*disc<125**2
def cmul(a,b):
 c=[0]*5
 for i in range(3):
  for j in range(3):c[i+j]+=a[i]*b[j]
 for i in (4,3):
  q=c[i];c[i-3]+=q;c[i-2]+=24*q;c[i-1]+=30*q
 return c[:3]
def shift(a):return [a[2],a[0]+24*a[2],a[1]+30*a[2]]
def norm(v):
 a,b,c,d,e,f=v;A=[9*a+6*c+7*e,3*c+e,e];B=[9*b+6*d+7*f,3*d+f,f];u=cmul(A,A);w=shift(cmul(B,B));a,b,c=[i-j for i,j in zip(u,w)];d,e,f=shift([a,b,c]);g,h,i=shift([d,e,f]);N=a*(e*i-f*h)-d*(b*i-c*h)+g*(b*f-c*e);assert N%9**6==0;return N//9**6

witnesses={5: ((0, 1, -1, 0, 0, 0), 38), 1: ((0, 1, -1, 0, 1, 0), 483), 0: ((0, 1, 1, 0, -1, 0), 483), 4: ((0, 1, 1, 0, 0, 0), 38), 9: ((1, -1, 1, 0, 0, 0), 852), 8: ((1, 1, 1, 0, 0, 0), 852), 16: ((0, 0, 1, -2, 1, 0), 824), 17: ((0, 0, 1, 2, 1, 0), 824), 10: ((0, 0, 2, -2, -1, 0), 1328), 11: ((0, 0, 2, -1, -1, 0), 166), 14: ((0, 0, 2, 1, -1, 0), 166), 15: ((0, 0, 2, 2, -1, 0), 1328), 12: ((0, 1, -2, -2, 2, 0), 747), 19: ((0, 1, -2, -1, 1, 0), 339), 2: ((0, 1, -2, 0, 0, 0), 1127), 13: ((0, 1, 2, -2, -2, 0), 747), 18: ((0, 1, 2, -1, -1, 0), 339), 3: ((0, 1, 2, 0, 0, 0), 1127), 6: ((0, 2, -2, -2, 1, -1), 18048), 7: ((0, 2, -2, 1, 1, 0), 6486)}
P=[q for p in primerange(2,125) if p not in (2,3,23) for q in prime_decomp(p,f,ZK=Z,dK=disc) if p**q.f<=124]
assert len(P)==len(witnesses)==20
def strip(N):
 N=abs(N)
 for p in (2,3,23):
  while N%p==0:N//=p
 return N
for j,q in enumerate(P):
 v,N=witnesses[j];assert abs(norm(v))==N and strip(N)==q.p**q.f
 a=q.as_submodule().QQ_matrix.to_Matrix().inv()*B*Matrix(v)
 assert all(z.q==1 for z in a)
 print('class witness',q,v,N)
print('PASS S-class group trivial by Minkowski')
units=[(-1, 0, 0, 0, 0, 0), (0, 0, 0, 0, 0, 1), (0, 0, 0, 0, 1, -1), (0, 0, 0, 0, 1, 0), (0, 0, 0, 0, 1, 1), (0, 0, 0, 1, 0, 0), (0, 1, -1, -1, 0, -1), (0, 1, -1, -1, 1, 0), (0, 1, 0, -1, 0, 2), (0, 1, 0, 2, 0, 1), (1, -2, 1, 0, 0, 0)]
assert sum(len(prime_decomp(p,f,ZK=Z,dK=disc)) for p in (2,3,23))==7
assert all(strip(norm(v))==1 for v in units)

def coords(v):return list(B*Matrix(v))
def poly(v):return sum(a*x**i for i,a in enumerate(coords(v)))
# independence from auxiliary degree-one prime residues, plus sign not required
vs=[coords(v) for v in units]; masks=[0]*len(units); k=0
for p in primerange(5,1000):
 if p==23:continue
 for t in range(p):
  if (t**6-30*t**4-24*t*t-1)%p:continue
  for j,a in enumerate(vs):
   u=sum(int(c.p)*pow(int(c.q),-1,p)*pow(t,i,p) for i,c in enumerate(a))%p;assert u
   masks[j]|=(pow(u,(p-1)//2,p)==p-1)<<k
  k+=1
basis=[]; piv={}
for v,m in zip(units,masks):
 z=m
 while z and z.bit_length() in piv:z^=piv[z.bit_length()]
 if z:piv[z.bit_length()]=z;basis.append(v)
print('basis rank',len(basis),basis,flush=True);assert len(basis)==11
# multiplication in integral basis
T=[]
for i in range(6):
 row=[]
 for j in range(6):
  a=Poly(sum(B[k,i]*x**k for k in range(6)),x); b=Poly(sum(B[k,j]*x**k for k in range(6)),x); c=(a*b).rem(f);v=Bi*Matrix([c.nth(k) for k in range(6)]);assert all(z.q==1 for z in v);row.append(tuple(map(int,v)))
 T.append(row)
zero=(0,)*6;one=(1,0,0,0,0,0)
def mul(a,b):
 c=[0]*6
 for i,u in enumerate(a):
  if u:
   for j,v in enumerate(b):
    if v:
     for k,w in enumerate(T[i][j]):c[k]+=u*v*w
 return tuple(c)
def sub(a,b):return tuple(u-v for u,v in zip(a,b))
def powv(a,k):
 b=one
 for _ in range(k):b=mul(a,b)
 return b
from sympy.matrices.normalforms import hermite_normal_form
def hnf(q,k):
 if k==0:return tuple(tuple(int(i==j) for j in range(6)) for i in range(6))
 A=Bi*(q.as_submodule() if k==1 else q**k).QQ_matrix.to_Matrix();assert all(z.q==1 for z in A);out=tuple(tuple(map(int,row)) for row in hermite_normal_form(Matrix(A.rows,A.cols,list(map(int,A)))).tolist());assert math.prod(out[i][i] for i in range(6))==int(q.p)**(q.f*k);return out
def red(v,A):
 v=list(v)
 for j in range(5,-1,-1):
  t=v[j]//A[j][j]
  for i in range(j+1):v[i]-=t*A[i][j]
 return tuple(v)
gamma=tuple(map(int,Bi*Matrix([0,2,0,-2,0,0])));print('gamma',gamma)
# exact S-principal generator search for good degree-one primes
def lll_exact(rows):
 def gs():
  n=len(rows); star=[];mu=[[Fraction(0)]*n for _ in rows]; norms=[]
  for i,a in enumerate(rows):
   v=list(map(Fraction,a))
   for j,b in enumerate(star):
    mu[i][j]=sum(x*y for x,y in zip(a,b))/norms[j]
    v=[x-mu[i][j]*y for x,y in zip(v,b)]
   star.append(v);norms.append(sum(x*x for x in v))
  return mu,norms
 k=1
 while k<len(rows):
  mu,norms=gs()
  for j in range(k-1,-1,-1):
   q=round(mu[k][j])
   if q:
    rows[k]=[a-q*b for a,b in zip(rows[k],rows[j])];mu,norms=gs()
  if norms[k]>=(Fraction(3,4)-mu[k][k-1]**2)*norms[k-1]:k+=1
  else:rows[k],rows[k-1]=rows[k-1],rows[k];k=max(1,k-1)
 return rows
def prime_gen(p,t):
 vals=[sum(int(c.p)*pow(int(c.q),-1,p)*pow(t,j,p) for j,c in enumerate(B[:,i]))%p for i in range(6)]
 assert vals[0]==1
 A=eye(6); A[0,0]=p
 for i in range(1,6): A[i,0]=-vals[i]
 rows=lll_exact([list(map(int,A.row(i))) for i in range(6)])
 for rad in (1,2,3,4):
  for c in product(range(-rad,rad+1),repeat=6):
   if max(map(abs,c))!=rad or next((a for a in c if a),0)<0:continue
   v=tuple(sum(c[j]*rows[j][i] for j in range(6)) for i in range(6))
   N=norm(v)
   if N and strip(N)==p:
    assert sum(a*b for a,b in zip(v,vals))%p==0
    assert int(Matrix.hstack(*(Matrix(mul(v,tuple(int(i==j) for i in range(6)))) for j in range(6))).det(method='domain-ge'))==N
    return v
 raise RuntimeError(('no generator',p))
class Local:
 def __init__(self,q):
  self.q=q;self.hs={};self.cache={};self.k=1 if q.p!=2 else 2*q.e+1
  A=self.H(1);self.pi=next(tuple(A[i][j] for i in range(6)) for j in range(6) if red(tuple(A[i][j] for i in range(6)),self.H(2))!=zero)
  A=self.H(self.k);self.sq={red(mul(b,b),A) for b in product(*(range(A[i][i]) for i in range(6))) if red(b,self.H(1))!=zero}
 def H(self,k):
  if k not in self.hs:self.hs[k]=hnf(self.q,k)
  return self.hs[k]
 def square(self,a):
  assert a!=zero;v=0
  while red(a,self.H(v+1))==zero:v+=1
  if v%2:return False
  if v not in self.cache:
   pv=powv(self.pi,v);self.cache[v]={red(mul(pv,b),self.H(v+self.k)) for b in self.sq}
  return red(a,self.H(v+self.k)) in self.cache[v]
loc=[Local(q) for p in (2,3,23) for q in prime_decomp(p,f,ZK=Z,dK=disc)]
intervals=[f.refine_root(Rational(-555,100),Rational(-554,100),eps=Rational(1,10**100)),f.refine_root(Rational(554,100),Rational(555,100),eps=Rational(1,10**100))]
def positive(a,iv):
 lo,hi=iv;cs=coords(a);l=h=cs[-1]
 for c in cs[-2::-1]:
  t=[l*lo,l*hi,h*lo,h*hi];l=min(t)+c;h=max(t)+c
 assert l>0 or h<0
 return l>0
# restrict a basis to the kernel of a local squareclass map
# reps are products of independent image directions
def restrict(bs,zero_test):
 reps=[one];out=[]
 for a in bs:
  for b in reps:
   c=mul(a,b)
   if zero_test(c):out.append(c);break
  else:reps += [mul(a,b) for b in reps]
 return out
fac={0:[[],[23,4241],[307,7743563],[4372373,146767982243],[2851,12281,2694341003516553346451],[631,6907,69736487,42860533277935211047396357],[2479847,6272027,346414885467478394713,1504836637469463028067],[23,541,55102940955616303821050453,1962865819290420917439766320759157138315321],[599,27269502419,505725298418800171,941088050120417071,949422469729513196700385704989772978754361]],1:[[],[823],[23,83,2060749],[1379423,5982317269],[32079199,21478240030528002427],[163,307191923,10786212765010455097276823633],[23,62653,238858259,138886167672809043791,210834378622780780591],[181,8456963754372181,1143775645981565351,47753800121867236572402232971235631],[83,412824010409,472497673951447,100417459941548449040182946403104515552059185634197047726873909]]}
# Independent Hilbert-symbol calculation: construct the local norm subgroup
# from explicit norm values.  Local class field theory gives its exact size.
# Equality is tested by square-class arithmetic, never by the genus formula.
def neg(a):return tuple(-x for x in a)
def norm_reps(q,b):
 if q.square(b):return None
 goal=2**(q.q.e*q.q.f+1) if q.q.p==2 else 2
 reps=[one]
 def include(a):
  assert a!=zero
  if not any(q.square(mul(a,r)) for r in reps):
   reps.extend([mul(a,r) for r in reps])
  assert len(reps)<=goal
 include(neg(b))
 for k in range(1, q.k+3):
  if len(reps)==goal:break
  A=q.H(k)
  for t in product(*(range(A[i][i]) for i in range(6))):
   tt=mul(t,t)
   for a in (sub(one,mul(b,tt)),sub(tt,b)):
    if a!=zero:include(a)
    if len(reps)==goal:return reps
  if len(reps)==goal:break
 assert len(reps)==goal,('norm subgroup incomplete',q.q,len(reps),goal)
 return reps

def rank_bits(rows):
 piv={}
 for x in rows:
  while x and x.bit_length() in piv:x^=piv[x.bit_length()]
  if x:piv[x.bit_length()]=x
 return len(piv)

def norm_index_K(b,good,t):
 rows=[]
 for q in loc:
  rs=norm_reps(q,b)
  rows.append(sum((rs is not None and not any(q.square(mul(a,r)) for r in rs))<<j for j,a in enumerate(basis)))
 for iv in intervals:
  if not positive(b,iv):rows.append(sum((not positive(a,iv))<<j for j,a in enumerate(basis)))
 for p in good:
  r=t.numerator*pow(t.denominator,-1,p)%p
  vals=[sum(int(c.p)*pow(int(c.q),-1,p)*pow(r,i,p) for i,c in enumerate(coords(a)))%p for a in basis]
  assert all(vals)
  rows.append(sum((pow(a,(p-1)//2,p)==p-1)<<j for j,a in enumerate(vals)))
 return rank_bits(rows),rows

from sympy import isprime
from math import prod
P=(Fraction(1),Fraction(1));R=None
def add(A,P):
 if A is None:return P
 x,y=A;u,v=P;s=(3*x*x-4*x+2)/(2*y) if A==P else (v-y)/(u-x)
 w=s*s+2-x-u;return w,s*(x-w)-y
# Local splitting at ramified good primes, using simple-root Hensel lifting.
def unit_residue(a,p,t0):
 cs=coords(a); mod=p; root=t0; e=0
 while True:
  value=sum(int(c.p)*pow(int(c.q),-1,mod)*pow(root,i,mod) for i,c in enumerate(cs))%mod
  if value:
   assert value%p**e==0
   return e,value//p**e%p
  ff=root**6-30*root**4-24*root**2-1
  df=6*root**5-120*root**3-48*root
  assert ff%mod==0 and df%p!=0
  root+=mod*((-ff//mod)*pow(df,-1,p)%p);mod*=p;e+=1
# Additional archived complete factorizations, from main:data/factorizations.json.
more={(1,10):[1009,3580555487435623,22085981153898979,928615468896957507550954470402067379,514182363436225319787643322205506400496631],(1,11):[491,37157059,181611589,3389375653,17257011513996899591,3508570895328349628798327471834055168176634467861009858298270589846759855273072797046367],(0,12):[23,83,18397,7851197,172604961553,3022285517285783321,63444875642234219830688037601870240082732857828883494817671516344727361247789078750329402859044190800003740275757566803]}
R=None
for n in range(1,12): R=add(R,P)
t=1-2/R[0];u,v=t.numerator,t.denominator;good=more[1,11];b=tuple(map(int,Bi*Matrix([-u,v,0,0,0,0])))
assert strip(norm(b))==prod(good) and all(isprime(p) for p in good)
orig=basis[:]+[prime_gen(p,u*pow(v,-1,p)%p) for p in good]
bs=[(a,1<<i) for i,a in enumerate(orig)]
def restr(bs,zero_test):
 reps=[(one,0)];out=[]
 for a,mask in bs:
  for b,m in reps:
   c=mul(a,b)
   if zero_test(c):out.append((c,mask^m));break
  else:reps += [(mul(a,b),mask^m) for b,m in reps]
 return out
for iv in intervals:
 if positive(b,iv):bs=restr(bs,lambda a:positive(a,iv))
for q in loc:bs=restr(bs,lambda a:q.square(a) or q.square(mul(a,b)))
assert len(bs)==3
print('t=',t,'b=',poly(b), 'norm b=',norm(b))
def evalbits(a):
 out=[]
 for p in good:
  t0=u*pow(v,-1,p)%p;ea,ua=unit_residue(a,p,t0);eb,ub=unit_residue(b,p,t0);assert eb==1
  bit=pow(ua*pow(ub,-(ea%2),p)%p,(p-1)//2,p)==p-1
  spl=pow(2*t0*(1-t0*t0)%p,(p-1)//2,p)==1
  out.append((p,ea,bit,spl))
 return out
candidates=[]
for choice in range(1,8):
 mask=0
 for j,(_,m) in enumerate(bs):
  if choice>>j&1:mask^=m
 a=one
 for j,c in enumerate(orig):
  if mask>>j&1:a=mul(a,c)
 bits=evalbits(a)
 if any(bit and spl for _,_,bit,spl in bits) or not any(bit for _,_,bit,_ in bits):continue
 candidates.append((max(abs(c) for c in coords(a)),mask,a,bits))
assert len(candidates)==2
_,mask,a,bits=min(candidates)
assert all(q.square(a) or q.square(mul(a,b)) for q in loc)
assert all(positive(a,iv) for iv in intervals if positive(b,iv))
print('TARGET mask',mask,'a',poly(a),'norm',norm(a),'bits',bits,flush=True)
print('PASS conditional on large-prime primality')
