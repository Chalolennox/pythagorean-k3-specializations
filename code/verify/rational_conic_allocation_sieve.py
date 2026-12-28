# python3 -B code/verify/rational_conic_allocation_sieve.py
# Python 3.10+, SymPy, NumPy, assertions enabled. Observed runtime about 0.7 s.
"""Finite cutoff rational-conic allocation sieve; no full factorization."""
import numpy as np
from sympy import primerange
H=500
A=np.arange(-H,H+1,dtype=np.int64)[:,None]
B=np.arange(1,H+1,dtype=np.int64)[None,:]
valid=(A!=0)&(np.abs(A)<B)&(np.gcd(A,B)==1)
mask=valid.copy()
weights=[0.,0.,0.,0.]
nb=[0]*4
print('total',int(valid.sum()))
for p in primerange(5,10001):
    if p==23:continue
    p=int(p)
    r=np.arange(p,dtype=np.int64)
    s=r*r%p
    vals=((((((s+90)*s+111)*s-468)*s+111)*s+90)*s+1)%p
    roots=r[vals==0]
    bad=[]
    for x in roots:
        x=int(x)
        c=0 if p%3==1 else 2
        c+=0 if pow(x*(1-x*x)%p,(p-1)//2,p)==1 else 1
        nb[c]+=1
        weights[c]+=1/(p+1)
        if c==3:bad.append(x)
    for x in bad:
        for b in range(1,H+1):
            start=(x*b+H)%p
            mask[start::p,b-1]=False
    if p in (97,997,4999,9973):
        print(p,'roots',nb,'harmonic',weights,
              'survive',int(mask.sum()),'paired',int((mask & mask[::-1,:]).sum()))
