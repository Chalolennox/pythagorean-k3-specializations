"""Exact modular witnesses for extra index-two exclusions. Python 3 stdlib."""
from math import isqrt
from fractions import Fraction as F
rows=[(797,218,(199,231),(67,520),816,24,5),(1811,443,(201,728),(735,1194),1878,24,11),(15527,12996,(7707,9548),(1049,11600),15516,48,23)]
for p,t,T,Q,N,m,c in rows:
 assert all(p%d for d in range(2,isqrt(p)+1)) and p%m==c and p%3==2
 assert (t**6-30*t**4-24*t*t-1)%p==0 and (6*t**5-120*t**3-48*t)%p!=0
 assert all(pow(x%p,(p-1)//2,p)==1 for x in (1-t,1+t*t))
 def add(A,B):
  if A is None:return B
  if B is None:return A
  x,y=A;u,v=B
  if x==u and (y+v)%p==0:return None
  s=((3*x*x-4*x+2)*pow(2*y,-1,p) if x==u else (v-y)*pow(u-x,-1,p))%p
  X=(s*s+2-x-u)%p;return X,(s*(x-X)-y)%p
 for x,y in (T,Q):assert (y*y-x**3+2*x*x-2*x)%p==0
 assert add(add(T,T),T) is None and add(add(Q,Q),Q)==(1,1)
 squares={x*x%p for x in range(1,p)}
 assert 1+sum(1 if f==0 else 2 if f in squares else 0 for x in range(p) for f in [(x**3-2*x*x+2*x)%p])==N
 assert N%3==0
 print(p,t,T,Q,N,'PASS')
mu=F(1,2)-F(1,8)-F(1,16)-2*F(1,96)-F(1,192)
coef=2*mu
assert mu==F(55,192) and coef==F(55,96)
# rigorous ln2 upper bound via 2*atanh(1/3), geometric tail
K=12;lo=2*sum(F(1,(2*k+1)*3**(2*k+1)) for k in range(K))
hi=lo+F(2,(2*K+1)*3**(2*K+1))*F(9,8)
assert coef*hi<F(398,1000)
print('weighted mean <=',mu,'coefficient',coef,'half-order bound',float(coef*(lo+hi)/2),'remaining margin',float(F(433115744,10**9)-coef*hi))
