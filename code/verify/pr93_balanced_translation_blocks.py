"""Balanced sixteen-destination matching at the unchanged cutoff 999983.
Usage: python pr93_balanced_translation_blocks.py [data_root]
"""
from pathlib import Path
import sys
import numpy as np,pandas as pd
from math import lcm,gcd
base=Path(sys.argv[1] if len(sys.argv)>1 else '/mnt/data')
d=pd.read_csv(base/'companion_cutoff_999983.csv.gz')
n=d.n.to_numpy();g=d.real_sign_d.to_numpy();w=d.original_sign_p_le_999983.to_numpy();v=d.companion_sign_p_le_999983.to_numpy();N=len(n)
rows=pd.concat([pd.read_csv(base/'companion_extension/replay_200k.csv'),pd.read_csv(base/'companion_extension/shell_2m.csv')]);rows=rows[rows.p<=999983]
assert len(rows)==11894
ell=np.where(np.isin(n%338,[67,271]),-1,1);J=np.zeros(N,dtype=np.int16);W=np.ones(N,dtype=np.int8)
for p,r,h,c in rows.itertuples(index=False,name=None):
    W[h-1::r]*=-1
    if p!=631 and r%169==0:J[h-1::r]+=1
assert np.array_equal(W,w)
assert (v[n%2==1]==w[n%2==1]*g[n%2==1]).all()
S=10**36;theta=295679873525343671087845236259204207
js=[1,2,3,5,8,10,11,12]
# Source I=(.48,.52). The entire image avoids outer negative-G arcs.
def pick(K):
    ks0=[];cs=[];ks1={}
    for k in range(K,500001,K):
        q=k*theta%S;c=(q+S//2)%S
        lo=c-S//50-k;hi=c+S//50+k
        if lo<=0 or hi>=S:continue
        if any(hi>=a*S//1000 and lo<=b*S//1000 for a,b in [(201,205),(464,536),(795,799)]):continue
        if k%338==0 and len(ks0)<8 and all(abs(c-old)>S*41//1000 for old in cs):ks0.append(k);cs.append(c)
        if k%338 in [26*j for j in js] and k%338 not in ks1:ks1[k%338]=k
        if len(ks0)==len(ks1)==8:return ks0+[ks1[26*j] for j in js]
    raise RuntimeError((K,len(ks0),len(ks1)))
phase=np.fromiter(((int(i)*theta)%S for i in n),dtype=object,count=N)
src=np.fromiter((480*S<1000*(q-int(i)) and 1000*(q+int(i))<520*S for q,i in zip(phase,n)),dtype=bool,count=N)&(ell==-1)
assert (g[src]==-1).all()
results=[];shiftrows=[];hist=[]
for T in [4,6,8]:
    K=lcm(26,*range(1,T+1))
    try:ks=pick(K)
    except RuntimeError as e:print('not found',T,e);continue
    print('T',T,'gaps',ks)
    a=np.flatnonzero(src[:N-max(ks)]);b=a[:,None]+np.array(ks)[None,:]
    assert len(np.unique(np.r_[a,b.flatten()]))==17*len(a)
    assert (g[b]==1).all() and (J[b]==0).all() and (J[a]==0).all()
    assert (ell[b[:,:8]]==-1).all() and (ell[b[:,8:]]==1).all()
    x=(w[b]==1);plus=x.sum(1);selected=np.where(w[a,None]==1,x[:,:8],x[:,8:]);count=selected.sum(1)
    assert not (rows.r<=T).any()
    z=w[b]*ell[b];imbalance=np.abs(z.sum(1))//2
    assert (plus>=imbalance).all() and ((16-plus)>=imbalance).all()
    row=dict(imbalance_bound=int(imbalance.sum()),tail_negative=int((z==-1).sum()),nonbalanced_blocks=int((imbalance>0).sum()),T=T,sources=len(a),max_gap=max(ks),any_joint=int((plus>0).sum()),total_joint=int(plus.sum()),assigned_any=int((count>0).sum()),assigned_joint=int(count.sum()),all_negative=int((plus==0).sum()),min_residual_negative=8*len(a),all_negative_assigned=int((count==0).sum()))
    print(row,'hist',np.bincount(plus,minlength=17));results.append(row)
    shiftrows.extend(dict(T=T,group=0 if i<8 else 1,slot=i,gap=k) for i,k in enumerate(ks))
    hist.extend(dict(T=T,joint_count=i,blocks=int(vv)) for i,vv in enumerate(np.bincount(plus,minlength=17)))
out=Path(__file__).parent
pd.DataFrame(results).to_csv(out/'summary.csv',index=False);pd.DataFrame(shiftrows).to_csv(out/'gaps.csv',index=False);pd.DataFrame(hist).to_csv(out/'histogram.csv',index=False)
