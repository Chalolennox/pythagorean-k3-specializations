"""Exact finite CRT and same-sector matching replay. No prime cutoff changes."""
import numpy as np,pandas as pd
from fractions import Fraction as F
from math import gcd,lcm
from pathlib import Path
import sys
base=Path(sys.argv[1] if len(sys.argv)>1 else '/mnt/data')
rows=pd.concat([pd.read_csv(base/'companion_extension/replay_200k.csv'),pd.read_csv(base/'companion_extension/shell_2m.csv')]);rows=rows[(rows.p<=999983)&(rows.r%169==0)&(rows.p!=631)]
zeros=[]
for u in range(13):
    a=[sum((F(gcd(338,r),r) for p,r,j,c in rows.itertuples(index=False,name=None) if (h+26*u-j)%gcd(338,r)==0),F(0)) for h in [67,271]]
    if not any(a):zeros.append(u)
    print(u,*a)
assert zeros==[0,1,2,3,5,8,10,11,12]
d=pd.read_csv(base/'companion_cutoff_999983.csv.gz');n=d.n.to_numpy();G=d.real_sign_d.to_numpy();w=d.original_sign_p_le_999983.to_numpy();ell=np.where(np.isin(n%338,[67,271]),-1,1);J=np.zeros(len(n),dtype=np.int8)
for p,r,h,c in rows.itertuples(index=False,name=None):J[h-1::r]+=1
assert np.all(J[ell==-1]==0)
S=10**36;theta=295679873525343671087845236259204207
for T,k in [(6,35880),(8,185640)]:
    assert k%lcm(26,*range(1,T+1))==0 and k%338!=0
    q=k*theta%S;dist=min(q,S-q)/S
    ix=np.flatnonzero((ell[:-k]==-1)&(G[:-k]==1)&(G[k:]==1)&(J[k:]==0));j=ix+k
    assert np.all(ell[j]==1) and not np.intersect1d(ix,j).size
    opp=np.count_nonzero(w[ix]!=w[j]);both=np.count_nonzero((w[ix]==1)&(w[j]==1))
    print(T,k,dist,len(ix),opp,both,len(ix)-opp-both)
