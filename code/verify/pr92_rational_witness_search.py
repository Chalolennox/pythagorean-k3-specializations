from fractions import Fraction as F
from sympy import Poly, symbols, factor_list, isprime, factorint
from math import gcd,log10
from itertools import product
x=symbols('x')
def phi(a,b):return a**6-30*a**4*b*b-24*a*a*b**4-b**6
def N(a,b):
 n=abs(phi(a,b))
 for p in (2,3):
  while n%p==0:n//=p
 return n
def eligible(a,b,p):return pow(2*a*b*(b*b-a*a)%p,(p-1)//2,p)==1
def add(R,S):
 if R is None:return S
 if S is None:return R
 a,b=R;c,d=S
 if a==c and b==-d:return None
 m=(d-b)/(c-a) if a!=c else (3*a*a-4*a+2)/(2*b)
 z=m*m+2-a-c
 return z,m*(a-z)-b
rows={ (2,0):[23,4241],(3,0):[307,7743563],(4,0):[4372373],(5,0):[2851,12281],(6,0):[631,6907,69736487],(2,1):[823],(3,1):[23,83,2060749],(4,1):[1379423],(5,1):[32079199],(6,1):[163,307191923],(7,0):[2479847,6272027,346414885467478394713,1504836637469463028067],(7,1):[23,62653,238858259,138886167672809043791,210834378622780780591],(8,0):[23,541,55102940955616303821050453,1962865819290420917439766320759157138315321],(8,1):[181,8456963754372181,1143775645981565351,47753800121867236572402232971235631],(9,0):[599,27269502419,505725298418800171,941088050120417071,949422469729513196700385704989772978754361],(9,1):[83,412824010409,472497673951447,100417459941548449040182946403104515552059185634197047726873909],(10,1):[1009,3580555487435623,22085981153898979,928615468896957507550954470402067379,514182363436225319787643322205506400496631],(11,1):[491,37157059,181611589,3389375653,17257011513996899591,3508570895328349628798327471834055168176634467861009858298270589846759855273072797046367],(12,0):[23,83,18397,7851197,172604961553,3022285517285783321,63444875642234219830688037601870240082732857828883494817671516344727361247789078750329402859044190800003740275757566803]}
def reduce(M,r):
 u=(M,0);v=(r,1)
 dot=lambda a,b:sum(i*j for i,j in zip(a,b))
 while True:
  if dot(u,u)>dot(v,v):u,v=v,u
  d=dot(u,u); k=(2*dot(u,v)+d)//(2*d)
  if not k:return u,v
  v=tuple(j-k*i for i,j in zip(u,v))
def candidates(S,a,b):
 crt=[(0,1)]
 for p in S:
  roots=[]
  for f,e in factor_list(x**6-30*x**4-24*x*x-1,modulus=p)[1]:
   f=Poly(f,x); cs=f.all_coeffs()
   if f.degree()==1:
    r=-int(cs[1])*pow(int(cs[0]),-1,p)%p
    if eligible(r,1,p):roots.append(r)
  assert a*pow(b,-1,p)%p in roots
  crt=[(r+M*((s-r)*pow(M,-1,p)%p),M*p) for r,M in crt for s in roots]
 out=set()
 for r,M in crt:
  u,v=reduce(M,r)
  for i,j in product(range(-5,6),repeat=2):
   c=i*u[0]+j*v[0];d=i*u[1]+j*v[1]
   if not d or gcd(c,d)!=1:continue
   if d<0:c,d=-c,-d
   if all(phi(c,d)%p==0 and eligible(c,d,p) for p in S):out.add((c,d))
 return sorted(out,key=lambda t:(max(map(abs,t)),N(*t))),len(crt)
if __name__=='__main__':
 R=None
 for n in range(1,13):
  R=add(R,(F(1),F(1)))
  for e in (0,1):
   if (n,e) not in rows:continue
   t=1-(add(R,(F(0),F(0))) if e else R)[0];a,b=t.numerator,t.denominator;N0=N(a,b);k=N0;ps=rows[n,e][:]
   for p in ps:assert k%p==0;k//=p
   if k>1:ps.append(k)
   assert all(isprime(p) for p in ps),(n,e,ps)
   S=[p for p in ps if eligible(a,b,p)]
   cs,L=candidates(S,a,b) if S else ([(0,1)],1)
   print('ROW',n,e,'digits',len(str(N0)),'S',S,'lattices',L,'candidates',len(cs),'orig',a,b,flush=True)
   H=max(abs(a),b); best=None;unknown=0;tries=0
   for c,d in cs:
    if max(abs(c),d)>=H:break
    z=N(c,d)
    if z>=N0:continue
    for p in S:
     while z%p==0:z//=p
    fs=factorint(z,limit=2000)
    tries+=1
    if any(not isprime(p) for p in fs):unknown+=1;continue
    if any(eligible(c,d,int(p)) for p in fs):continue
    best=(c,d,len(str(N(c,d))),{int(p):k for p,k in fs.items()},log10(max(abs(c),d))/log10(H));break
   print('RESULT',n,e,best,'tries',tries,'unknown',unknown,flush=True)
