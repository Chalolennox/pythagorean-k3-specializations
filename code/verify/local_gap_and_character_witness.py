#!/usr/bin/env python3
"""Replay all-population gap exceptions and independently verify a split witness.
Requires SymPy and the archived modular_parity_dynamics.py.
Archive integrity is checked; no claim of independent 30m prime scan.
"""
import argparse, hashlib, zipfile
from sympy import symbols, rem, Poly, isprime, sqrt_mod
from modular_parity_dynamics import hit_classes


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('archive'); a=ap.parse_args()
    gaps=(1,2,3,4,5,6,12); hits={k:[] for k in gaps}; seen=set()
    with zipfile.ZipFile(a.archive) as z:
        assert z.testzip() is None
        manifest=[line.split() for line in z.read('SHA256SUMS.txt').decode().splitlines() if line.strip()]
        for sha,name in manifest:
            raw=z.read(name); assert hashlib.sha256(raw).hexdigest()==sha,name
            if not name.startswith('parity_hits_'):continue
            for line in raw.splitlines():
                p,r,ne,*v=map(int,line.split()); e=set(v[:ne]); nj=v[ne]; j=set(v[ne+1:]); S=e|j
                assert len(e)==ne and len(j)==nj and not e&j and p not in seen
                seen.add(p)
                for k in gaps:
                    if S & {(h+k)%r for h in S}:hits[k].append(p)
                if p==320521:assert (r,e,j)==(13318,{1572,11746},set())
    print('PASS archive hashes',len(manifest),'active primes',len(seen))
    for k in gaps:print('gap',k,sorted(hits[k]))
    assert not hits[2] and not hits[3]
    t=symbols('t'); D=t**6-30*t**4-24*t*t-1
    assert rem((t*(26+29*t*t-t**4))**2-27*(t**4-1),D,t)==0
    print('PASS exact sextic identity')
    p=320521; assert isprime(p)
    roots=sorted(a for a in range(p) if (a**6-30*a**4-24*a*a-1)%p==0)
    assert len(roots)==6
    points=set()
    for a in roots:
        g=2*a*(1-a*a)%p;x=(1-a)%p
        assert pow(g,(p-1)//2,p)==1
        ys=sqrt_mod(x*(1+a*a)%p,p,all_roots=True)
        assert len(ys)==2 and all(ys)
        points.update((x,int(y)) for y in ys)
    assert len(points)==12
    r,S=hit_classes(p,points)
    assert (r,S)==(13318,{1572,11746})
    print('PASS completely split candidate/eligibility witness',p,'roots',roots,'order',r,'hits',sorted(S))
    print('PASS finite archive replay and independent local witness')
if __name__=='__main__':main()
