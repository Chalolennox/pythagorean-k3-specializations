"""Independent finite audit of the nP singleton covering clauses."""
from math import gcd, isqrt, lcm
from collections import defaultdict
import numpy as np
from sympy import primerange, factorint, isprime

B=50000
cuts=[2000,5000,10000,20000,30000,40000,50000]
clauses=set(); singles={}; prime_order=set(); twice_prime=set(); bases=set(); witness={}; nqual=nacc=nclasses=0; mandatory=1

def add(A,B,p):
    if A is None: return B
    if B is None: return A
    x,y=A; X,Y=B
    if x==X:
        if (y+Y)%p==0: return None
        s=(3*x*x-4*x+2)*pow(2*y,-1,p)%p
    else: s=(Y-y)*pow(X-x,-1,p)%p
    z=(s*s+2-x-X)%p
    return z,(s*(x-z)-y)%p

def mul(n,A,p):
    Q=None
    while n:
        if n&1: Q=add(Q,A,p)
        A=add(A,A,p); n//=2
    return Q

cutiter=iter(cuts); cutoff=next(cutiter,None)
def report(Y):
    print('CUTOFF',Y,'qual',nqual,'acc',nacc,'classes',nclasses,'clauses',len(clauses),'single',len(singles),'base',len(bases),'largest',max(singles,default=1),'digits',len(str(mandatory)), flush=True)
for p in primerange(5,B+1):
    while cutoff is not None and p>cutoff:
        report(cutoff); cutoff=next(cutiter,None)
    t=np.arange(p,dtype=np.int64); t2=t*t%p; t4=t2*t2%p
    roots=np.flatnonzero((t4*t2-30*t4-24*t2-1)%p==0)
    if not len(roots): continue
    sq=np.zeros(p,dtype=bool); sq[t2]=True; sq[0]=False
    targets=[]
    for a in map(int,roots):
        x=(1-a)%p; y2=x*(1+a*a)%p; g=2*a*(1-a*a)%p
        if sq[x] and sq[y2] and sq[g]: targets.append(x)
    if not targets: continue
    nqual+=1
    # Exact point count, then order from its factorization.
    vals=t*(t2-2*t+2)%p
    N=1+int(np.count_nonzero(vals==0))+2*int(np.count_nonzero(sq[vals]))
    P=(1,1); r=N
    assert mul(N,P,p) is None
    for q,e in factorint(N).items():
        q=int(q)
        while r%q==0 and mul(r//q,P,p) is None: r//=q
    # Exhaustive orbit, independent of BSGS.
    A=set(); Q=None; X=set(targets)
    for a in range(r):
        if Q is not None and Q[0] in X: A.add(a)
        Q=add(Q,P,p)
    assert Q is None and all((-a)%r in A for a in A) and not any((a+2)%r in A for a in A)
    if not A: continue
    nacc+=1; nclasses+=len(A)
    fs=factorint(r)
    for a in sorted(A):
        c=(a-1)%r; assert c
        C=[]
        for q,e in fs.items():
            q=int(q); v=0; cc=c
            while cc%q==0: cc//=q; v+=1
            if v<e: C.append(q**(v+1))
        C=tuple(sorted(C)); assert C
        clauses.add(C)
        if len(C)!=1: continue
        power=C[0]; q=next(iter(factorint(power))); bases.add(int(q)); mandatory=lcm(mandatory,power)
        singles.setdefault(power,(p,r,a,N))
        if isprime(r): prime_order.add(power)
        if N%2==0 and isprime(N//2) and N//2>2:
            assert r==N//2; twice_prime.add(power)
while cutoff is not None: report(cutoff); cutoff=next(cutiter,None)
print('NONPRIME POWERS', [(x,singles[x]) for x in sorted(singles) if not isprime(x)])
print('PRIME_ORDER',len(prime_order),'TWICE_PRIME_GROUP',len(twice_prime))
print('LARGEST',[(x,singles[x]) for x in sorted(singles,reverse=True)[:10]])
print('MANDATORY',mandatory)
print('ALL SINGLETONS power,p,r,a,N')
for c in sorted(singles): print(c,*singles[c])
