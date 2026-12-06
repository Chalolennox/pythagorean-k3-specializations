#!/usr/bin/env python3
"""Exact exceptional-place correction for the specialized quadratic genus formula.
Python 3 / SymPy 1.14.0. No factoring F_n, no class group calculation.
Usage: python genus_local_correction.py [max_index]
"""
import sys, math
from itertools import product
from fractions import Fraction as Q
from sympy import Matrix, Poly, symbols
from sympy.polys.numberfields import round_two, prime_decomp
from sympy.matrices.normalforms import hermite_normal_form
x=symbols('x'); f=Poly(x**6-30*x**4-24*x*x-1,x)
Z,disc=round_two(f); B=Z.QQ_matrix.to_Matrix(); Bi=B.inv()
assert disc==24681024 and f.is_irreducible
zero=(0,)*6; one=tuple(map(int,Bi*Matrix([1,0,0,0,0,0])))
T=[]
for i in range(6):
 row=[]
 for j in range(6):
  a=Poly(sum(B[k,i]*x**k for k in range(6)),x)
  b=Poly(sum(B[k,j]*x**k for k in range(6)),x)
  c=(a*b).rem(f); w=Bi*Matrix([c.nth(k) for k in range(6)])
  assert all(z.q==1 for z in w); row.append(tuple(map(int,w)))
 T.append(row)
def mul(a,b):
 c=[0]*6
 for i,u in enumerate(a):
  if u:
   for j,v in enumerate(b):
    if v:
     for k,w in enumerate(T[i][j]): c[k]+=u*v*w
 return tuple(c)
def powv(a,k):
 b=one
 for _ in range(k): b=mul(a,b)
 return b
def red(v,A):
 v=list(v)
 for j in range(5,-1,-1):
  t=v[j]//A[j][j]
  for i in range(j+1):v[i]-=t*A[i][j]
 return tuple(v)
class Local:
 def __init__(self,q):
  self.q=q; self.hs={}; self.cache={}; self.k=1 if q.p!=2 else 2*q.e+1
  A=self.H(1)
  self.pi=next(tuple(A[i][j] for i in range(6)) for j in range(6) if red(tuple(A[i][j] for i in range(6)),self.H(2))!=zero)
  A=self.H(self.k)
  self.sq={red(mul(b,b),A) for b in product(*(range(A[i][i]) for i in range(6))) if red(b,self.H(1))!=zero}
 def H(self,k):
  if k not in self.hs:
   q=self.q; A=Bi*(q.as_submodule() if k==1 else q**k).QQ_matrix.to_Matrix()
   assert all(z.q==1 for z in A)
   H=tuple(tuple(map(int,row)) for row in hermite_normal_form(Matrix(A.rows,A.cols,list(map(int,A)))).tolist())
   assert math.prod(H[i][i] for i in range(6))==int(q.p)**(q.f*k)
   self.hs[k]=H
  return self.hs[k]
 def square(self,a):
  assert a!=zero
  v=0
  while red(a,self.H(v+1))==zero:v+=1
  if v%2:return False
  if v not in self.cache:
   pv=powv(self.pi,v); self.cache[v]={red(mul(pv,b),self.H(v+self.k)) for b in self.sq}
  return red(a,self.H(v+self.k)) in self.cache[v]
def integral(a):
 c=Bi*Matrix(a);assert all(z.q==1 for z in c);return tuple(map(int,c))
