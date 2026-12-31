"""Certified scalable conditional parity bounds from a complete clock CSV."""
from collections import defaultdict, Counter
from math import gcd, lcm, prod
import csv, sys
if hasattr(sys,'set_int_max_str_digits'): sys.set_int_max_str_digits(0)
from decimal import Decimal, localcontext
L=58087565190655
SCALE=10**15
def read(path):
    rows={}
    with open(path) as f:
        for row in csv.DictReader(f):
            p,d,k=map(int,(row['p'],row['r'],row['k_mod_r']))
            if p not in rows:rows[p]=[d,[]]
            assert rows[p][0]==d
            rows[p][1].append(k)
    return rows
def factor(n):
    out={}; q=2
    while q*q<=n:
        if n%q==0:
            e=0
            while n%q==0:n//=q;e+=1
            out[q]=e
        q+=1 if q==2 else 2
    if n>1:out[n]=1
    return out
def one_bound(R,lag=0):
    # B = lcm(L, pairwise gcd(d_p,d_q)). It fixes all shared prime powers.
    exps=defaultdict(list)
    for p,d,h in R:
        for q,e in factor(d).items():exps[q].append(e)
    b=factor(L)
    for q,es in exps.items():
        if len(es)>1:b[q]=max(b.get(q,0),sorted(es)[-2])
    # Residual periods are mutually coprime. No need to construct product B.
    C=[]; first=0; first_upper=0; second=0; uniform_num=1;uniform_den=1
    for p,d,h in R:
        g=prod(q**min(e,b.get(q,0)) for q,e in factor(d).items());u=d//g
        if u==1:continue
        if lag:h=sorted(set(h)^set((x-lag*L)%d for x in h))
        a=Counter(x%g for x in h)
        a={x:min(c,u-c) for x,c in a.items() if min(c,u-c)>0}
        if not a:continue
        w=sum(a.values())
        first+=SCALE*w//d
        first_upper+=(SCALE*w+d-1)//d
        C.append((g,u,a))
        # universal predictor lower bound from private clocks active on ALL B-cosets:
        if len(a)==g:
            m=min(a.values());uniform_num*=u-2*m;uniform_den*=u
    for i,(g,u,a) in enumerate(C):
        for f,v,t in C[:i]:
            common=gcd(g,f)
            if common==1:n=sum(a.values())*sum(t.values())
            else:n=sum(c*z for x,c in a.items() for y,z in t.items() if (x-y)%common==0)
            den=u*v*(g//common)*f
            second+=(SCALE*n+den-1)//den
    lower=max(0, first-2*second)
    # The exact first factor product is usually huge; convert via fixed point.
    uniform=(SCALE*(uniform_den-uniform_num))//(2*uniform_den)
    return dict(n=len(C),first_lower=first,first_upper=first_upper,second_upper=second,lower=lower,uniform=uniform)
def period_bounds(R):
    # q^e unique maximal exponent among the reduced periods: no other clock
    # can hide the q-primary period of this clock if its hit count is not 0 mod q.
    factors=defaultdict(list); detail={}
    for p,d,h in R:
        g=gcd(d,L);u=d//g;counts=Counter(x%g for x in h)
        detail[p]=(g,counts)
        for q,e in factor(u).items():factors[q].append((e,p))
    allclasses=[];someclass=[];class52=[]
    for q,ls in factors.items():
        m=max(e for e,p in ls);tops=[p for e,p in ls if e==m]
        if len(tops)!=1:continue
        p=tops[0];g,counts=detail[p]
        has=[c%q!=0 for c in counts.values()]
        if any(has):someclass.append((q,m,p))
        if len(counts)==g and all(has):allclasses.append((q,m,p))
        if counts.get(52%g,0)%q:class52.append((q,m,p))
    def summarize(a):
        z=prod(q**m for q,m,p in a)
        return dict(factors=len(a),digits=len(str(z)),log10=float(Decimal(z).log10()),max_factor=max((q for q,m,p in a),default=1))
    return list(map(summarize,(allclasses,class52,someclass)))
if __name__=='__main__':
    import sys,json
    rows=read(sys.argv[1])
    for X in [10000,100000,1000000]:
        R=[(p,d,h) for p,(d,h) in rows.items() if 1000<p<=X]
        print('X',X,'tail clocks',len(R),'total eligible',sum(p<=X for p in rows),'hits',sum(len(h) for p,d,h in R),flush=True)
        print('period',period_bounds(R),flush=True)
        for lag in [0,1]:
            b=one_bound(R,lag);print('lag',lag,b,'percent',100*b['lower']/SCALE,'uniform percent',100*b['uniform']/SCALE,flush=True)
