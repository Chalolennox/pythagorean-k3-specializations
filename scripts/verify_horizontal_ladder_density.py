from fractions import Fraction as Q
from math import lcm,prod
from pathlib import Path
import subprocess,sys
P=[23,4241,307,7743563]; rs=[10,1029,163,3872025];gs=[5,3,1,15];L=lcm(*rs)
alo=Q(4821562479,16310924966);ahi=Q(477465708401,1614387789944)
blo=Q(830992704,8155462483);bhi=Q(41151815891,403596947486)
am=(alo+ahi)/2;bm=(blo+bhi)/2
def val(t,a=am,b=bm):return t[0]+t[1]*a+t[2]*b
def bounds(t):
 v=[val(t,a,b) for a in (alo,ahi) for b in (blo,bhi)]
 return min(v),max(v)
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def mod(t):
 k=val(t)//1
 t=(t[0]-k,t[1],t[2])
 lo,hi=bounds(t)
 assert 0<=lo<=hi<=1
 return t
def real_fraction(h):
 arcs=[(mod((0,-(j+2),1)),mod((0,-j,-1))) for j in range(2*h)]
 cuts=sorted({(0,0,0),(1,0,0),*(x for a in arcs for x in a)},key=val)
 for l,r in zip(cuts,cuts[1:]):assert bounds(sub(r,l))[0]>0,(l,r)
 ans=(0,0,0)
 for l,r in zip(cuts,cuts[1:]):
  q=(val(l)+val(r))/2
  v=0
  for ll,rr in arcs:
   x,y=val(ll),val(rr)
   v^=(x<q<y) if x<y else (q>x or q<y)
  if v:ans=add(ans,sub(r,l))
 return ans
for h in (1,2,3):
 d=real_fraction(h);print('angular',h,d,'bounds',*[float(x) for x in bounds(d)])
assert [real_fraction(h) for h in (1,2,3)]==[(0,2,0),(2,-8,8),(2,-4,-4)]
expected={1:[(210142377666,73872),(41051103185,3897),(0,0)],2:[(252417091602,48450),(82342271610,-19062),(315956628,0)]}
for mode in (1,2):
 data={}
 source=subprocess.check_output([sys.argv[1],str(mode)],text=True) if len(sys.argv)>1 else Path(f'/tmp/horizontal_ladder_{mode}.txt').read_text()
 for line in source.splitlines():
  m,p,r,g,h,mask,j,c,s=map(int,line.split())
  assert m==mode and (r,g)==(rs[P.index(p)],gs[P.index(p)])
  data[p,h,mask,j]=(c,s)
 totalD=Q(0);lowD=Q(0);hiD=Q(0);totalC=0
 for h in (1,2,3):
  count=0;sign=0
  for mask in range(1<<(h-1)):
   sg=(-1)**mask.bit_count()
   count+=sg*sum(prod(data[p,h,mask,j%g][0] for p,g in zip(P,gs)) for j in range(15))
   sign+=sg*sum(prod(data[p,h,mask,j%g][1] for p,g in zip(P,gs)) for j in range(15))
  assert abs(sign)<=count and (count-sign)%2==0
  d=real_fraction(h);lo,hi=bounds(d)
  f=lambda x:Q(count-sign,2*L)+Q(sign,L)*x
  low,high=sorted((f(lo),f(hi)))
  D=f(val(d));totalD+=D;lowD+=low;hiD+=high;totalC+=count
  print(mode,h,'count',count,'signed',sign,'usable',float(Q(count,L)),'negative',float(D),'bounds',float(low),float(high))
  assert (count,sign)==expected[mode][h-1]
 print('mode',mode,'total cycles density',Q(totalC,L),float(Q(totalC,L)),'negative density',float(totalD),'exact bounds',float(lowD),float(hiD))
 print('combined minority >=',float(lowD/2),'one gap joint limsup >=',float(lowD/4))

 assert lowD>Q(290087168,10**9) if mode==1 else lowD>Q(386956892,10**9)
print('PASS')
