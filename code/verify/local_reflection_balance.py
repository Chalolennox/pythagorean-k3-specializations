#!/usr/bin/env python3
"""Check exact reflection balance at p=7 mod 12, index 2, in 30m archive.
Stdlib only. Index determined by the unique multiple of r in the Hasse interval.
This is a replay of archived hit counts, not an independent prime scan.
"""
import argparse, hashlib, math, zipfile
from collections import Counter

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('archive'); a=ap.parse_args(); rows=[]
    with zipfile.ZipFile(a.archive) as z:
        assert z.testzip() is None
        manifest=[line.split() for line in z.read('SHA256SUMS.txt').decode().splitlines() if line.strip()]
        for sha,name in manifest:
            raw=z.read(name); assert hashlib.sha256(raw).hexdigest()==sha,name
            if not name.startswith('parity_hits_'): continue
            for l in raw.splitlines():
                p,r,ne,*v=map(int,l.split()); e=set(v[:ne]); nj=v[ne]; j=set(v[ne+1:])
                assert len(e)==ne and len(j)==nj and not e&j and ne+nj>0
                h=math.isqrt(4*p); lo=(p+1-h+r-1)//r; hi=(p+1+h)//r
                assert 1<=lo<=hi
                rows.append((p,r,ne,nj,lo,hi))
    rows.sort(); assert len(rows)==len({x[0] for x in rows})
    print('PASS manifest entries',len(manifest),'unique active primes',len(rows))
    def mass(rs,k):return math.fsum(v[k]/v[1] for v in rs)
    def certified(v):return v[0]%12==7 and v[4]==v[5]==2
    sel=[v for v in rows if certified(v)]
    assert all(v[2]==v[3] for v in sel)
    print('PASS exact local balance, Hasse-certified index 2:',len(sel))
    print('window L B all-active certified-active eligible-classes ineligible-classes eligible-mass ineligible-mass share-of-combined-coverage')
    for L,B in [(0,200000),(0,1000000),(0,5000000),(0,10000000),(0,30000000),(200000,30000000),(1000000,30000000),(10000000,30000000)]:
        x=[v for v in rows if L<v[0]<=B]; y=[v for v in x if certified(v)]; E=mass(y,2); J=mass(y,3); total=mass(x,2)+mass(x,3)
        print(L,B,len(x),len(y),sum(v[2] for v in y),sum(v[3] for v in y),f'{E:.12f}',f'{J:.12f}',f'{(E+J)/total:.9f}')
    print('above 200k, by residue mod12 and exact index2 or remainder: active/equal/E/J/signed mass')
    for c in [1,5,7,11]:
        for idx in [True,False]:
            x=[v for v in rows if v[0]>200000 and v[0]%12==c and (v[4]==v[5]==2)==idx]
            E,J=mass(x,2),mass(x,3)
            print(c,'index2' if idx else 'remainder',len(x),sum(v[2]==v[3] for v in x),f'{E:.12f}',f'{J:.12f}',f'{J-E:.12f}')
    print('p=7 mod12 remainder: equal',sum(v[2]==v[3] for v in rows if v[0]%12==7 and not certified(v)))
    print('PASS finite replay. Exact equality theorem requires actual index2, not merely p/r near 2.')
if __name__=='__main__': main()