gamma=integral([0,2,0,-2,0,0]); loc=[Local(q) for p in (2,3,23) for q in prime_decomp(p,f,ZK=Z,dK=disc)]
gs=[q.square(gamma) for q in loc]; assert len(loc)==7
print('local gamma split flags',[(str(q.q),g) for q,g in zip(loc,gs)])
# For p=2,3, b_n has the class of A+B*(theta-1) with A,B
# coprime integer squares. At every prime above 2,3 it is a unit.
# p^ceil(k/e) gives congruence modulo q^k, sufficient for unit classes.
for q,g in zip(loc,gs):
 p=int(q.q.p)
 if p not in (2,3):continue
 mod=p**math.ceil(q.k/q.q.e)
 residues=sorted({a*a%mod for a in range(mod)})
 kept=[]; bad=[]
 for A,V in product(residues,repeat=2):
  if A%p==V%p==0:continue
  a=integral([A-V,V,0,0,0,0])
  if red(a,q.H(1))==zero:continue
  kept.append((A,V))
  b=q.square(a);c=q.square(mul(a,gamma))
  delta=(2*int(not b) if g else int(not(b or c)))-int(not b)
  if delta:bad.append((A,V,delta))
 print('universal local test',str(q.q),'mod',mod,'unit square pairs',kept,'nonzero corrections',bad)
 assert not bad

def add(A,P):
 if A is None:return P
 x,y=A;u,v=P;s=(3*x*x-4*x+2)/(2*y) if A==P else (v-y)/(u-x)
 w=s*s+2-x-u;return w,s*(x-w)-y
P=(Q(1),Q(1));R=None
# Direct mod-23 orbit, independent of rational recurrence.
p=23
leg=lambda a: 0 if a%p==0 else (1 if pow(a%p,11,p)==1 else -1)
assert leg(2*(-5)*(1-25))==-1 and leg(2*5*(1-25))==1
assert leg(-9)==-1
assert (6*(-5)**5-120*(-5)**3-48*(-5))%23==9 and leg(-pow(9,-1,23))==-1
R23=None; tt=[]
for n in range(1,11):
 if R23 is None:R23=(1,1)
 else:
  a,b=R23
  if a==1 and (b+1)%23==0:R23=None
  else:
   s=((3*a*a-4*a+2)*pow(2*b,-1,23) if a==1 else (1-b)*pow(1-a,-1,23))%23
   w=(s*s+1-a)%23;R23=(w,(s*(a-w)-b)%23)
 tt.append(None if R23 is None else (1-R23[0])%23)
assert tt==[0,18,16,22,1,22,16,18,0,None]
assert gs==[False,False,False,False,False,True,True]
for i,t0 in enumerate(tt,1):
 if t0 is None or t0==18:continue
 d=int(leg(5-t0)==-1)+int(leg(t0*t0+9)==-1)-int(leg(-5-t0)==-1)
 assert d==int(i in (1,9))
assert int(leg(5-18)==-1)+int(leg(18*18+9)==-1)==2
print('PASS exact 23-adic correction table',tt)
print('n,delta_a2,delta_a3,delta_a23,delta_real,aK,aM,delta_total')
for n in range(1,int(sys.argv[1] if len(sys.argv)>1 else 40)+1):
 R=add(R,P); t=1-R[0];u,v=t.numerator,t.denominator
 assert math.isqrt(v)**2==v
 F=u**6-30*u**4*v**2-24*u*u*v**4-v**6; assert F and math.gcd(F,6)==1
 a=integral([-u,v,0,0,0,0]); ag=mul(a,gamma)
 ak=am=0; ds={2:0,3:0,23:0}
 for q,g in zip(loc,gs):
  b=q.square(a); c=q.square(ag)
  k=int(not b); m=2*k if g else int(not(b or c))
  ak+=k;am+=m;ds[int(q.q.p)]+=m-k
 # At positive theta b_n>0, at negative theta b_n<0 iff F<0 (t<=1).
 real=int(F<0);ak+=real;am+=2*real
 assert am-ak==sum(ds.values())+real
 e=0; F0=F
 while F0%23==0:F0//=23;e+=1
 if n%10 in (2,8):
  assert e>=1
  predicted=2-int(e%2==0 and leg(F0)==1)
 else:
  assert e==0
  predicted=int(n%10 in (1,9))
 assert ds=={2:0,3:0,23:predicted}
 print(n,ds[2],ds[3],ds[23],real,ak,am,am-ak,sep=',',flush=True)
print('PASS exact local correction; no computation of varying class ranks or unit norm indices')
