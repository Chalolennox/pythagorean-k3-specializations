import pandas as pd,numpy as np
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import sys
base=Path(sys.argv[1] if len(sys.argv)>1 else '/mnt/data')
d=pd.read_csv(base/'companion_cutoff_999983.csv.gz');n=d.n.to_numpy();g=d.real_sign_d.to_numpy();w=d.original_sign_p_le_999983.to_numpy()
rows=pd.concat([pd.read_csv(base/'companion_extension/replay_200k.csv'),pd.read_csv(base/'companion_extension/shell_2m.csv')]);rows=rows[rows.p<=999983];rr=rows[rows.r%169==0]
assert rr.p.nunique()==30 and len(rr)==72
L=np.where(np.isin(n%338,[67,271]),-1,1);T=w*L;other=np.zeros(len(n),dtype=np.int8)
for p,r,j,c in rr[rr.p!=631].itertuples(index=False,name=None):other[j-1::r]+=1
assert np.count_nonzero(other)==other.sum()==1282
for a in [2,11]:
    for s in [1,-1]:
        c=(n%2==1)&(n%13==a)&(g==s);m=c&(L==-1);p=c&(L==1)
        dm=F(int(T[m].sum()),int(m.sum()));dp=F(int(T[p].sum()),int(p.sum()));D=abs(dm-dp)
        print(a,s,int(m.sum()),int(p.sum()),float(dm),float(dp),float(D),float((1-D/2)/13),int((other[c]>0).sum()))
    h=next(i for i in range(26) if i%2 and i%13==a);j=67 if a==2 else 271
    A=M=F(0)
    for p,r,k,c in rr[rr.p!=631].itertuples(index=False,name=None):
        q=gcd(r,26)
        if (h-k)%q==0:A+=F(q,r)
        q=gcd(r,338)
        if (j-k)%q==0:M+=F(q,r)
    P=(13*A-M)/12
    assert A==F(573707,317338515) and M==0 and P==F(573707,292927860)
    print('finite CRT duty',a,A,M,P)
# Independent exact x-only ladder replay.
from functools import lru_cache
@lru_cache(None)
def x(n):
    if n==1:return F(1)
    a=x(n//2)
    if n%2==0:return (a*a-2)**2/(4*a*(a*a-2*a+2))
    b=x(n//2+1);return (a*b-2)**2/(a-b)**2
u,v=F(1),F(1)
for j in range(1,41):
    assert u==x(j)
    l=(3*u*u-4*u+2)/(2*v) if j==1 else (v-1)/(u-1)
    u,v=l*l+1-u,l*(u-(l*l+1-u))-v
print('x only 40 PASS')
