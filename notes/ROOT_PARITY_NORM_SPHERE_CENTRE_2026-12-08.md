# Central norm-sphere point: exact criterion and finite exclusion sieve (2026-12-08)

Continues ROOT_PARITY_ACTUAL_NORM_MAGNITUDES. AI-authored, independent review pending. Both branches. No proof of H or of an asymptotic frequency of the central point.

The three positive integer norms N_i are products of disjoint populations of distinct eligible good primes. Thus gcd(N_i,N_j)=1 for i!=j, including empty products 1. If two coordinates of the raw normalized sphere coincide, the corresponding two norms are equal and hence both 1. The central positive diagonal (1,1,1)/sqrt(3) is attained exactly when N_1=N_2=N_3=1, equivalently there are no eligible primes at all. It is not simply the condition of even eligible-prime parity. Also the exact raw sphere direction uniquely determines its primitive integer norm triple: if two positive integer triples with gcd 1 lie on the same ray, they are identical. This does not imply that the logarithmic direction determines the triple.

In the 19 complete archived nontrivial rows, the central point occurs at 9P and 3P+T (one of nine original, one of ten translated). These selected small rows do not estimate the asymptotic frequency. On the original branch every central point gives W=+1, so infinitely many central points there would imply H; the converse is not established. On the translated branch the root number at the centre is the finite factor f_n (at 3P+T it is -1). Both logarithmic directions are undefined.

## Finite sieve

Exact finite-field scan executed locally for primes 5<=p<=5000 excluding 23, using J:y^2=x^3-2x^2+2x, P=(1,1), the sextic D(t)=t^6-30t^4-24t^2-1 and eligibility 2t(1-t^2) square nonzero modulo p. A hit of the second branch is obtained from x'=2/x (translation by T); the identity and T cases are dealt with separately. The scan finds the period r_p and all hit classes by walking the orbit from O to O. Mark their residue classes in 2<=n<=1000000. An unmarked index is only a possible central point, since eligible primes beyond 5000 are not checked.

Original: 44 active primes; 721946 of 999999 indices unmarked. Translated: 48 active primes; 776784 of 999999 unmarked. These are upper bounds on the numbers of true central points on these finite windows, not estimates of their actual frequency.

For an all-index upper natural density bound, greedily select clocks by decreasing hit fraction subject to their LCM at most 5000000, then count exactly one full period. Original: primes 83,547,307,149, period 3025932, unmarked 2481036, density <=2481036/3025932 = .8199245719996352. Translated: primes 83,673,1009,1289,631, period 970398, unmarked 873044, density <=873044/970398 = .8996762153260827. These weak bounds are rigorous relative to the local eligibility law and the exact finite enumeration; no independence assumed. A proof that the upper density is zero, or that infinitely many central points exist, is not provided.

## Reproduction

Python 3 with SymPy and NumPy. Same mathematical loop and parameters as the executed scan. No new factorization.

~~~python
from math import lcm
from sympy import primerange
import numpy as np
N=1000000; B=5000
clocks=[[],[]]
for p0 in primerange(5,B+1):
    p=int(p0)
    if p==23: continue
    P=(1,1); Q=None; hits=[[],[]]; r=0
    roots=set(t for t in range(p)
              if (pow(t,6,p)-30*pow(t,4,p)-24*t*t-1)%p==0
              and pow(2*t*(1-t*t)%p,(p-1)//2,p)==1)
    if not roots: continue
    xs={(1-t)%p for t in roots}
    xsT={2*pow(x,-1,p)%p for x in xs if x}
    def add(Q):
        if Q is None: return P
        x,y=Q
        if x==1 and (y+1)%p==0: return None
        m=((3*x*x-4*x+2)*pow(2*y,-1,p) if x==1
           else (y-1)*pow(x-1,-1,p))%p
        z=(m*m+1-x)%p
        return z,(m*(1-z)-1)%p
    while True:
        if Q is not None:
            x,y=Q
            if x in xs: hits[0].append(r)
            if x in xsT: hits[1].append(r)
        elif 0 in xs: hits[1].append(r)
        Q=add(Q); r+=1
        if Q is None: break
    for i in range(2):
        if hits[i]: clocks[i].append((p,r,hits[i]))
for i,cs in enumerate(clocks):
    a=np.ones(N+1,dtype=bool); a[:2]=False
    for p,r,h in cs:
        for t in h: a[t::r]=False
    print(i,'cutoff',B,'clocks',len(cs),'survivors',a.sum(),'of',N-1)
    L=1; sel=[]
    for p,r,h in sorted(cs,key=lambda x:-len(x[2])/x[1]):
        if lcm(L,r)<=5000000:
            L=lcm(L,r); sel.append((p,r,h))
    v=np.ones(L,dtype=bool)
    for p,r,h in sel:
        for t in h: v[t::r]=False
    print('period',L,'survivors',v.sum(),'ratio',v.mean(),
          'primes',[p for p,r,h in sel])
~~~

No modification of main or PR83.
