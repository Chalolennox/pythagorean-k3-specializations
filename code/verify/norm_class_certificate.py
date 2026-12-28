from sympy import *
from sympy.polys.numberfields import round_two,prime_decomp
from itertools import product
import ast, math
x=symbols('x'); f=Poly(x**6-30*x**4-24*x*x-1,x); Z,disc=round_two(f); B=Z.QQ_matrix.to_Matrix(); Bi=B.inv();
# Standalone certificate; Python 3 + SymPy. No external data.
assert f.is_irreducible and disc==24681024
assert f.count_roots(-oo,oo)==2
# Rational upper bound for Minkowski constant, pi>3.14159
assert (Rational(720,6**6)*(4/Rational(314159,100000))**2)**2*disc<125**2
def mul(a,b):
 c=[0]*5
 for i in range(3):
  for j in range(3):c[i+j]+=a[i]*b[j]
 for i in (4,3):
  q=c[i];c[i-3]+=q;c[i-2]+=24*q;c[i-1]+=30*q
 return c[:3]
def shift(a):return [a[2],a[0]+24*a[2],a[1]+30*a[2]]
def norm(v):
 a,b,c,d,e,f=v;A=[9*a+6*c+7*e,3*c+e,e];B=[9*b+6*d+7*f,3*d+f,f];u=mul(A,A);w=shift(mul(B,B));a,b,c=[i-j for i,j in zip(u,w)];d,e,f=shift([a,b,c]);g,h,i=shift([d,e,f]);N=a*(e*i-f*h)-d*(b*i-c*h)+g*(b*f-c*e);assert N%9**6==0;return N//9**6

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
# all products; independent class basis means these enumerate exactly V_S
elts=[one]
for v in basis:elts += [mul(a,v) for a in elts]
# restrict real positive at theta negative (gamma positive there); certified by rational isolating interval via sympy count or interval polynomial
lo,hi=Rational(-555,100),Rational(-554,100)
assert f.count_roots(lo,hi)==1
# sign via refined root interval and interval evaluation
lo,hi=f.refine_root(lo,hi,eps=Rational(1,10**30))
def sgn_real(a):
 cs=coords(a);l=h=cs[-1]
 for c in cs[-2::-1]:
  t=[l*lo,l*hi,h*lo,h*hi];l=min(t)+c;h=max(t)+c
 assert l>0 or h<0
 return l>0
live=[i for i,a in enumerate(elts) if sgn_real(a)];print('real survivors',len(live),flush=True)
# Test local square a or a*gamma. For integral a at q, use a congruent pi^v b^2 mod q^(v+k), v even;
# k=1 odd p, k=2e+1 dyadic. Enumerate square residues b mod q^k.
for p in (3,23,2):
 for q in prime_decomp(p,f,ZK=Z,dK=disc):
  hs={};
  def H(k):
   if k not in hs:hs[k]=hnf(q,k)
   return hs[k]
  # choose integral uniformizer from q lattice columns
  Q=H(1);pi=next(tuple(Q[i][j] for i in range(6)) for j in range(6) if red(tuple(Q[i][j] for i in range(6)),H(2))!=zero)
  k=1 if p!=2 else 2*q.e+1;A=H(k);rs=list(product(*(range(A[i][i]) for i in range(6))));sq={red(mul(b,b),A) for b in rs if red(b,H(1))!=zero};cache={}
  def square(a):
   v=0
   while red(a,H(v+1))==zero:v+=1
   if v%2:return False
   if v not in cache:
    pv=powv(pi,v);cache[v]={red(mul(pv,b),H(v+k)) for b in sq}
   return red(a,H(v+k)) in cache[v]
  live=[i for i in live if square(elts[i]) or square(mul(elts[i],gamma))];print('local',q,'e/f',q.e,q.f,'ring',len(rs),'squares',len(sq),'survivors',len(live),flush=True)
print('final masks',live,flush=True)
for i in live:print(i,poly(elts[i]))
assert live==[0,41]
assert sgn_real(gamma)
# The radical is negative at the positive real embedding, hence nonsquare.
assert f.count_roots(Rational(554,100),Rational(555,100))==1
# gamma class automatically present, nontrivial at other real place
print('PASS C=0')
