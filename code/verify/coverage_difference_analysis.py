#!/usr/bin/env python3
"""Replay signed coverage from the verified 30m archive (stdlib only).
Run: python coverage_difference_analysis.py parity_cutoff_30m_archive.zip
The archive is assumed complete as certified by its original scan; hashes check
integrity, not completeness. No factorization, no new prime scan. All terms
are defined by exact modular hit counts; sums use math.fsum.
"""
import argparse, hashlib, math, zipfile
from pathlib import Path


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('archive', type=Path)
    a = ap.parse_args()
    with zipfile.ZipFile(a.archive) as z:
        assert z.testzip() is None
        manifest = dict((name, sha) for sha, name in
                        (line.split() for line in z.read('SHA256SUMS.txt').decode().splitlines() if line.strip()))
        rows = []
        for name, sha in manifest.items():
            data = z.read(name)
            assert hashlib.sha256(data).hexdigest() == sha, name
            if not name.startswith('parity_hits_'):
                continue
            for line in data.splitlines():
                p, r, ne, *rest = map(int, line.split())
                e = set(rest[:ne]); nj = rest[ne]; j = set(rest[ne+1:])
                assert len(e) == ne and len(j) == nj and ne+nj > 0
                assert not e & j and all(0 < h < r for h in e | j)
                assert e == {r-h for h in e} and j == {r-h for h in j}
                rows.append((p,r,ne,nj))
    rows.sort()
    assert len(rows) == len({row[0] for row in rows})
    print('PASS archive integrity: all', len(manifest), 'manifest entries; unique active rows',len(rows))
    def totals(xs):
        E=math.fsum(e/r for p,r,e,j in xs); J=math.fsum(j/r for p,r,e,j in xs)
        d=math.fsum((j-e)/r for p,r,e,j in xs)
        absd=math.fsum(abs(j-e)/r for p,r,e,j in xs)
        dp=math.fsum((j-e)/p for p,r,e,j in xs)
        return E,J,d,absd,dp
    marks=[100,1000,10000,200000,1000000,5000000,10000000,20000000,30000000]
    print('cumulative: B E J J-E abs(J-E terms) signed accessible count/p')
    for B in marks:
        print(B,*[f'{v:.12f}' for v in totals([x for x in rows if x[0]<=B])])
    print('bands: L B active dE dJ signed-difference half-loglog-growth relative-imbalance')
    for L,B in zip(marks,marks[1:]):
        xs=[x for x in rows if L<x[0]<=B]; E,J,d,_,_=totals(xs)
        print(L,B,len(xs),*[f'{v:.12f}' for v in (E,J,d,.5*math.log(math.log(B)/math.log(L)),d/(E+J))])
    print('long-band decomposition: L B E J delta absolute-signed-mass signed-count/p E-count J-count')
    for L in [200000,1000000,10000000]:
        xs=[x for x in rows if x[0]>L]; E,J,d,absd,dp=totals(xs)
        print(L,30000000,*[f'{v:.12f}' for v in (E,J,d,absd,dp)],sum(x[2] for x in xs),sum(x[3] for x in xs))
    print('mod8 strata above 200k: class active E J signed-difference relative-imbalance')
    for c in [1,3,5,7]:
        xs=[x for x in rows if x[0]>200000 and x[0]%8==c]; E,J,d,_,_=totals(xs)
        print(c,len(xs),*[f'{v:.12f}' for v in (E,J,d,d/(E+J))])
    print('p/r strata above 200k: lo hi active E J signed-difference relative-imbalance')
    bands=[0,2.5,5,10,20,50,100,200,500,1000,math.inf]
    for lo,hi in zip(bands,bands[1:]):
        xs=[x for x in rows if x[0]>200000 and lo<=x[0]/x[1]<hi]; E,J,d,_,_=totals(xs)
        print(lo,hi,len(xs),*[f'{v:.12f}' for v in (E,J,d,d/(E+J) if E+J else 0)])
    print('largest individual signed terms: p r ne nj (nj-ne)/r')
    for p,r,e,j in sorted(rows,key=lambda x:abs(x[3]-x[2])/x[1],reverse=True)[:12]:
        print(p,r,e,j,f'{(j-e)/r:.12f}')
    print('signed tail excursions: L final minimum at-p maximum at-p')
    for L in [200000,1000000,5000000,10000000,20000000]:
        s=mn=mx=0.; pmin=pmax=L
        for p,r,e,j in rows:
            if p<=L: continue
            s+=(j-e)/r
            if s<mn: mn=s;pmin=p
            if s>mx: mx=s;pmax=p
        print(L,f'{s:.12f}',f'{mn:.12f}',pmin,f'{mx:.12f}',pmax)
    print('PASS: finite signed coverage only; convergence not established.')
if __name__=='__main__': main()
