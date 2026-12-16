"""Stdlib-only Hilbert reciprocity certificate at 4P.
Replay: python3 code/verify/pr93_common_selmer_4p_dual.py
Requires the preceding pr93_common_selmer_4p.py certificate, not a Selmer engine.
"""
from pathlib import Path
from runpy import run_path
from math import gcd,isqrt
import sys
base=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('pr93_common_selmer_4p.py')
d=run_path(str(base))
P,loc,lv,norm,insert,ws,cc,cn=(d[k] for k in ('P','loc','lv','norm','insert','ws','cc','cn'))

def full(A,B,C,N):
 z=off=0
 for p in P:
  J,R,w,vs=loc[p];z|=lv(A,B,C,N,p,R,w)<<off
  off+=9 if p==2 else 6 if w is None else 2
 return z

def pair(x,y):
 z=0
 for p in P:
  J,R,w,vs=loc[p];bits=3 if p==2 else 2;n=3 if w is None else 1
  for j in range(n):
   a=x&((1<<bits)-1);b=y&((1<<bits)-1);x>>=bits;y>>=bits
   e=a&1;f=b&1;u=(a>>1)&1;v=(b>>1)&1
   if p==2:z^=u*v^e*((b>>2)&1)^f*((a>>2)&1)
   elif n==3:z^=e*v^f*u^((p%4==3)*e*f)
   else:z^=e*v^f*u
 assert x==y==0
 return z

# Ten old and six additional classes in H_Sigma, even valuations outside Sigma.
new=[(-34151,1,-39825022491280),(-6050,1,-220818286150),(-2903,1,-24324836464),(-2769,1,-21111723360),(-1647,1,-4522064736),(104,1,-324189320)]
basis={};obs={}
for i,(A,B,N) in enumerate([(a,b,n) for a,b,n,_,_ in ws]+new):
 assert gcd(A,B)==1 and N==norm(A,B,0)
 T=abs(N)
 for p in P:
  while T%p==0:T//=p
 assert isqrt(T)**2==T
 assert insert(basis,full(A,B,0,N))
 assert insert(obs,d['ob'](A,B,0,N))
 if i>=10:print('additional',A,B,N,'outside square root',isqrt(T),'local mask',full(A,B,0,N),'obstruction',d['ob'](A,B,0,N))
assert len(obs)==16
c=full(*cc,cn);assert c and d['ob'](*cc,cn)==0 and insert(basis,c)
assert len(basis)==17
assert all(pair(x,y)==0 for x in basis.values() for y in basis.values())
Jbase=[];off=0;half=0
for p in P:
 J,R,w,vs=loc[p];localb={}
 for j in sorted(J):
  if insert(localb,j):Jbase.append(j<<off)
 bits=9 if p==2 else 6 if w is None else 2
 assert (c>>off)&((1<<bits)-1) in J
 off+=bits;half+=3 if p==2 else 2 if w is None else 1
assert half==18 and len(Jbase)==14
pb={}
for j in Jbase:insert(pb,sum(pair(j,w)<<i for i,w in enumerate(basis.values())))
assert len(pb)==13
print('local ambient dimension',2*half,'common local dimension',len(Jbase))
print('global witness localization rank',len(basis),'obstruction rank',len(obs))
print('pairing rank',len(pb),'annihilator in common local space',len(Jbase)-len(pb))
print('PASS: reduced common Selmer is isomorphic to Cl(O_{A,Sigma})[2] as F2-spaces')
