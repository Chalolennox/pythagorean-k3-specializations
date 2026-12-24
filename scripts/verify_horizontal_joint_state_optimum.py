"""Sharp joint-sign state concentration from consecutive usable starts."""
from fractions import Fraction as Q
from math import lcm
from collections import defaultdict
from pathlib import Path
import subprocess,sys
L=lcm(10,1029,163,3872025)
alo=Q(4821562479,16310924966);ahi=Q(477465708401,1614387789944)
blo=Q(830992704,8155462483);bhi=Q(41151815891,403596947486)
am=(alo+ahi)/2;bm=(blo+bhi)/2
def val(t,a=am,b=bm):return t[0]+t[1]*a+t[2]*b
def bounds(t):
 v=[val(t,a,b) for a in (alo,ahi) for b in (blo,bhi)];return min(v),max(v)
def plus(x,y):return tuple(a+b for a,b in zip(x,y))
def minus(x,y):return tuple(a-b for a,b in zip(x,y))
def scale(x,c):return tuple(c*a for a in x)
def mod(t):
 k=val(t)//1
 w=(t[0]-k,t[1],t[2])
 lo,hi=bounds(w);assert 0<=lo<=hi<=1,(t,w,lo,hi)
 return w
from functools import lru_cache
@lru_cache(None)
def angle(ds):
 arcs=[];offset=0
 for d in ds:
  arcs.append([(mod((0,-(j+2),1)),mod((0,-j,-1))) for j in range(offset,offset+d)])
  offset+=d
 cuts=sorted({(0,0,0),(1,0,0),*(x for group in arcs for ar in group for x in ar)},key=val)
 for a,b in zip(cuts,cuts[1:]):
  assert bounds(minus(b,a))[0]>0,(ds,a,b,bounds(minus(b,a)))
 weights=[(0,0,0)]*(1<<len(ds))
 for a,b in zip(cuts,cuts[1:]):
  q=(val(a)+val(b))/2;m=0
  for i,group in enumerate(arcs):
   sign=0
   for l,r in group:
    x,y=val(l),val(r)
    sign^=(x<q<y) if x<y else (q>x or q<y)
   m|=sign<<i
  weights[m]=plus(weights[m],minus(b,a))
 assert tuple(map(sum,zip(*weights)))==(1,0,0)
 return weights
def addP(A,p):
 if A is None:return (1,1)
 x,y=A
 if x==1:
  if y==p-1:return None
  assert y==1;m=pow(2,-1,p)
 else:m=(y-1)*pow(x-1,-1,p)%p
 z=(m*m+1-x)%p
 return z,(m*(x-z)-y)%p
