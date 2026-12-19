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
def nextd(n):
 assert good1(n)
 for d in (1,2,3):
  if good1(n+d):return d
 raise AssertionError(n)
def finite_small(n,d):
 sign=(-1)**d
 for p,(r,a) in small.items():
  if d==1:w=a[1][(n+1)%r]*a[2][(n+1)%r]
  elif d==2:w=a[1][n%r]*a[1][(n+3)%r]
  else:w=a[3][(n+2)%r]
  assert w in (-1,1)
  sign*=w
 return int(sign<0)
def encode(ds):return sum((d-1)*3**j for j,d in enumerate(ds))
def getsmall(mode,length):
 out=defaultdict(int)
 for n in range(lcm(10,1029)):
  if not good1(n):continue
  ds=[];mask=0;o=n
  for j in range(length):
   d=nextd(o)
   if not all(smallrail(o+k,mode) for k in range(d)):break
   ds.append(d);mask|=finite_small(o,d)<<j;o+=d
  if len(ds)==length:out[tuple(ds),n%15,mask]+=1
 return out
if len(sys.argv)>1 and sys.argv[1]=='--shapes':
    for length in (5,7):
        for ds in sorted({ds for mode in (1,2) for ds,g,m in getsmall(mode,length)}):
            print(length,encode(ds))
    sys.exit(0)
big={}
source=Path(sys.argv[1] if len(sys.argv)>1 else '/tmp/horizontal_face_odd_run_counts.txt').read_text()
for line in source.splitlines():
 p,length,code,j,mask,c=map(int,line.split());big[p,length,code,j,mask]=c
def fwht(a):
    a=list(a);n=len(a);h=1
    while h<n:
        for j in range(0,n,2*h):
            for i in range(j,j+h):
                x,y=a[i],a[i+h];a[i]=x+y;a[i+h]=x-y
        h*=2
    return a
def dist(mode,length):
    k=1<<length
    bins=defaultdict(lambda:[0]*k)
    for (ds,g,s),c in getsmall(mode,length).items():bins[ds,g][s]+=c
    spec=defaultdict(lambda:[0]*k)
    for (ds,g),small_bins in bins.items():
        code=encode(ds)
        t=fwht(small_bins)
        u=fwht([big[307,length,code,0,a] for a in range(k)])
        v=fwht([big[7743563,length,code,g,a] for a in range(k)])
        for a in range(k):spec[ds][a]+=t[a]*u[a]*v[a]
    counts={}
    for ds,w in spec.items():
        vals=fwht(w)
        assert all(v>=0 and v%k==0 for v in vals)
        counts[ds]=[v//k for v in vals]
    return counts
def measure(counts,c2,target):
 # target is frustrated-face bitmask. c1 has even exponent, c2 contributes on odd-length rail chains.
 out=(0,0,0)
 for ds,counts_by_mask in counts.items():
  pref=sum((c2 and d%2)<<j for j,d in enumerate(ds))
  weights=angle(ds)
  for m,w in enumerate(weights):
   out=plus(out,scale(w,Q(counts_by_mask[target^m^pref],L)))
 return out
for mode in (1,2):
    dist_by_len={length:dist(mode,length) for length in (1,3,5,7)}
    expected_single={
        1:{(1,):[127796116544,127796143904],(2,):[21096286169,21096341155],(3,):[40522575,40531815]},
        2:{(1,):[127796116544,127796143904],(2,):[42233630426,42233710834],(3,):[162108780,162108780]},
    }
    assert dist_by_len[1]==expected_single[mode]
    print('MODE',mode,'single counts',sorted(dist_by_len[1].items()))
    for length,v in dist_by_len.items():print('usable',length,float(Q(sum(sum(s) for s in v.values()),L)),'shapes',len(v))
    for c2 in (0,1):
        D=measure(dist_by_len[1],c2,1);I=(0,0,0)
        print('c2',(-1)**c2,'frustrated',float(val(D)))
        for length in (3,5,7):
            runs=measure(dist_by_len[length],c2,(1<<(length-1))-2)
            I=plus(I,runs)
            B=scale(plus(D,I),Q(1,2))
            print('odd length',length-2,'run density',float(val(runs)),'bound',float(val(B)),'strict lower',float(bounds(B)[0]),'exact',B)

        assert bounds(B)[0] > (Q(206501908,10**9) if mode==1 else Q(258750453,10**9))
print('PASS')
