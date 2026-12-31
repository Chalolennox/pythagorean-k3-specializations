#!/usr/bin/env python3
"""Exact Galois rank witnesses, density counts and finite orbit-filter audit.
All witnesses and combinatorial checks use stdlib, optional full audit needs
g++ C++17. Run python code/verify/pr93_split_prime_descent_filter.py.
Independent human review pending.
"""
from itertools import permutations, product
from fractions import Fraction
from math import isqrt,gcd
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess,csv

DS=(2,5,29,41,337,7757)
def isprime(p):
    return p>1 and all(p%d for d in range(2,isqrt(p)+1))
def bit(a,p):
    assert a%p
    v=pow(a%p,(p-1)//2,p)
    assert v in (1,p-1)
    return int(v!=1)
def roots(p,ss):
    assert isprime(p) and p not in (2,3,23) and all(bit(d,p)==0 for d in DS)
    assert len(set(ss))==3
    assert all((s**3-30*s*s-24*s-1)%p==0 for s in ss)
    return [bit(s,p) for s in ss],[bit(1+s,p) for s in ss]
def mask(v): return sum(b<<j for j,b in enumerate(v))
def rank(rows):
    pivots={}
    for v in rows:
        while v:
            j=v.bit_length()-1
            if j in pivots:v^=pivots[j]
            else:pivots[j]=v;break
    return len(pivots)
r4=[]
for p,ss,expected in [
    (10159,[520,1949,7720],([1,0,1],[0,0,0])),
    (18199,[910,5198,12121],([0,0,0],[1,1,0]))]:
    v,w=roots(p,ss)
    assert (v,w)==expected
    for q in permutations(range(3)):
        r4.append(mask([v[j] for j in q]+[w[j] for j in q]))
assert rank(r4)==4

def upper(p,ss,ts):
    v,w=roots(p,ss)
    assert v==w==[0,0,0]
    assert all(t*t%p==s for s,t in zip(ss,ts))
    assert ts[0]*ts[1]*ts[2]%p==1
    return [(bit(1-t,p),bit(1+t,p)) for t in ts]
r6=[]
for p,ss,ts,expected in [
    (1601,[8,167,1456],[165,305,233],[(0,1)]*3),
    (10639,[38,1996,8635],[146,345,1352],[(1,1)]*3)]:
    pairs=upper(p,ss,ts)
    assert pairs==expected
    for q in permutations(range(3)):
        for f in product(range(2),repeat=3):
            if sum(f)%2:continue
            r6.append(mask([pairs[j][k^f[j]] for j in q for k in range(2)]))
assert rank(r6)==4
p=415039
assert upper(p,[97646,320669,411793],[39949,193006,149275])==[(0,0)]*3
assert bit(-1,p)==1
r3=[]
for p,ss,ts,i,expected in [
    (5617009,[1644067,4588533,5001448],[3836394,637553,1118402],2717351,[1,0,1]),
    (11728921,[2865076,8972600,11620196],[3597217,1227771,3235694],313921,[0,0,1])]:
    assert upper(p,ss,ts)==[(0,0)]*3 and i*i%p==p-1
    zs=[bit(t+i,p) for t in ts]
    assert zs==expected
    r3.extend(mask(v) for v in permutations(zs))
assert rank(r3)==3

# Every v even vector; w parity records chi(2); delta records chi(-3);
# I records chi(-1). x and z encode independent pair-orientation and final bits.
def count(restrict_two):
    tot=a=b=c=0
    for v,w in product(product(range(2),repeat=3),repeat=2):
        if sum(v)%2 or (restrict_two and sum(w)%2):continue
        inds=[j for j in range(3) if not(v[j] or w[j])]
        for delta,I in product(range(2),repeat=2):
            for xb,zb in product(product(range(2),repeat=3),repeat=2):
                tot+=1
                a+=bool(inds)
                xgood=[j for j in inds if delta or not xb[j]]
                b+=bool(xgood)
                c+=any(I or zb[j]==sum(w)%2 for j in xgood)
    return tuple(Fraction(x,tot) for x in (a,b,c))
all_counts=count(False);common_counts=count(True)
assert all_counts==(Fraction(19,32),Fraction(237,512),Fraction(2937,8192))
assert common_counts==(Fraction(5,8),Fraction(123,256),Fraction(1509,4096))
assert all_counts[-1]/6==Fraction(979,16384)
assert common_counts[-1]/384==Fraction(503,524288)
# A transposition fixes exactly one cubic root; its t and u squares
# have independent fair bits. Then the k=1 final pass is 9/16.
transposition=Fraction(1,4)*Fraction(9,16)
assert transposition/2+all_counts[-1]/6==Fraction(2131,16384)
print("PASS exact ranks 4,4,1,3 and Chebotarev class counts")

# Complete finite audit, reusing the exact finite-field reduction scanner.
CPP=r"""
int main(int argc,char**argv){
 int hi=argc>1?atoi(argv[1]):1000000;
 vector<bool> isp(hi+1,true);isp[0]=isp[1]=false;
 for(int j=2;j*j<=hi;j++)if(isp[j])for(int k=j*j;k<=hi;k+=j)isp[k]=false;
 int ds[]={2,5,29,41,337,7757}; long long total[4]={},common[4]={};
 cout<<"p,stage1,stage2,stage3,common,roots\n";
 for(p=5;p<=hi;p++)if(isp[p]&&p!=23){
   V f{mod(-1),mod(-24),mod(-30),1},ss;
   V lf=gcdp(f,sub(power(V{0,1},p,f),V{0,1})); roots(lf,ss); if(ss.empty())continue;assert(ss.size()==1||ss.size()==3);
   bool a=false,b=false,c=false,d=true;
   int ii=p%4==1?sqrtm(p-1):-1;
   for(int q:ds)if(chi(mod(q))!=1)d=false;
   for(int s:ss){
     if(chi(mod(1+s))!=1)continue;
     int t=sqrtm(s);if(t<0)continue;a=true;
     for(int u:{t,p-t}){
       if(chi(mod(1-u))!=1)continue;b=true;
       if(ii<0||chi(mod(u+ii))==chi(2))c=true;
     }
   }
   cout<<p<<','<<a<<','<<b<<','<<c<<','<<d<<','<<ss.size()<<'\n';
   total[0]++;total[1]+=a;total[2]+=b;total[3]+=c;
   if(d){common[0]++;common[1]+=a;common[2]+=b;common[3]+=c;}
 }
 cerr<<"all "<<total[0]<<' '<<total[1]<<' '<<total[2]<<' '<<total[3]<<" common "<<common[0]<<' '<<common[1]<<' '<<common[2]<<' '<<common[3]<<'\n';
}
"""
with TemporaryDirectory() as td:
    d=Path(td)
    src=Path(__file__).with_name('pr93_companion_cutoff_bsgs.cpp').read_text()
    prefix=src.split('int main(',1)[0]
    (d/'filter.cpp').write_text(prefix+CPP)
    sentinel='assert(mult(r,P).x<0);'
    assert src.count(sentinel)==1
    src=src.replace(sentinel,sentinel+
        'int rr=r;for(int l=2;1LL*l*l<=rr;l++)if(rr%l==0){'
        'assert(mult(r/l,P).x>=0);while(rr%l==0)rr/=l;}'
        'if(rr>1)assert(mult(r/rr,P).x>=0);')
    assert src.count('if(eligible(u))')==1 and src.count('label(u)')==2
    src=src.replace('if(eligible(u))','if(D(u)==0)').replace('label(u)','1')
    (d/'orbit.cpp').write_text(src)
    for a in ('filter','orbit'):
        subprocess.run(['g++','-O3','-std=c++17',str(d/(a+'.cpp')),'-o',str(d/a)],check=True)
        with (d/(a+'.csv')).open('w') as f:
            subprocess.run([str(d/a),'1000000'],stdout=f,check=True)
    with (d/'filter.csv').open() as f:
        data={int(r['p']):tuple(int(r[k]) for k in ('stage1','stage2','stage3','common','roots'))
              for r in csv.DictReader(f)}
    all_rows=[r for r in data.values() if r[4]==3]
    trans_rows=[r for r in data.values() if r[4]==1]
    common=[r for r in all_rows if r[3]]
    assert (len(all_rows),*(sum(r[j] for r in all_rows) for j in range(3)))==(13016,7654,5963,4603)
    assert (len(trans_rows),*(sum(r[j] for r in trans_rows) for j in range(3)))==(39304,9891,7415,5590)
    assert (len(common),*(sum(r[j] for r in common) for j in range(3)))==(188,118,86,70)
    with (d/'orbit.csv').open() as f:
        active={int(r['p']) for r in csv.DictReader(f)
                if (int(r['n_mod_r'])-1)%gcd(2,int(r['r']))==0}
    assert all(data[p][2] for p in active)
    norm={p for p in active if data[p][4]==3}
    assert (len(active),len(norm),sum(data[p][3] for p in norm))==(6311,2861,24)
    print("PASS all 6311 actual odd-orbit primes, including 2861 norm primes and 24 common signatures")
