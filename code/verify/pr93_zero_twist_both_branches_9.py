"""Replay zero-twist signs on both orbit branches, n=1..9.
Python 3 + SymPy. Uses archived primalities and published local tables:
Cowland Kellock--Dokchitser Appendix A, Rizzo Table II.
Not an independent CAS root-number engine.
"""
from fractions import Fraction as Q
from math import gcd,prod
from pathlib import Path
import json
from sympy import factorint,jacobi_symbol
data=json.loads((Path(__file__).resolve().parents[2]/'data/factorizations.json').read_text())
rows={(r['orbit'],r['n']):r for r in data['entries']}
P=(Q(1),Q(1))
def add(R,P):
 if R is None:return P
 x,y=R;z,w=P;m=(3*x*x-4*x+2)/(2*y) if x==z else (w-y)/(z-x);X=m*m+2-x-z;return X,m*(x-X)-y
def loc(x,p):
 n,d=x.numerator,x.denominator;e=0
 assert n
 while n%p==0:n//=p;e+=1
 while d%p==0:d//=p;e-=1
 return e,Q(n,d)
def mod(x,m):return x.numerator*pow(x.denominator,-1,m)%m
def sign(x):return 1 if x>0 else -1
def invs(c4,c6,D,p):
 e=[loc(x,p) for x in (D,c6,c4)];k=min(e[0][0]//12,e[1][0]//6,e[2][0]//4);return tuple(i-k*j for (i,h),j in zip(e,(12,6,4))),tuple(h for i,h in e)
def w2(T,U):
 d,b,a=T;_,c6,c4=U;v=mod(c6,16);u=mod(c4,16)
 if d==0 and a==2:
  if u%4==3:return 1 if b==4 else -1
  if b==5:return -1 if (u+4*2**(b-4)*v)%16 in (5,9) else 1
  if b>=6:return 1 if (u+4*2**(b-4)*v)%16 in (5,9) else -1
 if d==6 and b>=7 and a==4:
  if u%4==1:return 1 if b==7 else -1
  return 1 if (u-4*2**(b-7)*v)%16 in (7,11) else -1
 if d==4 and b==5 and a>=6:return -1
 if d==10 and b==8 and a>=7:return 1 if v%4==1 else -1
 raise ValueError(T)
def w3(T,U):
 d,b,a=T;_,c6,c4=U;v=mod(c6,9);u=mod(c4,9)
 if d==0 and a==1 and b>=3:return 1
 if d==6 and a==3 and b>=6:return -1
 if (d,b,a)==(3,3,2):return 1 if (v*v+2-3*u)%9==0 or v in (4,7,8) else -1
 if d==9 and b==6 and a>=4:
  assert (v*v+2-3*3**(a-4)*u)%9==0
  return 1
 if (d,b,a)==(10,6,4):return 1 if v in (2,7) else -1
 raise ValueError(T)
R=None
print('n branch G w2 w3 H2 H3 hyp L2 L3 W Wdirect')
for n in range(1,10):
 R=add(R,P)
 for j,t in enumerate([1-R[0],1-2/R[0]]):
  if t in (0,1,-1):print(n,j,t,'excluded');continue
  u,v=t.numerator,t.denominator;a=v*v-u*u;b=u*u+v*v;F=u**6-30*u**4*v*v-24*u*u*v**4-v**6
  A=Q(a,b);B=Q(2*u*v,b);d=Q(64*u*v*F,b*a**3);x=-6*B/A;assert d==x**3+4*A*x-8*B
  N=abs(F)
  for p in (2,3):
   while N%p==0:N//=p
  row=rows[('nP' if j==0 else 'nP+T',n)];assert row['status']=='complete'
  ps=list(map(int,row['primes']));assert N==int(row['N'])==prod(ps) and len(set(ps))==len(ps)
  c4=-192*A*d*d;c6=6912*B*d**3;D=(c4**3-c6**2)/1728
  r2=w2(*invs(c4,c6,D,2));r3=w3(*invs(c4,c6,D,3));h2=1 if mod(loc(d,2)[1],4)==1 else -1;h3=(-1)**(loc(d,3)[0]%2);hyp=int(jacobi_symbol(2,b//gcd(b,2)));L2=r2*h2*hyp;L3=-r3*h3;W=sign(d)*L2*L3
  direct=prod((-1 if p%4==3 else 1) for p in ps)
  for h in [abs(u),v,abs(a)]:
   for p,e in factorint(h).items():
    if p>=5:direct*=(-1 if p%4==3 else 1)**(loc(d,p)[0]%2)
  for p,e in factorint(b).items():
   if p>=5:direct*=int(jacobi_symbol(2,p))**e
  Wdirect=-r2*r3*direct;assert W==Wdirect
  print(n,j,sign(d),r2,r3,h2,h3,hyp,L2,L3,W,Wdirect)
print('PASS')
