"""Exact integer recurrence, divisibility and primitive-block replay.
Derived with ChatGPT; independent human review pending.
Python 3 standard library. No prime factorization or modular-root oracle.
"""
from fractions import Fraction
from math import gcd
import sys
sys.set_int_max_str_digits(0)
N=121
A=[0,1,-1]; B=[0,1,2]
for n in range(2,N):
    p=B[n]**2-A[n]**2; q=A[n]**2-2*B[n]**2
    assert p%B[n-1]==0 and q%A[n-1]==0
    B.append(p//B[n-1]); A.append(q//A[n-1])
    assert gcd(A[-1],B[-1])==1
for n in range(2,N):
    assert A[n+1]*B[n-1]+A[n-1]*B[n+1]==2*A[n]*B[n]
    assert (Fraction(A[n],B[n])*Fraction(A[n+1],B[n+1]))**2- Fraction(A[n],B[n])**2-Fraction(A[n+1],B[n+1])**2+2+2*Fraction(A[n],B[n])*Fraction(A[n+1],B[n+1])==0
for n in range(1,N+1):
    for m in range(1,n+1):
        g=gcd(m,n)
        assert gcd(B[m],B[n])==abs(B[g])
        assert gcd(A[m],A[n])==(abs(A[g]) if (m//g)%2 and (n//g)%2 else 1)
from math import prod
D=lambda n:[d for d in range(1,n+1) if n%d==0]
Ap=[0]; Bp=[0]
for n in range(1,N+1):
    bd=prod(Bp[d] for d in D(n) if d<n)
    ad=prod(Ap[d] for d in D(n) if d<n and (n//d)%2)
    assert abs(B[n])%bd==0 and abs(A[n])%ad==0
    Bp.append(abs(B[n])//bd); Ap.append(abs(A[n])//ad)
    assert prod(Bp[d] for d in D(n))==abs(B[n])
    assert prod(Ap[d] for d in D(n) if (n//d)%2)==abs(A[n])
# d=2u or -w; cancel repeated blocks, not necessarily pairwise coprime.
from collections import Counter
print('n,branch,radicand_digits,nontrivial_blocks,largest_block_digits,neighbor_digits,indices')
for n in (4,10,16,20,30,50,60,90,100,120):
    for branch, seq, prim in (('P',B,Bp),('T',A,Ap)):
        ds=abs((2 if branch=='P' else 1)*seq[n-1]*seq[n+1])
        cnt=Counter(d for j in (n-1,n+1) for d in D(j) if branch=='P' or (j//d)%2)
        inds=[d for d,k in cnt.items() if k%2 and prim[d]>1]
        vals=[prim[d] for d in inds]
        if branch=='P': vals.append(2)
        assert ds%prod(vals)==0
        sq=ds//prod(vals)
        assert __import__('math').isqrt(sq)**2==sq
        print(n,branch,len(str(ds)),len(vals),max(len(str(x)) for x in vals),max(len(str(abs(seq[j]))) for j in (n-1,n+1)),inds,sep=',')
for m,n in ((2,4),(3,10),(9,20),(25,50),(70,120)):
    for seq in (A,B):
        left=prod(Fraction(seq[j-1]*seq[j+1],seq[j]**2) for j in range(m,n+1))
        assert left==Fraction(seq[m-1]*seq[n+1],seq[m]*seq[n])
print('PASS recurrence, gcd, primitive blocks, telescoping; N=',N)
