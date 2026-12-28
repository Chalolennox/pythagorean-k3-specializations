# python3 -B code/verify/norm_translation_conditional_crt.py notes/data/pr92_norm_translation_clock_scan.txt
# Python 3.10+, NumPy, assertions enabled. Observed runtime about 3.5 s.
"""Bound survival by conditioning on the finite prime periods. Input is the scan output in argv[1]."""
from math import gcd,lcm
from collections import defaultdict,Counter
from fractions import Fraction as Q
import numpy as np
import sys
S=10**12
rows=[]
for line in open(sys.argv[1]):
 p,r,*h=map(int,line.split());rows.append((p,r,h))
def ceildiv(a,b): return (a+b-1)//b
def density(rows,L):
 ds=[r//gcd(r,L) for p,r,h in rows]; parent=list(range(len(ds)))
 def find(i):
  while parent[i]!=i:parent[i]=parent[parent[i]];i=parent[i]
  return i
 for i,d in enumerate(ds):
  for j in range(i):
   if gcd(d,ds[j])>1:parent[find(i)]=find(j)
 comps=defaultdict(list)
 for i in range(len(ds)):comps[find(i)].append(i)
 bound=[S]*L
 for comp in comps.values():
  lo=np.zeros(L,dtype=np.int64);hi=lo.copy();pair=lo.copy();best=lo.copy()
  for ii,i in enumerate(comp):
   p,r,h=rows[i];g=gcd(r,L);d=r//g
   counts=defaultdict(int)
   for a in h:counts[a%g]+=1
   for a,k in counts.items():
    low=S*k//d; high=ceildiv(S*k,d)
    lo[a::g]+=low;hi[a::g]+=high;best[a::g]=np.maximum(best[a::g],low)
   for j in comp[:ii]:
    q,s,hs=rows[j];g0=gcd(r,s);m=lcm(r,s);g1=gcd(m,L);d1=m//g1
    for a in h:
     for b in hs:
      if (b-a)%g0:continue
      v=s//g0
      k=((b-a)//g0*pow(r//g0,-1,v))%v if v>1 else 0
      z=(a+r*k)%g1
      pair[z::g1]+=ceildiv(S,d1)
  for c,(x,y,z,w) in enumerate(zip(lo,hi,pair,best)):
   x,y,z,w=map(int,(x,y,z,w));den=y+2*z
   lower=max(w,x-z,x*x//den if den else 0)
   assert 0<=lower<=S
   bound[c]=ceildiv(bound[c]*(S-lower),S)
 return sum(bound),S*L,len(comps),max(map(len,comps.values()))
for B in (1000,5000,10000,50000,100000):
 rs=[r for r in rows if r[0]<=B]
 for L in (1,60,2520):
  a,b,k,m=density(rs,L)
  print(B,L,len(rs),f'{a}/{b}',f'{a/b:.12f}',k,m,flush=True)
 mu=sum((Q(len(h),r) for p,r,h in rs),Q(0));pair=Q(0);ind=Q(0);positive=Q(0);negative=Q(0)
 for i,(p,r,h) in enumerate(rs):
  for q,s,k in rs[:i]:
   g=gcd(r,s);ch=Counter(a%g for a in h);ck=Counter(a%g for a in k)
   x=Q(sum(ch[a]*ck[a] for a in ch),lcm(r,s));y=Q(len(h)*len(k),r*s)
   pair+=x;ind+=y
   if x>y:positive+=x-y
   else:negative+=x-y
 V=mu+2*pair-mu*mu
 print('moments',B,float(mu),float(V),float(pair),float(ind),float(positive),float(negative),float(V/mu))
