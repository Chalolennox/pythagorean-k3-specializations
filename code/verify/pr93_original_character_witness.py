#!/usr/bin/env python3
"""Six-character original odd-branch finite CRT witness bound.
AI-derived, independent human review pending. Python 3.10+, g++ C++17.
No rational factorization. Run from repository root.
"""
from pathlib import Path
from tempfile import TemporaryDirectory
from collections import defaultdict
from math import gcd, isqrt
import csv
import subprocess

TOP = 1_000_000
DS = (5,29,41,337,7757)
def add(a,b,p):
    if a is None: return b
    if b is None: return a
    x,y=a; z,w=b
    if x==z and (y+w)%p==0: return None
    l=((3*x*x-4*x+2)*pow(2*y,-1,p) if x==z else
       (w-y)*pow(z-x,-1,p))%p
    X=(l*l+2-x-z)%p
    return X,(l*(x-X)-y)%p
def D(t,p):
    return (t**6-30*t**4-24*t*t-1)%p

# Full cyclic return check; D(t) is the squareclass of F at finite reductions.
def returns(p):
    a=None
    vals=[]
    for n in range(1,p+2+2*isqrt(p)+2):
        a=add(a,(1,1),p)
        vals.append(1 if a is None else D(1-a[0],p))
        if a is None: return n,vals
    raise AssertionError(p)

expected={5:(4,[4,4]),29:(12,[28,9,7,7,9,28]),
          41:(6,[40,33,40]),
          337:(22,[336,2,216,49,295,283,295,49,216,2,336]),
          7757:(20,[7756,5497,2435,2328,6324,6324,2328,2435,5497,7756])}
for p in DS:
    r,vals=returns(p)
    assert p%4==1 and r%2==0
    assert (r,vals[::2])==expected[p]
    assert all(pow(v,(p-1)//2,p)==1 for v in vals[::2])
r,vals=returns(23)
assert r==10 and [i+1 for i,v in enumerate(vals) if not v]==[2,8]

# Independent modular x-only ladder checks every BSGS hit.
def xy(n,p):
    def dbl(P):
        x,z=P
        return ((x*x-2*z*z)**2%p,4*x*z*(x*x-2*x*z+2*z*z)%p)
    def addx(P,Q):
        x,z=P; y,w=Q
        return ((x*y-2*z*w)**2%p,(x*w-y*z)**2%p)
    P,Q=(1,0),(1,1)
    for b in bin(n)[2:]:
        C=addx(P,Q)
        P,Q=(dbl(P),C) if b=="0" else (C,dbl(Q))
        assert P!=(0,0) and Q!=(0,0)
    return P

CPP = r"""
#include <bits/stdc++.h>
using namespace std;
using ll=long long;
using I=__int128_t;
const ll S=1000000000000000LL;
int chi(int d,int p){ll x=d%p,b=1;for(int k=(p-1)/2;k;k/=2,x=x*x%p)if(k&1)b=b*x%p;assert(b==1||b==p-1);return b==1?0:1;}
struct Hit {int p,m,a,v,s;};
ll ceilq(ll g,ll m,ll l=1){I n=(I)S*g,d=(I)m*l;return (n+d-1)/d;}
int main(int argc,char**argv){
 int Y=argc>1?atoi(argv[1]):5,Z=argc>2?atoi(argv[2]):1000000;
 int ds[]={2,5,29,41,337,7757};
 vector<Hit> h; string line;getline(cin,line);
 ll one=0,all=0,nonzero=0;int ones=0;vector<ll> duty(64);
 while(getline(cin,line)){
  int p,r,a,component;sscanf(line.c_str(),"%d,%d,%d,%d",&p,&r,&a,&component);
  if(p<=Y||p>Z)continue;
  int g=gcd(2,r);if((a-1)%g)continue;int m=r/g,k=(a-1)/g; if(g==1){if(k%2)k+=m;k/=2;}k%=m;
  int v=0;for(int j=0;j<6;j++)v|=chi(ds[j],p)<<j;int s=(p%(argc>3?atoi(argv[3]):3)==1);
  auto d=ceilq(1,m);all+=d;
  for(int w=0;w<64;w++)if(s^(__builtin_popcount(w&v)%2))duty[w]+=d;
  if(!v&&s){one+=d;ones++;}
  if(v){h.push_back({p,m,k,v,s});nonzero+=d;}
 }
 ll match=0,diff=0,matchct=0,diffct=0;ll types[3]={};
 for(size_t i=0;i<h.size();i++)for(size_t j=i+1;j<h.size();j++){
  auto x=h[i],y=h[j];if(x.p==y.p)continue;
  bool matching=x.v==y.v&&x.s!=y.s,distinct=x.v!=y.v;
  if(!matching&&!distinct)continue;int g=gcd(x.m,y.m);if((x.a-y.a)%g)continue;
  ll d=ceilq(g,x.m,y.m);
  if(matching){match+=d;matchct++;}else{diff+=d;diffct++;types[x.s+y.s]+=d;}
 }
 auto best=min_element(duty.begin(),duty.end());
 cout<<Y<<" "<<Z<<" common "<<one<<" "<<ones<<" all "<<all<<" nonzero "<<nonzero<<" match "<<match<<" "<<matchct<<" distinct "<<diff<<" "<<diffct<<" best_mask "<<best-duty.begin()<<" "<<*best<<" types "<<types[0]<<" "<<types[1]<<" "<<types[2]<<" bound "<<(one+match+(diff+2)/3)<<" weighted "<<(one+match+(types[2]+2)/3+min(types[0],(types[1]+1)/2))<<"\n";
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
    (d/'scan.cpp').write_text(src)
    (d/'multi.cpp').write_text(CPP)
    for name in ('scan','multi'):
        subprocess.run(['g++','-O3','-std=c++17',str(d/(name+'.cpp')),
                        '-o',str(d/name)],check=True)
    hits=d/'hits.csv'
    with hits.open('w') as f:
        subprocess.run([str(d/'scan'),str(TOP)],stdout=f,check=True)
    seen=defaultdict(set)
    odd=set()
    oddn=0
    with hits.open() as f:
        for row in csv.DictReader(f):
            p,r,h=map(int,(row['p'],row['r'],row['n_mod_r']))
            assert (r,h) not in seen[p]
            seen[p].add((r,h))
            x,z=xy(h,p)
            assert z and D(1-x*pow(z,-1,p),p)==0
            if (h-1)%gcd(r,2)==0:
                odd.add(p)
                oddn+=1
                assert p not in DS and p!=23
    assert (len(seen),sum(map(len,seen.values())),len(odd),oddn)==(8555,24070,6311,17094)
    expected_weighted={3:151896307285493,4:172583358023519}
    expected_plain={3:166109516270172,4:201420428521738}
    for m in (3,4):
        with hits.open() as f:
            line=subprocess.check_output([str(d/'multi'),'5',str(TOP),str(m)],
                                         stdin=f,text=True)
        print(line,end='')
        toks=line.split()
        assert int(toks[toks.index('weighted')+1])==expected_weighted[m]
        assert int(toks[toks.index('bound')+1])==expected_plain[m]
    print('PASS: fixed character returns, all hits, and rational CRT upper bounds')
