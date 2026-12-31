"""Joint shifted-order replay using the corrected eligible-prime CSV through 2m.
Generate CSV with pr93_sparse_cutoff_eligible_scan.cpp. Python 3 + SymPy.
This checks finite-shell incidences, NOT the full root numbers.
"""
import csv,sys
from math import gcd,lcm
from collections import defaultdict,Counter
from itertools import combinations
from sympy import factorint,isprime
rows=[tuple(map(int,r)) for r in list(csv.reader(open(sys.argv[1])))[1:]]
assert len(rows)==22558 and len({r[0] for r in rows})==9674
def strip761(r):
    while r%761==0:r//=761
    return r
M=65079936171330232152
Lstar=761*lcm(M,*[strip761(r) for p,r,h in rows if p<=10**6],*[strip761(r) for r in range(1,10001)])
assert Lstar.bit_length()==34891
K=200000
for a,L,cut in [(1,484224,0),(23,Lstar,10**6)]:
    hits=defaultdict(list);cl=[]
    for p,r,h in rows:
        if p<=cut:continue
        g=gcd(L,r)
        if (h-a)%g:continue
        s=r//g;b=((h-a)//g*pow(L//g,-1,s))%s if s>1 else 0
        d=s//gcd(s,b)
        assert d==r//gcd(r,h-a)
        if a==1:assert d>4
        else:assert r>10000 and s>1
        cl.append((p,r,s,b,d))
        for k in range(b or s,K+1,s):hits[k].append((p,s,d))
    cnt=Counter();pairs=0;ex=None
    for k,hs in hits.items():
        assert len({p for p,s,d in hs})==len(hs)
        for (p,s,d),(q,t,e) in combinations(hs,2):
            S=lcm(s,t);D=lcm(d,e);G=gcd(s,t)
            assert D==S//gcd(S,k)
            assert gcd(d,e)==G//gcd(G,k)
            assert lcm(s//d,t//e)==gcd(S,k)
            assert gcd(s//d,t//e)*gcd(d,e)==G
            assert S//D<=k
            pairs+=1
            cnt['both primitive residual']+=int(s==d and t==e)
            cnt['one primitive residual']+=int(s==d or t==e)
            cnt['coprime residual']+=int(G==1)
            cnt['same shifted order']+=int(d==e)
            cnt['both s<d^2']+=int(s<d*d and t<e*e)
            cnt['comparable']+=int(max(d,e)<=2*min(d,e))
            cnt['both s>=d^3']+=int(s>=d**3 and t>=e**3)
            if min(p,q)>10**6 and s==d and t==e and G==1 and ex is None:
                ex=(k,p,q,s,t,S)
    print('anchor',a,'L bits',L.bit_length(),'K',K,'clocks',len(cl),'primes',len({c[0] for c in cl}),'hit indices',len(hits),'total hits',sum(map(len,hits.values())),'pairs',pairs,dict(cnt),'example',ex)
    expected=(9569,5346,76724,96135,22510,18782,20964) if a==1 else (1177,682,1398,1405,7,7,7)
    assert (len(cl),len({c[0] for c in cl}),len(hits),sum(map(len,hits.values())),pairs,cnt['both primitive residual'],cnt['coprime residual'])==expected
    C=[(p,s,b,d) for p,r,s,b,d in cl if s>=d**3]
    print('critical clocks',C)
    assert len(C)==(2 if a==1 else 0)
    assert cnt['both s>=d^3']==0
    for (p,s,b,d),(q,t,c,e) in combinations(C,2):
        if p==q:continue
        G=gcd(s,t)
        if (b-c)%G:continue
        S=lcm(s,t);D=lcm(d,e)
        x=(b+s*((c-b)//G*pow(s//G,-1,t//G)%(t//G)))%S if t//G>1 else b
        assert x%s==b and x%t==c and D==S//gcd(S,x)
        print('critical first simultaneous index',x or S,'period',S,'joint target order',D)
        assert (x or S)>K
    if a==23:
        assert ex==(9296,1037831,1162907,86477,582137,50341461349)
        # Independent exact finite-field order/eligibility check of the generic example.
        for p,r,h,s in [(1037831,518862,319031,86477),(1162907,582137,1271,582137)]:
            assert isprime(p) and (a+L*9296)%r==h and r//gcd(r,L)==s
            def add(A,B):
                if A is None:return B
                if B is None:return A
                x,y=A;u,v=B
                if x==u and (y+v)%p==0:return None
                l=((3*x*x-4*x+2)*pow(2*y,-1,p) if x==u else (v-y)*pow(u-x,-1,p))%p
                z=(l*l+2-x-u)%p;return z,(l*(x-z)-y)%p
            def mul(n):
                A=None;B=(1,1)
                while n:
                    if n&1:A=add(A,B)
                    B=add(B,B);n//=2
                return A
            assert mul(r) is None and all(mul(r//int(q)) is not None for q in factorint(r))
            t=(1-mul(h)[0])%p
            assert (t**6-30*t**4-24*t*t-1)%p==0
            assert pow(2*t*(1-t*t)%p,(p-1)//2,p)==1
        print('generic pair independently verified')
print('PASS')
