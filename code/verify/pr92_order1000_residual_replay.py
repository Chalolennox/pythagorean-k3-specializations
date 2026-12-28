from sympy import primerange,factorint
from math import log
D=[510,528,548,572,740]
def add(P,Q,p):
 if P is None:return Q
 if Q is None:return P
 x,y=P;z,w=Q
 if x==z and (y+w)%p==0:return None
 s=((3*x*x-4*x+2)*pow(2*y,-1,p) if x==z else (w-y)*pow(z-x,-1,p))%p
 a=(s*s+2-x-z)%p
 return a,(s*(x-a)-y)%p
def mul(n,p):
 A=None;B=(1,1)
 while n:
  if n&1:A=add(A,B,p)
  B=add(B,B,p);n//=2
 return A
ps=list(primerange(10001,429497));print('primes',len(ps),flush=True)
for d in D:
 fs=list(factorint(d));hits=[]
 for p in ps:
  if mul(d,p) is not None or any(mul(d//q,p) is None for q in fs):continue
  Q=None; roots=[]
  for r in range(1,d//2+1):
   Q=add(Q,(1,1),p);x=Q[0]
   h=((((((x-6)*x-15)*x+100)*x-189)*x+162)*x-54)%p
   if h==0:
    g=2*(1-x)*x*(2-x)%p;roots.append((r,x,pow(g,(p-1)//2,p)))
  if roots:hits.append((p,roots))
 print(d,hits,flush=True)
