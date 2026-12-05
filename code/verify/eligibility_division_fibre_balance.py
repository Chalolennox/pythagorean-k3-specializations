#!/usr/bin/env python3
"""Half/quarter division eligibility disjointness and disjoint archive coverage.
Stdlib only. Uses the F.5/F.57 radical group presentation as arithmetic input.
No unrestricted prime-density or parity-correlation claim.
"""
import argparse, hashlib, math, zipfile
from itertools import permutations, product
from collections import defaultdict
from reflection_higher_index import add, chi

def insert(v,basis):
    while v:
        j=v.bit_length()-1
        if j in basis:v^=basis[j]
        else:basis[j]=v;return True
    return False

def witness():
    p=595873;i=245461
    assert all(p%d for d in range(2,math.isqrt(p)+1)) and p%24==1 and i*i%p==p-1
    roots=[t for t in range(p) if (t**6-30*t**4-24*t*t-1)%p==0]
    assert len(roots)==6 and all((6*t**5-120*t**3-48*t)%p for t in roots)
    assert all(chi(a,p)==1 for a in (1+i,1-i,2*i,-1)) # full 4-torsion
    sq={v*v%p:v for v in range((p+1)//2)}
    T={};print('p,t,i,chi(1-t),chi(1+t^2),chi(-t-i),chi(-t+i),chi(gamma),half-x,half-y,chi(half-x),chi(half-x-1-i)')
    for t in roots:
        row=[chi(a,p) for a in (1-t,1+t*t,-t-i,-t+i,2*t*(1-t*t))]
        assert row[:4]==[1]*4
        x=(1-t)%p;y=sq[x*(1+t*t)%p]
        a,b,c=[sq[v%p] for v in (x,-t-i,-t+i)]
        if a*b*c%p!=(-y)%p:c=-c
        assert a*b*c%p==(-y)%p
        s=(a*b+a*c+b*c)%p;X=(x+s)%p;Y=(-y-(a+b+c)*s)%p
        assert (Y*Y-X*(X*X-2*X+2))%p==0 and add((X,Y),(X,Y),p)==(x,y)
        cx,cy=chi(X,p),chi(X-1-i,p)
        assert cx*cy==chi(X-1+i,p) and cx*cy!=0
        T[t]=(cx,cy,row[-1]);print(p,t,i,*row,X,Y,cx,cy)
    assert sum(v[2]==-1 for v in T.values())==4
    print('PASS: full relaxed radical and simultaneous half fields split, eligibility does not')
    basis={};proj={};count=0
    ts=sorted(t for t in T if t<p-t)
    for order in permutations(ts):
        for signs in product((1,-1),repeat=3):
            a=[t*e%p for t,e in zip(order,signs)]
            if math.prod(a)%p!=1:continue
            for e in (1,-1):
                s=[];g=[]
                for t in a:
                    for u in (t,-t%p):
                        x,y,z=T[u];s.extend((x<0,(x*y if e==-1 else y)<0))
                    g.append(T[t][2]<0)
                assert sum(g)%2==0
                k=sum(int(v)<<j for j,v in enumerate(s))
                b=k+sum(int(v)<<(12+j) for j,v in enumerate(g));count+=1
                if insert(b,basis):print('independent row',a,e,k,b)
                insert(k,proj)
    assert count==48 and len(proj)==11 and len(basis)==13
    print('PASS conjugate quarter witnesses',count,'projection rank',len(proj),'joint rank',len(basis),'eligibility kernel rank',len(basis)-len(proj))

def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('archive');a=ap.parse_args()
    witness();seen=set();rows=[]
    with zipfile.ZipFile(a.archive) as z:
        assert z.testzip() is None
        manifest=[line.split() for line in z.read('SHA256SUMS.txt').decode().splitlines() if line.strip()]
        for sha,name in manifest:
            raw=z.read(name);assert hashlib.sha256(raw).hexdigest()==sha,name
            if not name.startswith('parity_hits_'):continue
            for l in raw.splitlines():
                p,r,ne,*s=map(int,l.split());E=set(s[:ne]);nj=s[ne];J=set(s[ne+1:]);assert len(E)==ne and len(J)==nj and not E&J and p not in seen;seen.add(p)
                h=math.isqrt(4*p);lo=(p+1-h+r-1)//r;hi=(p+1+h)//r
                assert 1<=lo<=hi
                I=lo if lo==hi else 0
                rows.append((p,r,I,ne+nj,2*min(ne,nj),nj-ne))
    print('PASS archive',len(manifest),'manifest entries',len(seen),'active primes')
    for a in (1,2):
        def good(v):return v[2]>0 and v[2]%(2**(a+1))!=0 and v[2]%23!=0 and v[0]!=23
        levels={v[2] for v in rows if good(v)};m=math.lcm(*levels)
        assert m%(2**(a+1))!=0 and m%23!=0
        def certified(v):return good(v) and m%v[0]!=0
        print('level v2<=',a,'index values',len(levels),'common m',m,'bit length',m.bit_length(),'excluded primes dividing m',sum(good(v) and not certified(v) for v in rows))
        print('L B active total paired subclass-active subclass-mass subclass-paired subclass-residual union-share residual-signed subclass-signed')
        for L,B in [(0,b) for b in (200000,1000000,5000000,10000000,30000000)]+[(200000,30000000),(1000000,30000000),(10000000,30000000)]:
            x=[v for v in rows if L<v[0]<=B];y=[v for v in x if certified(v)]
            T=math.fsum(v[3]/v[1] for v in x);P=math.fsum(v[4]/v[1] for v in x)
            A=math.fsum(v[3]/v[1] for v in y);AP=math.fsum(v[4]/v[1] for v in y);R=A-AP
            d=math.fsum(v[5]/v[1] for v in x if not certified(v));ad=math.fsum(v[5]/v[1] for v in y)
            print(L,B,len(x),f'{T:.12f}',f'{P:.12f}',len(y),*[f'{v:.12f}' for v in (A,AP,R,(P+R)/T,d,ad)])
    print('PASS finite coverage audit: union-share is observed matches plus residual scope of fixed-level theorem, NOT pointwise cancellation or unrestricted density')
if __name__=='__main__':main()
