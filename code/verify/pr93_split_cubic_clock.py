"""Replay the split-cubic raw support and p^2-interference audit.
Run from repository root with the earlier prime-clock CSVs in data_root.
The C++ scanner is the archived BSGS scanner with two explicit substitutions.
"""
from pathlib import Path
from fractions import Fraction as F
from math import gcd
import subprocess, sys
import pandas as pd
base=Path(sys.argv[1] if len(sys.argv)>1 else '/mnt/data')
out=base/'split_cubic_clock';out.mkdir(exist_ok=True,parents=True)
src=Path('code/verify/pr93_companion_cutoff_bsgs.cpp').read_text()
assert 'if(eligible(u)){' in src and 'label(u)}' in src
src=src.replace('if(eligible(u)){','if(chi(69%p)==1){').replace('label(u)}','eligible(u)?1:0}')
(out/'scan.cpp').write_text(src)
subprocess.run(['g++','-O3',str(out/'scan.cpp'),'-o',str(out/'scan')],check=True)
with (out/'raw.csv').open('w') as f:subprocess.run([str(out/'scan'),'999983'],stdout=f,check=True)
raw=pd.read_csv(out/'raw.csv')
assert len(raw)==11918 and raw.p.nunique()==3831
rows=pd.concat([pd.read_csv(base/'companion_extension/replay_200k.csv'),pd.read_csv(base/'companion_extension/shell_2m.csv')]);rows=rows[rows.p<=999983]
assert set(map(tuple,raw[raw.component==1][['p','r','n_mod_r']].to_numpy()))==set(map(tuple,rows[rows.component!=1][['p','r','n_mod_r']].to_numpy()))
q=17;clock=547;A=510;a,b=163,463
assert a%30==b%30 and a%51==10 and b%51 not in (10,41)
assert set(raw[raw.p==clock].n_mod_r)=={10,41} and (raw[raw.p==clock].component==1).all()
assert all((t**6-30*t**4-24*t*t-1)%17 for t in range(17))
def duty(h,r,z):
 g=gcd(A,r);return F(g,r) if (z-h)%g==0 else F(0)
s=raw[(raw.r%q==0)&(raw.p!=clock)]
u=[sum((duty(int(h),int(r),z) for p,r,h,c in s.itertuples(index=False,name=None)),F(0)) for z in (a,b)]
print('split raw interacting primes/hits',s.p.nunique(),len(s))
print('split other raw duties',list(map(float,u)),float(sum(u)))
def xy(n,p):
 m=p*p
 def dbl(P):
  x,z=P;return ((x*x-2*z*z)**2%m,4*x*z*(x*x-2*x*z+2*z*z)%m)
 def add(P,Q):
  x,z=P;y,w=Q;return ((x*y-2*z*w)**2%m,(x*w-y*z)**2%m)
 P,Q=(1,0),(1,1)
 for bit in bin(n)[2:]:
  C=add(P,Q)
  if bit=='0':P,Q=dbl(P),C
  else:P,Q=C,dbl(Q)
  assert gcd(gcd(*P),p)==gcd(gcd(*Q),p)==1
 return P
def sext(n,p):
 m=p*p;x,z=xy(n,p);t=(z-x)%m
 return (t**6-30*t**4*z*z-24*t*t*z**4-z**6)%m
trans=rows[(rows.component==1)&(rows.r%q==0)];v=[F(0),F(0)];lift=[]
for p,r,h,c in trans.itertuples(index=False,name=None):
 p,r,h=map(int,(p,r,h));d0=sext(h,p);d1=sext(h+r,p);assert d0%p==d1%p==0
 def unitF(n):
  m=p*p;x,z=xy(n,p);assert z%p;t=(1-x*pow(z,-1,m))%m
  return (t**6-30*t**4-24*t*t-1)%m//p
 a0,a1,a2=map(unitF,(h,h+r,h+2*r));slope=(a1-a0)%p;assert (a2-a1)%p==slope
 if slope:
  hh=h+r*((-a0*pow(slope,-1,p))%p);rr=r*p;assert sext(hh,p)==0
 elif a0==0:hh,rr=h,r
 else:continue
 for i,z in enumerate((a,b)):v[i]+=duty(hh,rr,z)
 lift.append((p,r,h,hh,rr,int(bool(slope))))
print('trans eligible interacting',trans.p.nunique(),len(trans),'square duties',list(map(float,v)),float(sum(v)),'exceptional',sum(not x[-1] for x in lift))
D=sum(u)+sum(v)
assert D<F(118214,10**7)
print('combined duty',float(D))
pd.DataFrame(lift,columns=['p','r','h','lift_h','lift_r','regular']).to_csv(out/'transposition_lifts.csv',index=False)
