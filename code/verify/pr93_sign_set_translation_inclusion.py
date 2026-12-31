"""Fixed-cutoff sign-set translation diagnostic; no new prime scan."""
from pathlib import Path
from math import lcm
import sys
import numpy as np,pandas as pd
base=Path(sys.argv[1] if len(sys.argv)>1 else '/mnt/data')
d=pd.read_csv(base/'companion_cutoff_999983.csv.gz');n=d.n.to_numpy();g=d.real_sign_d.to_numpy();w=d.original_sign_p_le_999983.to_numpy();v=d.companion_sign_p_le_999983.to_numpy();N=len(n)
assert np.array_equal(n,np.arange(1,N+1));odd=n%2==1
assert np.all(v[odd]==w[odd]*g[odd])
print('odd positive counts',np.sum(w[odd]==1),np.sum(v[odd]==1),np.sum((v[odd]==1)&(w[odd]==1)),np.sum(g[odd]==-1))
rows=pd.concat([pd.read_csv(base/'companion_extension/replay_200k.csv'),pd.read_csv(base/'companion_extension/shell_2m.csv')]);rows=rows[rows.p<=999983];assert len(rows)==11894
ell=np.where(np.isin(n%338,[67,271]),-1,1);J=np.zeros(N,dtype=np.int16);W=np.ones(N,dtype=np.int8)
for p,r,h,c in rows.itertuples(index=False,name=None):
    W[h-1::r]*=-1
    if p!=631 and r%169==0:J[h-1::r]+=1
assert np.array_equal(W,w)
S=10**36;theta=295679873525343671087845236259204207
out=[]
for T,k0,k1 in [(4,36504,72384),(6,182520,167700)]:
    K=lcm(26,*range(1,T+1));assert k0%K==k1%K==0 and k0%338==0 and k1%338==52
    for k in [k0,k1]:
        q=k*theta%S;assert 48*S<100*(q-k)<100*(q+k)<52*S
    a=np.flatnonzero((ell[:N-max(k0,k1)]==-1)&(g[:N-max(k0,k1)]==-1));b=a+k0;c=a+k1
    assert (g[b]==1).all() and (g[c]==1).all() and (ell[b]==-1).all() and (ell[c]==1).all()
    assert (J[a]==0).all() and (J[b]==0).all() and (J[c]==0).all()
    assert len(np.unique(np.r_[a,b,c]))==3*len(a)
    wa=w[a];wb=w[b];wc=w[c]
    orig=wa==1;comp=wa==-1;assert (v[a]==-wa).all()
    hit0=orig&(wb==1);hit1=comp&(wc==1);selected=hit0|hit1
    row=dict(T=T,k0=k0,k1=k1,source_count=len(a),original_positive=int(orig.sum()),companion_positive=int(comp.sum()),original_translated_joint=int(hit0.sum()),companion_translated_joint=int(hit1.sum()),selected_joint=int(selected.sum()),either_target_joint=int(((wb==1)|(wc==1)).sum()),both_target_negative=int(((wb==-1)&(wc==-1)).sum()),target_pair_reverse=int((wb!=wc).sum()))
    out.append(row);print(row)
    for k in [k0,k1]:
        i=np.arange(0,N-k,2);j=i+k
        ab=np.sum((w[i]==1)&(v[j]==-1));ba=np.sum((v[i]==1)&(w[j]==-1));print('unrestricted defects',k,len(i),ab,ba)
pd.DataFrame(out).to_csv(Path(__file__).with_name('translation_inclusion.csv'),index=False)
