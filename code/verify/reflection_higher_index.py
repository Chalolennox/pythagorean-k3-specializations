#!/usr/bin/env python3
"""Higher-index reflection certificate. Stdlib only; replay of complete 30m ZIP."""
import sys,math,zipfile,hashlib
from collections import defaultdict

def chi(x,p):
    a=pow(x%p,(p-1)//2,p);return -1 if a==p-1 else a

def add(A,B,p):
    if A is None:return B
    if B is None:return A
    x,y=A;u,v=B
    if x==u:
        if (y+v)%p==0:return None
        s=(3*x*x-4*x+2)*pow(2*y,-1,p)%p
    else:s=(v-y)*pow((u-x)%p,-1,p)%p
    w=(s*s+2-x-u)%p
    return w,(s*(x-w)-y)%p

def mul(A,n,p):
    B=None
    while n:
        if n&1:B=add(B,A,p)
        A=add(A,A,p);n>>=1
    return B

def main():
    rows=[]
    with zipfile.ZipFile(sys.argv[1]) as z:
        assert z.testzip() is None
        manifest=[l.split() for l in z.read('SHA256SUMS.txt').decode().splitlines() if l.strip()]
        for sha,name in manifest:
            raw=z.read(name);assert hashlib.sha256(raw).hexdigest()==sha
            if name.startswith('parity_hits_'):
                for l in raw.splitlines():
                    p,r,ne,*s=map(int,l.split());nj=s[ne];E=set(s[:ne]);J=set(s[ne+1:]);assert len(E)==ne and len(J)==nj and not E&J
                    rows.append((p,r,E,J))
    rows.sort();assert len(rows)==len({v[0] for v in rows})
    print('PASS archive',len(manifest),'entries',len(rows),'active primes',flush=True)
    stats=defaultdict(lambda:[0,0,0,0,0.,0.]);results=[];checks4=checkr=0;examples={}
    for p,r,E,J in rows:
        n=len(E)+len(J)
        if p%12!=7:
            results.append((p,n/r,0.,0.,0.,0.));continue
        h=math.isqrt(4*p);lo=(p+1-h+r-1)//r;hi=(p+1+h)//r;I=lo if lo==hi else 0
        T={}
        for S,c in ((E,1),(J,-1)):
            for k in S:
                assert (-k)%r in S
                if k>r-k:continue
                x,y=mul((1,1),k,p);t=(1-x)%p
                assert y and (t**6-30*t**4-24*t*t-1)%p==0 and chi(2*t*(1-t*t),p)==c
                assert chi(x,p)==chi(1+t*t,p)==1 and t not in T
                T[t]=(y,c)
        assert 2*len(T)==n
        matched=0
        for t,(y,c) in T.items():
            s=(1+t*t)%p;xp=(1+t)%p;yp=pow(xp*s%p,(p+1)//4,p);assert yp*yp%p==xp*s%p and chi(xp,p)==1
            paired=(-t)%p in T
            if paired:assert T[(-t)%p][1]==-c;matched+=2
            if I==4:
                assert p%24==7
                d=y*yp*pow(s,-1,p)%p;q=pow(2,(p+1)//4,p)
                assert d*d%p==(1-t*t)%p and q*q%p==2 and chi(1-d,p)==1
                test=chi((1+q)*(q-d),p)==1
                assert test==paired,(p,r,t,d,q,test,paired)
                checks4+=1;examples.setdefault(test,(p,r,t,d,q))
            if I and math.gcd(math.gcd(r,I),(p-1)//2)==1:
                assert (mul((xp,yp),r,p) is None)==paired
                checkr+=1
        assert matched%4==0
        if I==2:assert matched==n
        k=I if I<=32 else 99;v=stats[k];v[0]+=1;v[1]+=matched==n;v[2]+=n;v[3]+=matched;v[4]+=n/r;v[5]+=matched/r
        results.append((p,n/r,matched/r,n/r if I==2 else 0.,matched/r if I==4 else 0.,matched/r if I>4 else 0.))
    print('PASS index4 tests',checks4,'r-annihilation tests',checkr,'examples',examples)
    print('index active fully-paired classes paired-classes coverage paired-coverage (99=index>32,0=ambiguous)')
    for k,v in sorted(stats.items()):print(k,*v[:4],*[f'{x:.12f}' for x in v[4:]])
    print('cutoff B, total coverage, paired coverage, paired fraction, index2, index4 paired, higher paired')
    for L,B in [(0,b) for b in (200000,1000000,5000000,10000000,30000000)]+[(200000,30000000)]:
        a=[v for v in results if L<v[0]<=B];s=[math.fsum(v[k] for v in a) for k in range(1,6)];print(L,B,*[f'{x:.12f}' for x in (s[0],s[1],s[1]/s[0],*s[2:])])
    print('PASS finite replay; no asymptotic inference.')
if __name__=='__main__':main()
