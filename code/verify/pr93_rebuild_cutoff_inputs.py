"""Build PR93 finite-cutoff replay inputs from the archived BSGS scanner.
Requires Python 3, numpy, pandas and g++ (C++17); no GMP or SymPy.
Run from any directory: python code/verify/pr93_rebuild_cutoff_inputs.py DATA_ROOT
Output is a generated finite model only, not full arithmetic root numbers.
Not in default CI. The real phase uses the rational enclosures of §§94–95.
"""
from pathlib import Path
from fractions import Fraction as F
import subprocess, sys, time
import numpy as np
import pandas as pd

def build(base, scanner):
    start=time.monotonic();base.mkdir(parents=True,exist_ok=True)
    ext=base/'companion_extension';ext.mkdir(exist_ok=True)
    exe=base/'pr93_bsgs'
    subprocess.run(['g++','-O3','-std=c++17',str(scanner),'-o',str(exe)],check=True)
    with (base/'clocks.csv').open('w') as f:
        subprocess.run([str(exe.resolve()),'999983'],stdout=f,check=True)
    rows=pd.read_csv(base/'clocks.csv')
    assert len(rows)==11894 and rows.p.nunique()==5123
    assert not rows.duplicated(['p','r','n_mod_r']).any()
    rows[rows.p<=200000].to_csv(ext/'replay_200k.csv',index=False)
    # Historical filename: deliberately contains ONLY the part <=999983.
    rows[rows.p>200000].to_csv(ext/'shell_2m.csv',index=False)
    N=1000000;S=10**36;theta=295679873525343671087845236259204207
    scale=lambda s:int(F(s)*S)
    a=tuple(map(scale,['.03587063493298','.03587063493362']))
    b=tuple(map(scale,['.20176336024287','.20176336024333']))
    c=tuple(map(scale,['.20432012647449','.20432012647489']))
    arcs=[(b,c),((S//2-a[1],S//2-a[0]),(S//2+a[0],S//2+a[1])),((S-c[1],S-c[0]),(S-b[1],S-b[0]))]
    G=np.ones(N,dtype=np.int8)
    for i in range(1,N+1):
        q=i*theta%S
        for (l0,l1),(r0,r1) in arcs:
            if q+i<l0 or q-i>r1:continue
            assert q-i>l1 and q+i<r0,('ambiguous real sign',i)
            G[i-1]=-1;break
    n=np.arange(1,N+1);M4=G*np.where(n%2==1,1,-1)
    assert N<12930364 # before the first exceptional correction
    counts=np.zeros((N,3),dtype=np.int16)
    for p,r,h,j in rows.itertuples(index=False,name=None):
        counts[h-1::r,j-1]+=1
    W=1-2*(counts.sum(axis=1)%2);V=W*M4
    d=pd.DataFrame({'n':n,'real_sign_d':G,'fourth_sign':M4,
        **{f'count_N{i}_p_le_999983':counts[:,i-1] for i in range(1,4)},
        'original_sign_p_le_999983':W,'companion_sign_p_le_999983':V})
    d.to_csv(base/'companion_cutoff_999983.csv.gz',index=False,compression='gzip')
    for k,expected in [(120,(38424,20841,8819,8764,38479)),(3360,(38299,20777,8782,8740,38341)),(55440,(36299,19940,8223,8136,36386))]:
        i=np.flatnonzero((n[:-k]%2==1)&(G[:-k]==-1));j=i+k
        assert (G[j]==1).all() and not np.intersect1d(i,j).size
        a,b=V[i]==1,V[j]==1
        row=(len(i),int((a!=b).sum()),int((a&b).sum()),int((~a&~b).sum()),int(a.sum()+b.sum()))
        assert row==expected and row[-1]==row[1]+2*row[2]
        print('gap',k,'pairs/opposite/++/--/budget',row)
    print('PASS',len(rows),'hit rows',rows.p.nunique(),'primes',N,'indices; seconds',round(time.monotonic()-start,2))

if __name__=='__main__':
    if len(sys.argv)!=2:raise SystemExit('usage: pr93_rebuild_cutoff_inputs.py DATA_ROOT')
    build(Path(sys.argv[1]).resolve(),Path(__file__).with_name('pr93_companion_cutoff_bsgs.cpp'))
