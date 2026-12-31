"""First split-pair audit (all raw hits, exact positive valuations).
Run from repo root after pr93_rebuild_cutoff_inputs.py and
pr93_split_cubic_clock.py with the same DATA_ROOT. Python 3 + NumPy/pandas.
Prime cutoff stays 999983; one million indices; not default CI-wired.
Complete factor lists are reused, not newly certified prime here.
"""
from pathlib import Path
import csv, collections, sys, json
from fractions import Fraction as Q
from math import prod
import numpy as np
base=Path(sys.argv[1] if len(sys.argv)>1 else '/mnt/data')
out=base/'first_split_pair';out.mkdir(exist_ok=True,parents=True)
N=1000000
def xy(n,m):
 def dbl(P):
  a,b=P;return ((a*a-2*b*b)**2%m,4*a*b*(a*a-2*a*b+2*b*b)%m)
 def add(P,Q):
  a,b=P;c,d=Q;return ((a*c-2*b*d)**2%m,(a*d-b*c)**2%m)
 P,Q=(1,0),(1,1)
 for bit in bin(n)[2:]:
  C=add(P,Q)
  if bit=='0':P,Q=dbl(P),C
  else:P,Q=C,dbl(Q)
 return P
def tmod(n,m):
 a,b=xy(n,m);return (1-a*pow(b,-1,m))%m
def D(t):return t**6-30*t**4-24*t*t-1
def B(t):return t*(-t**3+30*t+2)
def chi(x,p):
 z=pow(x%p,(p-1)//2,p);assert z in (1,p-1),(x,p);return 1 if z==1 else -1
def lift(n,r,p):
 m=p*p;a0=D(tmod(n,m))%m//p;a1=D(tmod(n+r,m))%m//p;a2=D(tmod(n+2*r,m))%m//p
 s=(a1-a0)%p;assert (a2-a1)%p==s
 if s:return n+r*(-a0*pow(s,-1,p)%p),p*r,'regular'
 if a0:return 0,0,'no_square'
 return n,r,'exceptional'
def val(n,p):
 k=2
 while D(tmod(n,p**k))%(p**k)==0:k+=1
 return k-1
raw=list(csv.DictReader((base/'split_cubic_clock/raw.csv').open()))
rows=[tuple(map(int,(x['p'],x['r'],x['n_mod_r'],x['component']))) for x in raw]
counts=collections.Counter();primes={2:set(),3:set()}
odd=np.ones(N,dtype=np.int8);distinct=np.ones((2,N),dtype=np.int8)
elig=np.ones((2,N),dtype=np.int8);hits=np.zeros((2,N),dtype=np.uint16)
sqrows=[];stats=collections.Counter();lab=[]
for p,r,h,c in rows:
 t=tmod(h,p);assert D(t)%p==0 and chi(69,p)==1
 z=2 if chi(B(t),p)==-1 else 3
 assert c==int(chi(2*t*(1-t*t),p)==1)
 primes[z].add(p);counts[z,c]+=1;lab.append((p,r,h,z,c))
 ix=z-2;distinct[ix,h-1::r]*=-1;hits[ix,h-1::r]+=1
 if c:elig[ix,h-1::r]*=-1
 if z==2:
  odd[h-1::r]*=-1
  hh,rr,s=lift(h,r,p);stats['lift_'+s]+=1
  if rr:
   assert D(tmod(hh,p*p))%(p*p)==0
   first=hh%rr or rr
   for n in range(first,N+1,rr):
    e=val(n,p);assert e>=2
    sqrows.append((p,r,h,n,e,c,s));stats['square_incidence']+=1;stats['even_incidence']+=e%2==0
    if e%2==0:odd[n-1]*=-1
print('class counts, eligibility:',counts,'prime counts',{z:len(ps) for z,ps in primes.items()})
print('first-pair lift audit',stats)
assert counts=={(3,0):3094,(2,1):3000,(2,0):2962,(3,1):2862}
assert {z:len(ps) for z,ps in primes.items()}=={2:2286,3:1545}
assert stats=={'lift_regular':5962,'square_incidence':296,'even_incidence':295}
for z in [2,3]:
 ix=z-2
 print('class',z,'distinct minus',int((distinct[ix]==-1).sum()),'eligible minus',int((elig[ix]==-1).sum()),'total raw incidences',int(hits[ix].sum()))
assert int((odd==-1).sum())==180581 and int((odd!=distinct[0]).sum())==295
print('first-pair exact weighted negative',int((odd==-1).sum()),'different from distinct',int((odd!=distinct[0]).sum()))
clock=[]
for path in [base/'companion_extension/replay_200k.csv',base/'companion_extension/shell_2m.csv']:
 clock.extend(csv.DictReader(path.open()))
a={(p,r,h) for p,r,h,z,c in lab if z==2 and c}
b={(int(x['p']),int(x['r']),int(x['n_mod_r'])) for x in clock if x['component']=='2' and int(x['p'])<=999983}
assert a==b;print('eligible class-2 cross-check',len(a),'PASS')
for name,rr,header in [('classified_raw.csv',lab,['p','r','h','split_class','eligible']),('first_pair_square_hits.csv',sqrows,['p','r','h','n','valuation','eligible','lift_type'])]:
 with (out/name).open('w') as f:w=csv.writer(f);w.writerow(header);w.writerows(rr)
import pandas as pd
n=np.arange(1,N+1)
pd.DataFrame({'n':n,'first_pair_distinct':distinct[0],'first_pair_weighted':odd,'first_pair_eligible':elig[0],'first_pair_hits':hits[0]}).to_csv(out/'first_pair_signs.csv.gz',index=False,compression='gzip')
# Exact complete cases.
PS={x['n']:list(map(int,x['primes'])) for x in json.loads(Path('data/factorizations.json').read_text())['entries'] if x['orbit']=='nP' and x['status']=='complete'}
def add(A,B):
 if A is None:return B
 if B is None:return A
 x,y=A;u,v=B
 if x==u and y==-v:return None
 l=(v-y)/(u-x) if x!=u else (3*x*x-4*x+2)/(2*y)
 z=l*l+2-x-u;return z,l*(x-z)-y
R=None;P=(Q(1),Q(1));records=[];classes=[(1,1),(1,-1),(-1,1),(-1,-1)]
for n in range(1,max(PS)+1):
 R=add(R,P)
 if n not in PS:continue
 t=1-R[0];u,v=t.numerator,t.denominator;F=u**6-30*u**4*v*v-24*u*u*v**4-v**6
 assert abs(F)==prod(PS[n]);assert len(set(PS[n]))==len(PS[n])
 count=collections.Counter();eligible=collections.Counter();C=S=E=1;e23=0
 for p in PS[n]:
  z=u*pow(v,-1,p)%p;assert D(z)%p==0
  ep=chi(2*z*(1-z*z),p);E*=ep
  if p==23:e23+=1;continue
  d,b=chi(69,p),chi(B(z),p);count[d,b]+=1;eligible[d,b]+=ep==1;C*=d;S*=b
 rr=tuple(count[c] for c in classes);qq=tuple(eligible[c] for c in classes);sign=(-1)**rr[1]
 row=(n,*rr,*qq,C,S,E,1 if F>0 else -1,e23,sign,5**rr[1]);records.append(row);print('full',row)
with (out/'complete_cases.csv').open('w') as f:
 w=csv.writer(f);w.writerow(['n','count_++','count_+-','count_-+','count_--','eligible_++','eligible_+-','eligible_-+','eligible_--','C','S','epsilon','F_sign','e23','first_pair_sign','integer_zeta_coefficient']);w.writerows(records)
