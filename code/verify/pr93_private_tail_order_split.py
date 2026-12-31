"""Replay order stratification on the existing fixed-cutoff dataset.
Usage: python pr93_private_tail_order_split.py /path/to/data_root
Input paths match the chat reproduction bundle; all prime hits <=999983 only.
"""
import numpy as np,pandas as pd
from pathlib import Path
import sys
base=Path(sys.argv[1] if len(sys.argv)>1 else '/mnt/data')
d=pd.read_csv(base/'companion_cutoff_999983.csv.gz')
rows=pd.concat([pd.read_csv(base/'companion_extension/replay_200k.csv'),pd.read_csv(base/'companion_extension/shell_2m.csv')]);rows=rows[rows.p<=999983]
N=len(d);g=d.real_sign_d.to_numpy();w=d.original_sign_p_le_999983.to_numpy();n=d.n.to_numpy();assert np.array_equal(n,np.arange(1,N+1))
thresholds=[0,100,1000,10000,100000,1000000]
counts=np.zeros((len(thresholds),N,3),dtype=np.int16)
for p,r,j,c in rows.itertuples(index=False,name=None):
    for z,R in enumerate(thresholds):
        if r>R:counts[z,j-1::r,c-1]+=1
assert np.array_equal(counts[0],d.iloc[:,3:6].to_numpy())
hi=1-2*(counts.sum(axis=2)%2).astype(np.int8)
assert np.array_equal(hi[0],w)
res=[];components=[];gaps=[120,3360,55440]
for k in gaps:
    ix=np.flatnonzero((n[:-k]%2==1)&(g[:-k]==-1));j=ix+k;assert (g[j]==1).all();assert not np.intersect1d(ix,j).size
    shared=np.zeros((len(thresholds),N-k),dtype=np.int16)
    for p,rr in rows.groupby('p',sort=False):
        r=int(rr.r.iloc[0]);hs=set(rr.n_mod_r.astype(int));assert rr.r.nunique()==1
        for h in hs:
            if (h+k)%r in hs:
                for z,R in enumerate(thresholds):
                    if r>R:shared[z,h-1::r]+=1
    for z,R in enumerate(thresholds):
        ha=hi[z,ix];hb=hi[z,j];H=ha*hb;M=w[ix]*w[j]*H;actual=w[ix]*w[j]
        sh=shared[z,ix];private=sh==0
        hits=counts[z,ix].sum(1)+counts[z,j].sum(1)
        assert (hits>=2*sh).all()
        ma=(M==1);hd=(H==-1);agree=(actual==1)
        a=int(ma.sum());b=int(hd.sum());cnt=len(ix)
        res.append(dict(gap=k,order_threshold=R,pairs=cnt,private_pairs=int(private.sum()),shared_pairs=int((~private).sum()),shared_prime_incidence=int(sh.sum()),high_agree=int((H==1).sum()),mid_agree=a,high_disagree=b,full_agree=int(agree.sum()),private_high_agree=int(((H==1)&private).sum()),private_full_agree=int((agree&private).sum()),both_high_hit=int(((counts[z,ix].sum(1)>0)&(counts[z,j].sum(1)>0)).sum()),no_high_hit=int((hits==0).sum()),private_hit_count=int((hits-2*sh).sum()),union_bound=max(0,a-b),private_union_bound=max(0,int((ma&private).sum())-int((hd&private).sum()))))
        for c in range(3):
            ca=counts[z,ix,c];cb=counts[z,j,c];components.append(dict(gap=k,order_threshold=R,component=c+1,pairs=cnt,source_hits=int(ca.sum()),target_hits=int(cb.sum()),source_odd=int((ca%2).sum()),target_odd=int((cb%2).sum()),pair_odd=int(((ca+cb)%2).sum())))
    print('gap',k,'pairs',len(ix))
    print(pd.DataFrame(res)[lambda t:t.gap==k][['order_threshold','private_pairs','high_disagree','mid_agree','full_agree','private_full_agree','no_high_hit','union_bound','private_union_bound']].to_string(index=False))
out=Path(__file__).parent;pd.DataFrame(res).to_csv(out/'order_split.csv',index=False);pd.DataFrame(components).to_csv(out/'components.csv',index=False)
