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


# Forced norm directions on the two elliptic cosets.
def elt(cs):
 return tuple(map(int,Bi*Matrix(cs+[0]*(6-len(cs)))))
a=elt([1,-1]); d=elt([1,-1,1,-1]); two=elt([2]); th=elt([0,1]); at=mul(a,two); bt=neg(a)
assert all(strip(norm(v))==1 for v in (a,d,two,gamma))
# Three classes remain independent in M by the fourth gamma column.
ws=[(7,3),(7,4),(19,2),(19,17)]; rows=[]
for p,t in ws:
 assert isprime(p) and (t**6-30*t**4-24*t*t-1)%p==0
 vals=[sum(int(c.p)*pow(int(c.q),-1,p)*pow(t,j,p) for j,c in enumerate(coords(v)))%p for v in (a,d,gamma,two)]
 assert all(vals); rows.append(sum((pow(v,(p-1)//2,p)==p-1)<<j for j,v in enumerate(vals)))
assert rank_bits(rows)==4
print('independence rows (a,delta,gamma,2)',rows)
def hilbcol(eta,b):
 out=[]
 for q in loc:
  rs=norm_reps(q,b)
  out.append(int(rs is not None and not any(q.square(mul(eta,r)) for r in rs)))
 for iv in intervals: out.append(int(not positive(b,iv) and not positive(eta,iv)))
 return out
# Both real places have delta and a same sign; gamma negative only at +theta.
split=[q.square(gamma) for q in loc]+[positive(gamma,iv) for iv in intervals]
print('split flags',split)
print('local rows', [str(q.q) for q in loc]+['real negative theta','real positive theta'])
C=hilbcol(d,th); D=hilbcol(d,bt); E=hilbcol(at,two)
print('delta,P',C,'delta,T',D,'2a,2',E)
assert C==[0]*9 and D==E==[1,0,1,0,0,0,0,0,0]
assert split==[False,False,False,False,False,True,True,True,False]
print('branch parity fixed-column-rank K M upperK upperM')
for branch in (0,1):
 for n in (0,1):
  c=[(n*x+branch*y)%2 for x,y in zip(C,D)]; e=E if branch else [0]*9
  rk=rank_bits([x+2*y for x,y in zip(c,e)]); rm=rank_bits([x+2*y for x,y,k in zip(c,e,split) if k])
  print(branch,n,rk,rm,9+rk,14+rm)
print('PASS fixed norm-direction bounds')
# Witness for saturation on the translated branch at n=7.
def add(A,P):
 if A is None:return P
 x,y=A;u,v=P;s=(3*x*x-4*x+2)/(2*y) if A==P else (v-y)/(u-x)
 w=s*s+2-x-u;return w,s*(x-w)-y
P=(Fraction(1),Fraction(1));R=None
for n in range(1,8):R=add(R,P)
t=1-2/R[0];assert t==Fraction(1351283519,1591132321)
u,v=t.numerator,t.denominator;assert math.isqrt(v)**2==v
F=u**6-30*u**4*v*v-24*u*u*v**4-v**6
N=abs(F)
for p in (2,3):
 while N%p==0:N//=p
from math import prod
ps=fac[1][6];assert prod(ps)==N and len(ps)==len(set(ps)) and all(isprime(p) for p in ps)
# The >64-bit factors were rigorously proved prime in the owner's Magma V4 run.
good=[p for p in ps if p!=23];assert len(good)==4
b=elt([-u,v]);assert all(not q.square(b) for q in loc)
assert F<0 and not positive(b,intervals[0]) and positive(b,intervals[1])
uk,rows=norm_index_K(b,good,t)
assert len(rows)==12 and uk==10
finite=rows[:7]+rows[8:];real=rows[7]
assert rank_bits(finite)==10 and real!=0
from functools import reduce
from operator import xor
assert reduce(xor,finite,0)==real
print('seed t',t,'good primes',good)
print('finite Hilbert rows',finite,'rank',rank_bits(finite))
print('real Hilbert row',real,'finite XOR',reduce(xor,finite,0))
print('PASS saturation witness (primality of large factors uses archived Magma certificate)')

# Invariant-character descent defect at translated saturation seed.
eta=mul(at,d)
assert strip(norm(eta))==1
extra=[int(not s and not q.square(mul(b,gamma))) for s,q in zip(split,loc)] + [int(bool(not s and positive(b,iv))) for s,iv in zip(split[7:],intervals)]
col=hilbcol(eta,gamma)
assert all(not x or y for x,y in zip(col,extra))
assert sum(extra)==5 and not any(col)
print('gamma extra dimensions',extra,'sum',sum(extra))
print('gamma Hilbert column on surviving K-unit direction',col)
print('invariant descent defect',sum(extra)-int(any(col))-1)
# Full 18-row involution audit. All good support valuations are one.
rB={0:[1,1,1,0,2,1,1,1,3],1:[2,0,3,2,1,2,5,3,3]}
rA={0:[0]*9,1:[0,0,0,0,0,0,1,1,0]}
uK={0:[4,6,4,5,8,7,6,7,8],1:[6,4,8,6,4,7,10,7,9]}
_,grows=norm_index_K(gamma,[],Fraction(0))
Q=None
print('branch,n,eligible,a_sp,u_sp,Y_dim,obstruction_bound,obstruction_rank,N_rank')
for n in range(1,10):
 Q=add(Q,P)
 for j in (0,1):
  t=1-(Q[0] if j==0 else 2/Q[0]);u,v=t.numerator,t.denominator
  assert math.isqrt(v)**2==v
  F=u**6-30*u**4*v*v-24*u*u*v**4-v**6
  primes=fac[j][n-1];assert len(primes)==len(set(primes))
  N=abs(F)
  for p in (2,3):
   while N%p==0:N//=p
  assert prod(primes)==N
  good=[p for p in primes if p!=23]
  b=elt([-u,v]);uk,rows=norm_index_K(b,good,t);assert uk==uK[j][n-1]
  if n==1: assert not positive(b,intervals[0]) and positive(gamma,intervals[0])
  extra=[int(not s and not q.square(mul(b,gamma))) for s,q in zip(split,loc)] + [int(bool(not s and positive(b,iv))) for s,iv in zip(split[7:],intervals)]
  g=rank_bits(rows+grows)-uk
  defect=sum(extra)-g-1
  rho=rB[j][n-1]-rA[j][n-1]
  nr=rho-defect
  assert 0<=defect<=5 and nr==0
  # Finite rows, then negative real row if present, then good rows.
  a_sp=sum(int(s and not q.square(b)) for s,q in zip(split,loc))
  real_rows=rows[7:len(rows)-len(good)]
  a_sp+=len(real_rows)
  assert len(real_rows)==int(not positive(b,intervals[0]))
  sp_rows=[row for row,s in zip(rows[:7],split[:7]) if s]+real_rows
  s=0
  for p,row in zip(good,rows[len(rows)-len(good):]):
   rr=u*pow(v,-1,p)%p
   ch=pow(2*rr*(1-rr*rr)%p,(p-1)//2,p)
   assert ch in (1,p-1)
   if ch==1:s+=1;sp_rows.append(row)
  usp=rank_bits(sp_rows);yd=s+a_sp-usp
  cap=11-uk-g;ob=yd-nr
  assert 0<=ob<=cap
  print(f'{j},{n},{s},{a_sp},{usp},{yd},{cap},{ob},{nr}',flush=True)
  if j==0 and n==8:
   seed_finite=rows[:7]+rows[len(rows)-len(good):]
   assert rank_bits(seed_finite+grows)==11
   assert cap==0 and yd==0
   print('SEED n=8 original: finite b rows + fixed gamma rows',rank_bits(seed_finite+grows),'PASS',flush=True)
   print('finite b rows',seed_finite,'gamma rows',grows,flush=True)
print('PASS all 18 norm-lifting comparisons')
