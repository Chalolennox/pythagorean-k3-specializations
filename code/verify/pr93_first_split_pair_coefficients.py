"""Integer mod-8 first split-pair coefficient identity.
Python 3 standard library; no target integer factorization. Default X=30000.
Computes Dedekind ideal-count tables from unramified polynomial splitting degrees,
then performs Dirichlet convolution/division and dyadic substitution modulo 8.
Not default CI-wired. Executed in 1.50 s at X=30000.
"""
from math import isqrt,gcd
from time import monotonic
import sys
X=int(sys.argv[1]) if len(sys.argv)>1 else 30000
assert X>=29353
start=monotonic()
def trim(a):
 while a and a[-1]==0:a.pop()
 return a
def rem(a,b,p):
 a=a[:];z=pow(b[-1],-1,p)
 while len(a)>=len(b):
  c=a[-1]*z%p;k=len(a)-len(b)
  for j in range(len(b)):a[j+k]=(a[j+k]-c*b[j])%p
  trim(a)
 return a
def gcdp(a,b,p):
 while b:a,b=b,rem(a,b,p)
 return a
def mul(a,b,f,p):
 if not a or not b:return []
 c=[0]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):c[i+j]=(c[i+j]+x*y)%p
 return rem(trim(c),f,p)
def power(a,n,f,p):
 b=[1]
 while n:
  if n&1:b=mul(b,a,f,p)
  a=mul(a,a,f,p);n//=2
 return b
def degrees(f,p):
 f=[a%p for a in f];d=len(f)-1;u=[0,1];cnt=[0]*(d+1);total=0
 for j in range(1,d//2+1):
  u=power(u,p,f,p);w=u[:]+[0]*max(0,2-len(u));w[1]=(w[1]-1)%p
  fixed=len(gcdp(f,trim(w),p))-1
  a=fixed-sum(i*cnt[i] for i in range(1,j) if j%i==0)
  assert a>=0 and a%j==0
  cnt[j]=a//j;total+=a
 if total<d:assert d-total>d//2;cnt[d-total]=1
 return tuple(j for j in range(1,d+1) for _ in range(cnt[j]))
sieve=bytearray(b'\x01')*(X+1);sieve[:2]=b'\0\0'
for p in range(2,isqrt(X)+1):
 if sieve[p]:sieve[p*p::p]=b'\0'*((X-p*p)//p+1)
primes=[p for p in range(2,X+1) if sieve[p] and p not in (2,3,23)]
K=[0]*(X+1);k=[0]*(X+1);K[1]=k[1]=1
admissible=bytearray(b'\x01')*(X+1);admissible[0]=0
ref=[1]*(X+1)
for p in (2,3,23):admissible[p::p]=b'\0'*(X//p)
def update(a,p,ds):
 q=p;E=0
 while q<=X:E+=1;q*=p
 c=[1]+[0]*E
 for d in ds:
  for j in range(d,E+1):c[j]=(c[j]+c[j-d])%8
 q=p
 for e in range(1,E+1):
  for m in range(1,X//q+1):
   if m%p:a[m*q]=c[e]*a[m]%8
  q*=p
for p in primes:
 dk=degrees([-1,-24,-30,1],p);dK=degrees([-1,0,-24,0,-30,0,1],p)
 update(k,p,dk);update(K,p,dK)
 if 1 not in dK:
  admissible[p::p]=b'\0'*(X//p)
 else:
  first=(dk==(1,1,1) and dK==(1,1,2,2))
  assert (dk,dK) in [((1,2),(1,1,2,2)),((1,1,1),(1,1,2,2)),((1,1,1),(1,1,1,1,1,1))]
  if first:
   q=p
   while q<=X:
    for m in range(q,X+1,q):ref[m]*=-1
    q*=p
def conv(a,b):
 c=[0]*(X+1)
 for i in range(1,X+1):
  if a[i]:
   for j in range(1,X//i+1):c[i*j]=(c[i*j]+a[i]*b[j])%8
 return c
R=conv(k,k)
for i in range(1,X+1):
 if R[i]:
  for j in range(2,X//i+1):R[i*j]=(R[i*j]-R[i]*K[j])%8
B=[0]+[int(gcd(i,138)==1) for i in range(1,X+1)]
q=1
while 2**q<=X:
 C=[0]*(X+1);d=1
 while d**q<=X:C[d**q]=R[d];d+=1
 B=conv(B,C);q*=2
count=0
for n in range(1,X+1):
 if admissible[n]:
  assert B[n]==(1 if ref[n]==1 else 5),(n,B[n],ref[n]);count+=1
print('coefficient-table identity PASS',count,'admissible integers <=',X,'seconds',round(monotonic()-start,3))
for n in [1,83,149,197,547,631,4241,12367,22201,29353]:
 print('n',n,'admissible',admissible[n],'coefficient mod8',B[n],'first-pair sign',ref[n]);assert admissible[n]
