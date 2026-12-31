from sympy import primerange
from math import gcd,prod
from collections import Counter
from fractions import Fraction

def add(P,Q,p):
 if P is None:return Q
 if Q is None:return P
 x,y=P; X,Y=Q
 if x==X and (y+Y)%p==0:return None
 if x==X: l=(3*x*x-4*x+2)*pow(2*y,-1,p)%p
 else:l=(Y-y)*pow(X-x,-1,p)%p
 z=(l*l+2-x-X)%p
 return z,(l*(x-z)-y)%p

def mul(n,P,p):
 R=None
 while n:
  if n&1:R=add(R,P,p)
  P=add(P,P,p);n//=2
 return R

def chi(Q,p):
 if Q is None:return 0 if 46647%p==0 else (1 if pow(46647%p,(p-1)//2,p)==1 else -1)
 t=(1-Q[0])%p
 a=0
 for c in [46647,11663,-92304,-11634,-54,-11640,92376,11665,-46665]:a=(a*t+c)%p
 return 0 if a==0 else (1 if pow(a,(p-1)//2,p)==1 else -1)

def scan(B):
 rows=[]
 for p in primerange(5,B+1):
  p=int(p);P=(1,1); T=(0,0); Q=add(mul(3,P,p),T,p); S=mul(864,P,p)
  if S is None:continue
  R=Q; cnt=Counter(); d=0
  while True:
   cnt[chi(R,p)]+=1;d+=1;R=add(R,S,p)
   if R==Q:break
  if cnt[1] and cnt[-1]:rows.append((d,p,cnt[1],cnt[-1],cnt[0]))
 rows.sort(); selected=[]; M=1
 for d,p,a,b,z in rows:
  if gcd(d,M)==1:
   selected.append((d,p,a,b,z));M*=d
 assert all(a+b+z==d and a>0 and b>0 for d,p,a,b,z in selected)
 assert all(gcd(row[0],other[0])==1 for i,row in enumerate(selected) for other in selected[:i])
 if B==10000: assert len(selected)==229
 print('primes',B,'selected',len(selected),'patterns',2**len(selected),'Mdigits',len(str(M)))
 print('selected(d,p,+,-,0)=',selected)
 print('M=',M)
 print('sum signature masses =',float(prod(Fraction(a+b,d) for d,p,a,b,z in selected)))
 print('max signature mass =',float(prod(Fraction(max(a,b),d) for d,p,a,b,z in selected)))
if __name__=='__main__':scan(10000)
