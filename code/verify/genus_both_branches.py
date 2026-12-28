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

from pathlib import Path
import csv
fac={0:[[],[23,4241],[307,7743563],[4372373,146767982243],[2851,12281,2694341003516553346451],[631,6907,69736487,42860533277935211047396357],[2479847,6272027,346414885467478394713,1504836637469463028067],[23,541,55102940955616303821050453,1962865819290420917439766320759157138315321],[599,27269502419,505725298418800171,941088050120417071,949422469729513196700385704989772978754361]],1:[[],[823],[23,83,2060749],[1379423,5982317269],[32079199,21478240030528002427],[163,307191923,10786212765010455097276823633],[23,62653,238858259,138886167672809043791,210834378622780780591],[181,8456963754372181,1143775645981565351,47753800121867236572402232971235631],[83,412824010409,472497673951447,100417459941548449040182946403104515552059185634197047726873909]]}
from sympy import isprime
from math import prod

def add(A,P):
 if A is None:return P
 x,y=A;u,v=P;s=(3*x*x-4*x+2)/(2*y) if A==P else (v-y)/(u-x)
 w=s*s+2-x-u;return w,s*(x-w)-y
P=(Q(1),Q(1));R=None
with open(Path(__file__).with_name('genus_both.csv'),'w') as fh:
 wr=csv.writer(fh);head=['branch','n','t','F','f','tauK','tauM','aK','aM','d2','d3','d23','dinf','c_even','H_K','H_M','rho_plus_delta_u','W','primality'];wr.writerow(head);print(','.join(head))
 for n in range(1,10):
  R=add(R,P)
  for branch in (0,1):
   t=1-(R[0] if branch==0 else 2/R[0]);u,v=t.numerator,t.denominator
   assert math.isqrt(v)**2==v
   F=u**6-30*u**4*v**2-24*u*u*v**4-v**6
   N=abs(F)
   for p in (2,3):
    while N%p==0:N//=p
   ps=fac[branch][n-1];assert prod(ps)==N and all(isprime(p) for p in ps) and len(ps)==len(set(ps))
   ell=lambda p: 1 if pow((2*u*v*(v*v-u*u))%p,(p-1)//2,p)==1 else -1
   if 23 in ps:assert ell(23)==-1
   good=[p for p in ps if p!=23]; tauK=len(good);tauM=tauK+sum(ell(p)==1 for p in good)
   a=integral([-u,v,0,0,0,0]);ag=mul(a,gamma);ak=am=0;ds={2:0,3:0,23:0}
   for q,g in zip(loc,gs):
    b=q.square(a);c=q.square(ag);k=int(not b);m=2*k if g else int(not(b or c));ak+=k;am+=m;ds[int(q.q.p)]+=m-k
   real=int(F<0);ak+=real;am+=2*real
   fsign=1 if branch==0 or n%18 in (4,6,7,8,10,11,12,14,0) else -1
   HK=tauK+ak-1;HM=tauM+am-1;W=fsign*(-1)**(HM-HK-(am-ak));assert W==fsign*(-1)**(tauM-tauK)
   assert any([tauK,ak]) # nonsquare witness
   row=['nP+T' if branch else 'nP',n,str(t),F,fsign,tauK,tauM,ak,am,ds[2],ds[3],ds[23],real,0,HK,HM,HM-HK,W,'PRP' if any(p>=2**64 for p in ps) else 'prime<2^64'];wr.writerow(row);print(','.join(map(str,row)),flush=True)
