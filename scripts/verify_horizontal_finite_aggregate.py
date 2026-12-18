from fractions import Fraction as Q
from math import lcm
from functools import lru_cache
from itertools import product
from pathlib import Path
import sys
P=[23,4241,307,7743563]
rs=[10,1029,163,3872025]
gs=[5,3,1,15]
stats={}
for line in Path(sys.argv[1] if len(sys.argv)>1 else '/tmp/horizontal_finite_counts.txt').read_text().splitlines():
 p,r,g,k,j,count,total=map(int,line.split())
 assert (r,g)==(rs[P.index(p)],gs[P.index(p)])
 stats[p,k,j]=count,total
L=lcm(*rs)
alpha=Q(29567987352534314,10**17);beta=Q(10193365645976692,10**17)
a_lo=Q(4821562479,16310924966);a_hi=Q(477465708401,1614387789944)
b_lo=Q(830992704,8155462483);b_hi=Q(41151815891,403596947486)
expected={2:Q(8129870536,10308621225),3:Q(18256590032,30925863675),4:Q(27991625057,72160348575)}
from math import prod
for k in (2,3,4):
 count=sum(prod(stats[p,k,j%g][0] for p,g in zip(P,gs)) for j in range(15))
 signed=sum(prod(stats[p,k,j%g][1] for p,g in zip(P,gs)) for j in range(15))*(-1 if k==3 else 1)
 assert Q(count,L)==expected[k]
 assert (count+signed)%2==0
 cp=Q(count+signed,2*L);cm=Q(count-signed,2*L)
 print('k',k,'L',L,'count',count,'signed',signed,'plus/minus',cp,cm,'conditional plus',float(cp/(cp+cm)))
 # negative real geometric fraction
 if k==2: d,dlo,dhi=2*beta,2*b_lo,2*b_hi
 elif k==3: d,dlo,dhi=2*(alpha-beta),2*(a_lo-b_hi),2*(a_hi-b_lo)
 else: d,dlo,dhi=2*alpha,2*a_lo,2*a_hi
 # geometric negative iff finite factor opposite real at respective fractions
 dom=lambda d: cp*d+cm*(1-d)
 neg=dom(d);lo=min(dom(dlo),dom(dhi));hi=max(dom(dlo),dom(dhi))
 print('negative density',float(neg),'rigorous',float(lo),float(hi),'positive',float(cp+cm-neg))
 if k==4:assert lo>Q(19,100)
# gap1 exact signed EDS character distribution
def chi(x,p):
 s=pow(x%p,(p-1)//2,p)
 return 0 if not s else 1 if s==1 else -1
def eds(p):
 @lru_cache(None)
 def psi(n):
  if n<0:return -psi(-n)%p
  if n<=4:return [0,1,2,3,-20][n]%p
  m=n//2
  if n%2:return (psi(m+2)*psi(m)**3-psi(m-1)*psi(m+1)**3)%p
  return psi(m)*(psi(m+2)*psi(m-1)**2-psi(m-2)*psi(m+1)**2)*pow(2,-1,p)%p
 return psi
p1,p2=23,4241;r1,r2=10,1029
ps1,ps2=eds(p1),eds(p2)
M=lcm(2*r1,2*r2,2)
counts=[0,0]
for n in range(M,2*M):
 if n%r1 in (1,r1-2) or n%r2 in (1,r2-2):continue
 sign=(-1 if n%2 else 1)*chi(ps1(n-1)*ps1(n+2),p1)*chi(ps2(n-1)*ps2(n+2),p2)
 assert sign in (-1,1)
 counts[int(sign<0)]+=1
cp,cm=[Q(c,M) for c in counts]
assert cp+cm==Q(4108,5145)
dom=lambda d:cp*d+cm*(1-d)
print('gap1 counts +/-',counts,'M',M,'finite fractions',cp,cm)
print('gap1 negative density',float(dom(alpha)),'bounds',float(min(dom(a_lo),dom(a_hi))),float(max(dom(a_lo),dom(a_hi))))
print('gap1 positive',float(cp+cm-dom(alpha)))
# independently check pair-product signs against modular psi at chosen indices, including pole centers
def add(A,B,p):
 if A is None:return B
 if B is None:return A
 x,y=A;z,w=B
 if x==z and (y+w)%p==0:return None
 m=((y-w)*pow(x-z,-1,p) if x!=z else (3*x*x-4*x+2)*pow(2*y,-1,p))%p
 u=(m*m+2-x-z)%p
 return u,(m*(x-u)-y)%p
def mul(n,p):
 A=None;B=(1,1)
 while n:
  if n&1:A=add(A,B,p)
  B=add(B,B,p);n//=2
 return A
for p,r in zip(P,rs):
 psi=eds(p)
 x2=pow(4,-1,p)
 for n in [2,3,4,7,r-2,r-1,r,r+1,r+2,2*r,2*r+2,3*r+5]:
  A=mul(n,p)
  for d,x in [(1,1),(2,x2)]:
   val=chi(-1 if A is None else x-A[0],p)
   assert val==chi(psi(n-d)*psi(n+d),p),(p,r,n,d,val,chi(psi(n-d)*psi(n+d),p))
 print('pair identity checked',p)
# Exact balance at gap1 is also an algebraic reflection, not just enumeration.
def K1(n):
    return (-1 if n%2 else 1)*chi(ps1(n-1)*ps1(n+2),p1)*chi(ps2(n-1)*ps2(n+2),p2)
for n in range(M,2*M):
    assert K1(n)==-K1(-n-1)
    assert K1(n)==K1(n+M)
    assert (n%r1 in (1,r1-2))==((-n-1)%r1 in (1,r1-2))
    assert (n%r2 in (1,r2-2))==((-n-1)%r2 in (1,r2-2))
assert counts==[8216,8216]
print('gap1 exact reflection and period independently replayed')