def chi(x,p):
 a=pow(x%p,(p-1)//2,p)
 return 0 if a==0 else 1 if a==1 else -1
small={}
for p,r in [(23,10),(4241,1029)]:
 A=None;aa=[[],[],[],[]];xs=[None,1,pow(4,-1,p),49*pow(9,-1,p)%p]
 for m in range(r):
  assert (A is None)==(m==0)
  for d in [1,2,3]:aa[d].append(chi(-1 if A is None else xs[d]-A[0],p))
  A=addP(A,p)
 assert A is None
 small[p]=r,aa
def good1(n):return n%10 not in (1,8) and n%1029 not in (1,1027)
def smallrail(n,mode):return mode==2 or (n%10!=8 and n%1029!=1027)

def small_sign(n):
    sign=-1
    for p,(r,a) in small.items():
        sign*=a[1][(n+1)%r]*a[2][(n+1)%r]
    assert sign in (-1,1)
    return int(sign<0)
def small_bins(j):
    out=defaultdict(int)
    for n in range(lcm(10,1029)):
        if not all(good1(n+k) for k in range(j+1)):continue
        m=sum(small_sign(n+k)<<k for k in range(j))
        out[n%15,m]+=1
    return out
if len(sys.argv)>1 and sys.argv[1]=='--shapes':
    # The scanner automatically includes lengths 1 and 3.
    for length in (2,4,5,6):print(length,0)
    sys.exit(0)
big={}
with Path(sys.argv[1]).open() as f:
    for line in f:
        p,length,code,g,mask,c=map(int,line.split())
        if code==0 and length<=6:big[p,length,g,mask]=c
def counts(j):
    # last rail n+j must also be usable, but does not enter the triangle signs.
    k=1<<j;length=j+1
    u=[big[307,length,0,a]+big[307,length,0,a+k] for a in range(k)]
    v=[[big[7743563,length,g,a]+big[7743563,length,g,a+k]
        for a in range(k)] for g in range(15)]
    out=[0]*k
    for (g,m),c in small_bins(j).items():
        for a,x in enumerate(u):
            for b,y in enumerate(v[g]):
                out[m^a^b]+=c*x*y
    return out

# Actual triangle-sign mask densities (before preference correction).
P={}
sums=[(0,0,0),(0,0,0)]
for j in range(6):
    c=counts(j)
    usable=Q(sum(c),L)
    print('j',j,'joint window usable',float(usable),'exact',usable)
    if not j:
        q=usable;P[0]=[(q,0,0)]
        assert q==Q(48779231059,61851727350)
        continue
    sectors=angle((1,)*j)
    P[j]=[]
    for target in range(1<<j):
        m=(0,0,0)
        for a,w in enumerate(sectors):
            m=plus(m,scale(w,Q(c[a^target],L)))
        P[j].append(m)
        assert bounds(m)[0]>=0
    assert tuple(map(sum,zip(*P[j])))==(usable,0,0)
    for b in (0,1):
        m=P[j][0 if b else (1<<j)-1]
        sums[b]=plus(sums[b],scale(m,(-1)**(j+1)))
        print(' c2',(-1)**b,'D',float(val(m)),'partial',float(val(sums[b])),
              'exact',sums[b],'interval',tuple(map(float,bounds(sums[b]))))
assert not small_bins(6)
P[6]=[(0,0,0)]*64;P[7]=[(0,0,0)]*128
print('joint usable density',float(q))
for b,s in enumerate(sums):
    print('optimum c2',(-1)**b,'density',float(val(s)),'fraction of joint starts',float(val(s)/q),
          'interval',tuple(map(float,bounds(s))))
assert sums[1]==(Q(9626889509,43296209145),Q(-50387,216481045725),Q(-65732,216481045725))
assert bounds(sums[1])[1]<bounds(sums[0])[0]
assert bounds(sums[1])[0]>Q(2223493783,10**10)
assert bounds(sums[1])[1]<Q(2223493785,10**10)

# Exact maximal joint-block densities by excluding left/right extensions.
B=[(0,0,0),(0,0,0)]
mass=(0,0,0)
for j in range(6):
    for m,p in enumerate(P[j]):
        e=p
        for a in (0,1):
            e=minus(e,P[j+1][a+2*m])
            e=minus(e,P[j+1][m+(a<<j)])
        for a in (0,1):
            for b in (0,1):
                e=plus(e,P[j+2][a+2*m+(b<<(j+1))])
        assert bounds(e)[0]>=0
        mass=plus(mass,scale(e,j+1))
        for b in (0,1):
            # Fixed S2=(-1)^b; prefix S1 signs determined up to global block phase.
            bit=ones=0
            for r in range(j):
                bit^=((m>>r)&1)^b
                ones+=bit
            B[b]=plus(B[b],scale(e,min(ones,j+1-ones)))
assert mass==(q,0,0),mass
for b in (0,1):
    print('fixed S2',(-1)**b,'sharp minority',float(val(B[b])),
          'fraction of joint starts',float(val(B[b])/q),'exact',B[b],
          'interval',tuple(map(float,bounds(B[b]))))
print('fixed S1 or fixed S1*S2: sharp minority for state (+/- ,c2) is triangle conflict density j=1')
print('PASS')
assert bounds(B[0])[0]>Q(2488685998,10**10)
assert bounds(B[1])[0]>Q(2488683560,10**10)
assert bounds(sums[1])[0]/q>Q(2819374727,10**10)
assert min(bounds(P[1][i])[0] for i in (0,1))/q>Q(3696202561,10**10)
assert min(bounds(t)[0] for t in B)/q>Q(3155633528,10**10)
print('CERTIFIED quantitative bounds PASS')
