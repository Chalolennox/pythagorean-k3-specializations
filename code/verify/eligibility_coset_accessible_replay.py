#!/usr/bin/env python3
"""Replay actual accessible reflection-pair balance; requires reflection_higher_index.py."""
import sys,math,zipfile,hashlib
from collections import defaultdict,Counter
from reflection_higher_index import mul,chi

def main():
    seen=set(); triples=Counter(); stats=defaultdict(lambda:[0,0.,0.,0.,0.]); windows=defaultdict(lambda:[0.,0.,0.,0.])
    with zipfile.ZipFile(sys.argv[1]) as z:
        assert z.testzip() is None
        manifest=[l.split() for l in z.read('SHA256SUMS.txt').decode().splitlines() if l.strip()]
        for sha,name in manifest:
            raw=z.read(name);assert hashlib.sha256(raw).hexdigest()==sha,name
            if not name.startswith('parity_hits_'):continue
            for line in raw.splitlines():
                p,r,ne,*s=map(int,line.split());E=set(s[:ne]);nj=s[ne];J=set(s[ne+1:]);assert len(E)==ne and len(J)==nj and not E&J and p not in seen;seen.add(p)
                by=defaultdict(list)
                for S,c in ((E,1),(J,-1)):
                    for k in S:
                        assert (-k)%r in S and k!=r-k
                        if k>r-k:continue
                        x,y=mul((1,1),k,p);t=(1-x)%p
                        assert y and (t**6-30*t**4-24*t*t-1)%p==0 and chi(2*t*(1-t*t),p)==c
                        by[t*t%p].append((t,c))
                assert len(by)<=3 and sum(map(len,by.values()))*2==ne+nj
                for v in by.values():
                    assert len(v)<=2
                    if len(v)==2:assert (v[0][0]+v[1][0])%p==0 and v[0][1]*v[1][1]==chi(-1,p)
                if len(by)==3:
                    ts=[min(v)[0] for v in by.values()];gs=[min(v)[1] for v in by.values()];u=math.prod(ts)%p
                    assert u in (1,p-1) and math.prod(gs)==chi(-432*u,p)
                    triples[(p%12,math.prod(gs),tuple(sorted(map(len,by.values()))))]+=1
                w=[2*sum(c for t,c in v) for v in by.values()];k=sum(v!=0 for v in w);m=ne+nj;d=nj-ne;assert d==-sum(w)
                refl=sum(2*len(v) for v in by.values() if sum(c for t,c in v)==0)
                cross=m-refl-abs(d);assert cross>=0 and cross%4==0
                v=stats[p%12,k];v[0]+=1
                for i,q in enumerate((m,refl,cross,d),1):v[i]+=q/r
                for L in (0,200000,1000000,10000000):
                    if p>L:
                        for i,q in enumerate((m,refl,cross,d)):windows[L][i]+=q/r
    print('PASS archive entries',len(manifest),'unique active primes',len(seen))
    print('PASS triple product identities at',sum(triples.values()),'primes')
    print('triple patterns residue, product chi (least accessible root in each pair), multiplicities, count:')
    for k,v in sorted(triples.items()):print(*k,v)
    print('residue residual-nonzero-pairs primes mass reflmass crossmass signed')
    for k,v in sorted(stats.items()):print(*k,v[0],*[f'{x:.12f}' for x in v[1:]])
    print('L total reflection cross-pair signed reflection-share cross-share combined-share')
    for L,z in sorted(windows.items()):print(L,*[f'{x:.12f}' for x in (*z,z[1]/z[0],z[2]/z[0],(z[1]+z[2])/z[0])])
    print('PASS finite diagnostic; no conditional uniformity assertion')
if __name__=='__main__':main()
