"""Reconstructed standalone replay of finite CRT and prime-side redundancy audits.
Run with Python 3, numpy and sympy. No prime-size-unbounded certificate is asserted.
"""
from math import gcd,lcm,isqrt,prod
from collections import defaultdict,Counter
from itertools import combinations
from fractions import Fraction
import numpy as np
from sympy import primerange,factorint,isprime

def add(A,B,p):
    if A is None:return B
    if B is None:return A
    x,y=A;u,v=B
    if x==u:
        if (y+v)%p==0:return None
        z=(3*x*x-4*x+2)*pow(2*y,-1,p)%p
    else:z=(v-y)*pow(u-x,-1,p)%p
    w=(z*z+2-x-u)%p
    return w,(z*(x-w)-y)%p
def mul(k,A,p):
    B=None
    while k:
        if k&1:B=add(B,A,p)
        A=add(A,A,p);k>>=1
    return B
def orbit(p):
    P=(1,1);Q=P;a=1;A=set()
    while Q is not None:
        t=(1-Q[0])%p
        if (t**6-30*t**4-24*t*t-1)%p==0 and pow(2*t*(1-t*t)%p,(p-1)//2,p)==1:A.add(a)
        Q=add(Q,P,p);a+=1
    return a,A
def forbidden(r,A):return {(a+u)%r for a in A for u in (-1,1)}
def scan(lo,hi,twice_prime=False):
    for p in primerange(lo,hi):
        t=np.arange(p,dtype=np.int64);t2=t*t%p;t4=t2*t2%p
        roots=np.flatnonzero((t4*t2-30*t4-24*t2-1)%p==0)
        if not len(roots):continue
        sq=np.zeros(p,dtype=bool);sq[t2]=True;sq[0]=False
        targets=[]
        for a in map(int,roots):
            x=(1-a)%p;y2=x*(1+a*a)%p;g=2*a*(1-a*a)%p
            if sq[x] and sq[y2] and sq[g]:targets.append((x,int(np.flatnonzero(t2==y2)[0])))
        if not targets:continue
        f=t*(t2-2*t+2)%p
        N=1+int(np.count_nonzero(f==0))+2*int(np.count_nonzero(sq[f]))
        P=(1,1);r=N
        if twice_prime:
            if N%2 or not isprime(N//2) or N//2==2:continue
            r,A=orbit(p);assert r==N//2 and A
        else:
            for q in factorint(N):
                while r%q==0 and mul(r//q,P,p) is None:r//=q
            assert mul(r,P,p) is None
            b=isqrt(r)+1;B={};Q=None
            for j in range(b):B[Q]=j;Q=add(Q,P,p)
            Q=mul(b,P,p);step=(Q[0],-Q[1]%p) if Q else None
            A=set()
            for V in targets:
                Q=V
                for i in range((r-1)//b+1):
                    if Q in B:
                        a=(i*b+B[Q])%r;assert mul(a,P,p)==V;A.update([a,-a%r]);break
                    Q=add(Q,step,p)
        if A:
            assert not any((a+2)%r in A for a in A)
            assert 0 not in forbidden(r,A)
            yield p,N,r,A
def density(B):
    L=lcm(*(gcd(r,s) for r,s in combinations(B,2)))
    D={r:r//gcd(r,L) for r in B}
    assert all(gcd(D[r],D[s])==1 for r,s in combinations(B,2))
    ds=[prod(Fraction(D[r]-sum((a-c)%gcd(r,L)==0 for a in B[r]),D[r]) for r in B) for c in range(L)]
    return L,ds
# Archived exhaustive order<=450 witness list; this script verifies the witnesses,
# not the completeness of that separate GMP scan.
ps=[83,547,149,197,307,631,757,9391,2293,2549,9283,823]
B=defaultdict(set)
for p in ps:
    r,A=orbit(p);assert A;B[r].update(forbidden(r,A))
L,ds=density(B);print("DENSITY",L,sum(ds)/L,max(ds),ds.count(max(ds)),ds[19])
assert L==1092 and sum(ds)/L==Fraction(14066286604565175,24577563816974168)
assert max(ds)==ds[19]==Fraction(119784000,143169583) and ds.count(max(ds))==96
r,A=orbit(20353);assert r==510 and A=={194,316}
assert {a%51 for a in forbidden(r,A)}<=B[51]
print("REDUNDANT",r,sorted(forbidden(r,A)))
rows=list(scan(5,50001));B=defaultdict(set)
for p,N,r,A in rows:B[r].update(forbidden(r,A))
prior={};stats=Counter();full=[]
for r,aa in sorted(B.items()):
    counts=Counter()
    for a in aa:
        weights=[]
        for mod,bb in prior.items():
            g=gcd(r,mod);hits=sum((a-b)%g==0 for b in bb)
            if hits:weights.append(Fraction(hits*g,mod))
        if 1 in weights:counts["dominated"]+=1
        elif sum(weights)<1:counts["new"]+=1
        else:
            k=next((k for k in range(10000) if all((a+r*k)%mod not in bb for mod,bb in prior.items())),None)
            if k is not None:counts["new_by_witness"]+=1
            else:counts["undecided"]+=1
    if counts["dominated"]==len(aa):full.append(r)
    stats.update(counts);prior[r]=aa
print("SAMPLE",len(rows),len(B),sum(map(len,B.values())),stats,full)
assert len(rows)==344 and len(B)==342 and sum(map(len,B.values()))==1580
assert stats==Counter(new=1514,new_by_witness=50,dominated=16) and full==[510,2886,6591]
for X in [100,1000,10000,100000]:
    first=np.zeros(X+1,dtype=np.int64)
    for r,aa in sorted(B.items()):
        for a in aa:
            j=a if a>=2 else a+r
            vv=first[j:X+1:r];vv[vv==0]=r
    f=first[2:];print("FIRST",X,int(np.count_nonzero(f==0)),int(np.count_nonzero((f>0)&(f<=X))),int(np.count_nonzero(f>X)))
large=list(scan(200000,220000,True))
assert len(large)==9
for p,N,q,A in large:print("WITNESS",p,N,q,sorted(A),sorted(forbidden(q,A)))
print("PASS")
