#!/usr/bin/env python3
"""Exact prime norm-form and cubic splitting checks for PR93.
Standard library only. Independent finite audit, not a proof of class field theory.
"""
from math import isqrt
from sys import argv
TOP=int(argv[1]) if len(argv)>1 else 1_000_000
ds=(2,5,29,41,337,7757)
def primes(n):
    a=bytearray(b'\1')*(n+1)
    a[:2]=b'\0\0'
    for p in range(2,isqrt(n)+1):
        if a[p]: a[p*p::p]=b'\0'*((n-p*p)//p+1)
    return (p for p in range(5,n+1) if a[p] and p!=23)

# From x^3=30x^2+24x+1, x^4=924x^2+721x+30.
def mul(a,b,p):
    a0,a1,a2=a; b0,b1,b2=b
    c0=a0*b0
    c1=a0*b1+a1*b0
    c2=a0*b2+a1*b1+a2*b0
    c3=a1*b2+a2*b1
    c4=a2*b2
    return ((c0+c3+30*c4)%p,
            (c1+24*c3+721*c4)%p,
            (c2+30*c3+924*c4)%p)
def split(p):
    r=(1,0,0); x=(0,1,0); k=p
    while k:
        if k&1: r=mul(r,x,p)
        x=mul(x,x,p)
        k//=2
    return r==(0,1,0)
def norm_rep(p):
    sig=1 if p%3==1 else -1
    for b in range(1,isqrt(p//23)+1):
        z=621*b*b+4*sig*p
        if z<0: continue
        a=isqrt(z)
        if a*a==z and (a-b)%2==0:
            assert a*a-621*b*b==4*sig*p
            return a,b,sig

def symbols(p):
    return all(pow(d,(p-1)//2,p)==1 for d in ds)

tested=split_count=singleton_count=0
first=[]
for p in primes(TOP):
    # Both complete splitting and the norm representation require the quadratic resolvent to split.
    if pow(69,(p-1)//2,p)!=1:
        assert norm_rep(p) is None
        fl=False
    else:
        fl=split(p)
        assert fl==(norm_rep(p) is not None),p
    tested+=1
    if fl:
        split_count+=1
        if symbols(p):
            singleton_count+=1
            if len(first)<10:first.append((p,norm_rep(p)))
print("tested",tested,"split",split_count,"common-signature split",singleton_count)
print("first common-signature primes",first)
if TOP==1_000_000:
    assert (tested,split_count,singleton_count)==(78495,13016,188)
print("PASS: prime norm form")

# Reproduce actual odd-orbit support and both CRT witness bounds.
from pathlib import Path
from tempfile import TemporaryDirectory
from math import gcd
import csv
import subprocess

CPP = r"""
#include <bits/stdc++.h>
using namespace std;
using ll=long long;
using I=__int128_t;
const ll S=1000000000000000LL;
int chi(int d,int p){ll x=d%p,b=1;for(int k=(p-1)/2;k;k/=2,x=x*x%p)if(k&1)b=b*x%p;assert(b==1||b==p-1);return b==1?0:1;}
struct Hit {int p,m,a,v,s;};
bool cond=false; ll ceilq(ll g,ll m,ll l=1,int a=0,int b=0){I n=(I)S*g,d=(I)m*l; if(cond&&(m%5==0||l%5==0)){int c=m%5==0?a%5:b%5;if(c!=0&&c!=2&&c!=4)return 0;n*=5;d*=3;}return (n+d-1)/d;}
int main(int argc,char**argv){
 cond=argc>3; int Y=argc>1?atoi(argv[1]):5,Z=argc>2?atoi(argv[2]):1000000;
 int ds[]={2,5,29,41,337,7757};
 vector<Hit> h; string line;getline(cin,line);
 ll one=0,all=0,nonzero=0;int ones=0;vector<ll> duty(64);
 while(getline(cin,line)){
  int p,r,a,component;sscanf(line.c_str(),"%d,%d,%d,%d",&p,&r,&a,&component);
  if(p<=Y||p>Z)continue;
  int g=gcd(2,r);if((a-1)%g)continue;int m=r/g,k=(a-1)/g; if(g==1){if(k%2)k+=m;k/=2;}k%=m;
  int v=0;for(int j=0;j<6;j++)v|=chi(ds[j],p)<<j;int s=(chi(69,p)==0);
  auto d=ceilq(1,m,1,k);all+=d;
  for(int w=0;w<64;w++)if(s^(__builtin_popcount(w&v)%2))duty[w]+=d;
  if(!v&&s){one+=d;ones++;}
  if(v){h.push_back({p,m,k,v,s});nonzero+=d;}
 }
 ll match=0,diff=0,matchct=0,diffct=0;ll types[3]={};
 for(size_t i=0;i<h.size();i++)for(size_t j=i+1;j<h.size();j++){
  auto x=h[i],y=h[j];if(x.p==y.p)continue;
  bool matching=x.v==y.v&&x.s!=y.s,distinct=x.v!=y.v;
  if(!matching&&!distinct)continue;int g=gcd(x.m,y.m);if((x.a-y.a)%g)continue;
  ll d=ceilq(g,x.m,y.m,x.a,y.a);
  if(matching){match+=d;matchct++;}else{diff+=d;diffct++;types[x.s+y.s]+=d;}
 }
 auto best=min_element(duty.begin(),duty.end());
 cout<<Y<<" "<<Z<<" common "<<one<<" "<<ones<<" all "<<all<<" nonzero "<<nonzero<<" match "<<match<<" "<<matchct<<" distinct "<<diff<<" "<<diffct<<" best_mask "<<best-duty.begin()<<" "<<*best<<" types "<<types[0]<<" "<<types[1]<<" "<<types[2]<<" bound "<<(one+match+(diff+2)/3)<<" weighted "<<(one+match+(types[2]+2)/3+min(types[0],(types[1]+1)/2))<<"\n";
}

"""
if TOP==1_000_000:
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
        (d/'scan.cpp').write_text(src)
        (d/'multi.cpp').write_text(CPP)
        for name in ('scan','multi'):
            subprocess.run(['g++','-O3','-std=c++17',str(d/(name+'.cpp')),
                            '-o',str(d/name)],check=True)
        hits=d/'hits.csv'
        with hits.open('w') as f:
            subprocess.run([str(d/'scan'),str(TOP)],stdout=f,check=True)
        odd=set()
        with hits.open() as f:
            for row in csv.DictReader(f):
                p,r,h=map(int,(row['p'],row['r'],row['n_mod_r']))
                if (h-1)%gcd(r,2)==0: odd.add(p)
        norm={p for p in odd if norm_rep(p) is not None}
        assert all((p in norm)==(pow(69,(p-1)//2,p)==1) for p in odd)
        common={p for p in norm if symbols(p)}
        assert (len(odd),len(norm),len(common))==(6311,2861,24)
        print("odd-orbit active",len(odd),"norm primes",len(norm),"common signature",len(common))
        for args,bound in [([],187533451134260),(['conditional'],188750249792637)]:
            with hits.open() as f:
                line=subprocess.check_output([str(d/'multi'),'5',str(TOP),*args],
                                              stdin=f,text=True)
            print(line,end='')
            tokens=line.split()
            assert int(tokens[tokens.index('weighted')+1])==bound
        print("PASS: orbit norm-form constraints and CRT witnesses")
