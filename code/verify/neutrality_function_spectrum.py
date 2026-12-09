"""Reproduce finite-prime calculations for entire neutrality function.
Usage: python neutrality_function_spectrum.py circle_roots_30m.csv.gz
Requires sympy, numpy. Table columns p,t,character,k_residue.
Completeness through B=100000 independently checked by regenerating with
circle_root_sieve.cpp; larger table only used for optional tighter bound.
"""
import math, gzip, collections, sys
import sympy as sp
import numpy as np
B=100000
path=sys.argv[1]
def add(P,Q,p):
    if P is None:return Q
    if Q is None:return P
    x,y=P; a,b=Q
    if x==a:
        if (y+b)%p==0:return None
        m=(3*x*x-4*x+2)*pow(2*y,-1,p)%p
    else:m=(b-y)*pow(a-x,-1,p)%p
    z=(m*m+2-x-a)%p
    return z,(m*(x-z)-y)%p
def neg(Q,p):return None if Q is None else (Q[0],-Q[1]%p)
def table(p,roots):
    targets=[]
    for t in roots:
        x=(1-t)%p;y2=x*(x*x-2*x+2)%p
        if pow(y2,(p-1)//2,p)==1:
            y=int(sp.sqrt_mod(y2,p));targets.append((x,y))
    if not targets:return None
    P=(1,1);m=math.isqrt(p+1+2*math.isqrt(p)+2)+1
    baby={None:0};Q=None;d=0
    for j in range(1,m+1):
        Q=add(Q,P,p)
        if Q is None:d=j;break
        if j<m:baby[Q]=j
    if d:
        rs={r%d for Q in targets for r in ([baby[Q],-baby[Q]] if Q in baby else [])}
    else:
        step=Q;g=step
        for i in range(1,m+2):
            if g in baby:
                d=i*m-baby[g];break
            g=add(g,step,p)
        assert d>0
        nstep=neg(step,p);rs=set()
        for Q in targets:
            g=Q
            for i in range((d-1)//m+1):
                if g in baby:
                    r=(i*m+baby[g])%d;rs.update([r,-r%d]);break
                g=add(g,nstep,p)
    return (d,sorted(rs)) if rs else None
rows=collections.defaultdict(list)
with gzip.open(path,'rt') as f:
    next(f)
    for line in f:
        p,t,c,_=map(int,line.split(','))
        if p>B:break
        if p>=5 and c==1:rows[p].append(t)
active=[]
for p,roots in rows.items():
    out=table(p,roots)
    if out:active.append((p,*out))
print('candidate primes',len(rows),'active',len(active),'first',active[:8])
for cutoff in [83,1000,10000,100000]:
    T=[a for a in active if a[0]<=cutoff]
    print(cutoff,len(T),sum(len(r)/d for p,d,r in T),sum(len(r)/d/p**2 for p,d,r in T))
m=1
for j,(p,d,rs) in enumerate(active[:4],1):
    m=math.lcm(m,d);alive=np.ones(m,dtype=bool)
    for pp,dd,rr in active[:j]:
        for r in rr:alive[r::dd]=False
    print('period',p,m,int(alive.sum()),alive.mean())
for n in [0,1,3,6,7,9]:
    H0=H1=a=0.
    for p,d,rs in active:
        for r in rs:
            if (n-r)%d==0:
                a+=p**-2;H0+=math.pi**2/(3*d*d*p*p)
            else:
                t=math.pi*((n-r)%d)/d
                H0+=math.pi**2/(d*d*p*p*math.sin(t)**2)
                H1+=-2*math.pi**3*math.cos(t)/(d**3*p*p*math.sin(t)**3)
    print(n,a,H0,H1)
# Rigorous fixed-point H(0), H'(0) bounds at n=7.
S=10**32;K=10000;n=7
lo0=lo1=cnt=0
for p,d,rs in active:
    for r in rs:
        for m in range(n-K+(r-(n-K))%d,n+K+1,d):
            if m==n:continue
            a=n-m
            lo0+=S//(p*p*a*a);lo1+=(-2*S)//(p*p*a*a*a);cnt+=1
C=sum(S//(p*p)+1 for p,d,rs in active)
L=30000000
s=np.ones(L+1,dtype=bool);s[:2]=False
for p in range(2,math.isqrt(L)+1):
    if s[p]:s[p*p::p]=False
ps=np.flatnonzero(s[B+1:])+B+1
alltail=sum(S//(int(p)**2)+1 for p in ps)+S//L+1
tail=0;last=0
with gzip.open(path,'rt') as f:
    next(f)
    for l in f:
        p,t,c,_=map(int,l.split(','))
        if p<=B or c!=1 or p==last:continue
        tail+=S//(p*p)+1;last=p
tail+=S//L+1
for label,T in [('all primes',alltail),('archive eligible superset',tail)]:
    upper0=lo0+cnt+(2*C+K-1)//K+(10*T+2)//3
    err1=(2*C+K*K-1)//(K*K)+5*T
    print(label,'tail',T/S,'H0 bounds',lo0/S,upper0/S,'H1 bounds',(lo1-err1)/S,(lo1+cnt+err1)/S)
    a=1/346414885467478394713**2+1/1504836637469463028067**2
    print('imaginary leading term bounds',math.sqrt(a/(upper0/S)),math.sqrt(a/(lo0/S)))
