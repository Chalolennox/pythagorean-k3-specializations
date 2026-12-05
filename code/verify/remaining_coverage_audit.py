#!/usr/bin/env python3
"""Audit residual unmatched coverage, resolving ambiguous Hasse indices by direct point count."""
import argparse, math, hashlib, zipfile
from collections import defaultdict

def read(path):
    seen=set(); rows=[]
    with zipfile.ZipFile(path) as z:
        assert z.testzip() is None
        manifest=[l.split() for l in z.read('SHA256SUMS.txt').decode().splitlines() if l.strip()]
        for sha,name in manifest:
            raw=z.read(name);assert hashlib.sha256(raw).hexdigest()==sha
            if not name.startswith('parity_hits_'):continue
            for line in raw.splitlines():
                p,r,e,*v=map(int,line.split());j=v[e];assert len(v)==e+j+1 and p not in seen;seen.add(p)
                h=math.isqrt(4*p);lo=(p+1-h+r-1)//r;hi=(p+1+h)//r
                rows.append((p,r,e,j,lo,hi))
    print('PASS manifest',len(manifest),'active rows',len(rows),flush=True)
    return sorted(rows)

def count(p):
    # Direct finite field point count by quadratic residue lookup.
    sq=bytearray(p)
    for y in range(1,(p+1)//2):sq[y*y%p]=1
    return 1+sum(1 if (v:=x*(x*x-2*x+2)%p)==0 else 2*sq[v] for x in range(p))

def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('archive');ap.add_argument('--point-limit',type=int,default=600000);a=ap.parse_args()
    rows=read(a.archive);out=[];amb=[];resolved=[]
    for p,r,e,j,lo,hi in rows:
        I=lo if lo==hi else 0
        if not I and p<=a.point_limit:
            N=count(p);assert N%r==0 and lo<=N//r<=hi;I=N//r;resolved.append((p,r,I,e,j))
        if not I:amb.append((p,r,e,j,lo,hi))
        out.append((p,r,e,j,I))
    for p,N0 in ((5,8),(3313,3312)):
        assert all(p%d for d in range(2,math.isqrt(p)+1)); N=count(p);assert N==N0
        a0=p+1-N;disc=(a0*a0-4*p)%23
        if p==5:assert pow(disc,11,23)==22
        else:assert p%23==1 and N%23==0 and N%529!=0
        print('mod23 Frobenius witness',p,N,a0,disc)
    assert not amb, 'Increase point-limit to resolve remaining Hasse ambiguity'
    print('resolved ambiguous',len(resolved),'remaining ambiguous',len(amb));print('resolved',resolved);print('remaining',amb)
    for L in (0,200000,1000000,10000000):
        x=[v for v in out if v[0]>L];T=math.fsum((e+j)/r for p,r,e,j,I in x);P=math.fsum(2*min(e,j)/r for p,r,e,j,I in x)
        print('WINDOW',L,30000000,'total',T,'paired',P)
        for a in (1,2,3,4,5,6,7,8,9):
            for exclude23 in (True,False):
                sel=[v for v in x if v[0]!=23 and v[4] and v[4]%(2**(a+1)) and (not exclude23 or (v[4]%23 and v[0]!=23))];m=math.lcm(*(v[4] for v in sel));sel=[v for v in sel if m%v[0]]
                un=math.fsum(abs(e-j)/r for p,r,e,j,I in sel);d=math.fsum((j-e)/r for p,r,e,j,I in sel)
                print('depth',a,'exclude23',exclude23,'selected',len(sel),'scope',(P+un)/T,'signed',d,'m bits',m.bit_length())
        good=[v for v in x if v[0]!=23];m=math.lcm(*(v[4] for v in good)); assert all(m%v[0] for v in good)
        print('ALL LEVELS',len(good),'distinct indices',len({v[4] for v in good}),'lcm',m,'bits',m.bit_length(),'mass',math.fsum((e+j)/r for p,r,e,j,I in good),'signed',math.fsum((j-e)/r for p,r,e,j,I in good))
        stats=defaultdict(list)
        for p,r,e,j,I in x:
            k=(I&-I).bit_length()-1 if I else -1
            stats[k, bool(I and I%23==0)].append((abs(e-j)/r,(j-e)/r,p,r,I,e,j))
        for k,v in sorted(stats.items()):print('stratum',k,'count',len(v),'unmatched',math.fsum(y[0] for y in v),'signed',math.fsum(y[1] for y in v))
        v=[(abs(e-j)/r,p,r,I,e,j) for p,r,e,j,I in x if not I or I%8==0 or I%23==0 or p==23]
        print('largest remainder',sorted(v,reverse=True)[:15])
if __name__=='__main__':main()
