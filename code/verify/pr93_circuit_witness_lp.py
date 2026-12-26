#!/usr/bin/env python3
"""Exact verification of a rounded LP circuit certificate for PR93.
AI-assisted, independent human review pending. Stdlib and g++ C++17.
The solver is not required for verification. Weights were obtained with
SciPy HiGHS and rounded UP to integers at scale 10^6.
"""
from itertools import combinations
from fractions import Fraction
from pathlib import Path
from tempfile import TemporaryDirectory
import base64,zlib,subprocess

# 7812 weights in lexicographic order of signature pairs (a,b),
# a,b=1..127 except 64, a<b, (a XOR b)!=64. Each is a little-endian
# uint24, in units of 1e-6. Compressed only to keep the file compact.
ENC=(
    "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"
    "jzstmgBr5+0EfvhPQ7Rz5aYv2oiB/hfSqc+C"
)
raw=zlib.decompress(base64.b64decode(ENC))
keys=[i for i in range(1,128) if i!=64]
pairs=[(i,j) for i,j in combinations(keys,2) if i^j!=64]
assert len(pairs)==7812 and len(raw)==3*len(pairs)
weights={p:int.from_bytes(raw[3*k:3*k+3],"little") for k,p in enumerate(pairs)}
assert min(weights.values())>=100000
tri=quad=0
for i,j in pairs:
    k=i^j^64
    if k in keys and k>j:
        assert sum(weights[p] for p in combinations((i,j,k),2))>=1000000
        tri+=1
for i,j,k in combinations(keys,3):
    l=i^j^k^64
    if l>k and l in keys and len({i%64,j%64,k%64,l%64})==4:
        assert sum(weights[p] for p in combinations((i,j,k,l),2))>=1000000
        quad+=1
assert (tri,quad)==(2604,78120)
print("PASS: all circuit constraints, exact integer arithmetic")

CPP=r"""
#include <bits/stdc++.h>
using namespace std;using ll=long long;using I=__int128_t;
const ll S=1000000000000000LL;
int chi(int d,int p){ll x=d%p,b=1;for(int k=(p-1)/2;k;k/=2,x=x*x%p)if(k&1)b=b*x%p;assert(b==1||b==p-1);return b==1?0:1;}
struct Hit{int p,m,a,w;};ll ceilq(ll g,ll m,ll l=1){I n=(I)S*g,d=(I)m*l;return (n+d-1)/d;}
int main(int argc,char**argv){
 int flag=atoi(argv[1]);int Z=argc>2?atoi(argv[2]):1000000;
 vector<Hit> h;string line;getline(cin,line);ll one=0,match=0;ll a[128][128]={};ll d[128]={};int ds[]={2,5,29,41,337,7757};
 while(getline(cin,line)){
 int p,r,b,c;sscanf(line.c_str(),"%d,%d,%d,%d",&p,&r,&b,&c);if(p>Z)continue;
 int g=gcd(2,r);if((b-1)%g)continue;int m=r/g,k=(b-1)/g;
 if(g==1){if(k%2)k+=m;k/=2;}k%=m;int v=0;for(int j=0;j<6;j++)v|=chi(ds[j],p)<<j;
 int s=flag==69?(chi(69,p)==0):(p%flag==1);int w=v+64*s;ll q=ceilq(1,m);
 if(w==64)one+=q; if(v)h.push_back({p,m,k,w});d[w]+=q;
 }
 for(size_t i=0;i<h.size();i++)for(size_t j=i+1;j<h.size();j++){
 auto x=h[i],y=h[j];if(x.p==y.p||x.w==y.w)continue;
 int g=gcd(x.m,y.m);if((x.a-y.a)%g)continue;ll q=ceilq(g,x.m,y.m);
 if((x.w^y.w)==64)match+=q;
 else a[min(x.w,y.w)][max(x.w,y.w)]+=q;
 }
 cout<<one<<" "<<match<<"\n";for(int i=0;i<128;i++)cout<<d[i]<<(i==127?'\n':' ');
 for(int i=0;i<128;i++){for(int j=0;j<128;j++)cout<<a[i][j]<<(j==127?'\n':' ');}
}

"""
with TemporaryDirectory() as td:
    d=Path(td)
    src=Path(__file__).with_name('pr93_companion_cutoff_bsgs.cpp').read_text()
    sentinel='assert(mult(r,P).x<0);'
    assert src.count(sentinel)==1
    src=src.replace(sentinel,sentinel+
        'int rr=r;for(int l=2;1LL*l*l<=rr;l++)if(rr%l==0){'
        'assert(mult(r/l,P).x>=0);while(rr%l==0)rr/=l;}'
        'if(rr>1)assert(mult(r/rr,P).x>=0);')
    assert src.count('if(eligible(u))')==1 and src.count('label(u)')==2
    src=src.replace('if(eligible(u))','if(D(u)==0)').replace('label(u)','1')
    (d/'orbit.cpp').write_text(src)
    (d/'cost.cpp').write_text(CPP)
    for a in ('orbit','cost'):
        subprocess.run(['g++','-O3','-std=c++17',str(d/(a+'.cpp')),'-o',str(d/a)],check=True)
    with (d/'hits.csv').open('w') as f:
        subprocess.run([str(d/'orbit'),'1000000'],stdout=f,check=True)
    with (d/'hits.csv').open() as f:
        lines=subprocess.check_output([str(d/'cost'),'3'],stdin=f,text=True).splitlines()
    one,match=map(int,lines[0].split())
    duty=list(map(int,lines[1].split()))
    A=[list(map(int,s.split())) for s in lines[2:]]
    assert len(A)==128 and all(len(r)==128 for r in A)
    assert all(duty[j]>0 for j in keys)
    assert (one,match)==(9848465302482,3084470466876)
    val=sum(weights[i,j]*A[i][j] for i,j in pairs)
    B=Fraction((one+match)*1000000+val,10**21)
    assert B==Fraction(51291891375765013531,500000000000000000000)
    print("verified finite circuit duty",B)
    Bceil=Fraction((B.numerator*10**15+B.denominator-1)//B.denominator,10**15)
    assert Bceil==Fraction(102583782751531,10**15)
    print("upper bound",float(Bceil),"sufficient tail sum",float(1-2*Bceil))
    print("PASS finite prime scan and rational bound")
