#!/usr/bin/env python3
"""AI-authored (ChatGPT), 2026-12-05; no human review.
Reconstruction of executed JS scans on the archived accessible-class gzip.
Requires Python 3 and SymPy. Reconstructed script not separately executed;
runtime unmeasured. No new prime scan; relies on archived exact r and A_p.
Run from repository root.
"""
import ast,gzip
from collections import Counter
from math import isqrt
from sympy import Poly, symbols, factor_list, factorint, sqrt_mod
x=symbols("x")
h=x**6-6*x**5-15*x**4+100*x**3-189*x**2+162*x-54
names=("eligible","cyclic","c2","c6","c12","rational","squarex","annihilated")
hist={k:Counter() for k in names}
rows=[]
window=[]
fallback=0
with gzip.open("notes/data/pr92_accessible_classes_1e6.txt.gz","rt") as f:
    data=[(int(r),int(p),ast.literal_eval(A)) for tag,r,p,A in (line.split(maxsplit=3) for line in f)]
assert len(data)==5123
for r,p,A in data:
    def add(U,V):
        if U is None:return V
        if V is None:return U
        a,b=U;c,d=V
        if a==c and (b+d)%p==0:return None
        k=((3*a*a-4*a+2)*pow(2*b,-1,p) if a==c else (d-b)*pow((c-a)%p,-1,p))%p
        z=(k*k+2-a-c)%p
        return z,(k*(a-z)-b)%p
    def mul(n,U):
        V=None
        while n:
            if n&1:V=add(V,U)
            U=add(U,U);n//=2
        return V
    def neg(U):return None if U is None else (U[0],-U[1]%p)
    P=(1,1)
    b=isqrt(r-1)+1
    tab={};U=None
    for j in range(b):
        tab[U]=j;U=add(U,P)
    step=neg(U)
    def dlog(Q):
        for i in range((r+b-1)//b):
            j=tab.get(Q)
            if j is not None and i*b+j<r:return i*b+j
            Q=add(Q,step)
        return None
    C={k:0 for k in names};eligible=[];points=[]
    for f,e in factor_list(Poly(h,x,modulus=p))[1]:
        if f.degree()!=1:continue
        a,b0=map(int,f.all_coeffs())
        z=-b0*pow(a,-1,p)%p
        y=sqrt_mod(z*(z*z-2*z+2)%p,p)
        if y is None or y==0:continue
        Q=(z,int(y));t=(1-z)%p
        elig=pow(2*t*(1-t*t)%p,(p-1)//2,p)==1
        points.append((Q,elig));C["rational"]+=1
        C["squarex"]+=pow(z,(p-1)//2,p)==1
        C["annihilated"]+=mul(r,Q) is None
        j=dlog(Q)
        if j is not None:
            C["cyclic"]+=1
            if elig:
                C["eligible"]+=1
                eligible.extend((j,(-j)%r))
        for nm,c in (("c2",2),("c6",6),("c12",12)):
            C[nm]+=dlog(mul(c,Q)) is not None
    assert sorted(eligible)==sorted(A),(p,eligible,A)
    for k in names:hist[k][C[k]]+=1
    rows.append((r,p,A,C))
    B=isqrt(4*p);lo=(p+1-B+r-1)//r;hi=(p+1+B)//r
    assert lo<=hi
    if lo==hi:N=lo*r
    else:
        fallback+=1
        sq={j*j%p for j in range(1,p)}
        N=1+sum(1 if (f:=z*(z*z-2*z+2)%p)==0 else 2 if f in sq else 0 for z in range(p))
    assert N%r==0 and mul(N,P) is None
    for q0 in factorint(N//r):
        q=int(q0)
        if q<3 or q**4<=p or q*q>=p:continue
        if N%(q*q)==0 and (p-1)%q==0:
            window.append((p,q,N,r,"noncyclic-or-unknown"));continue
        assert mul(N//q,P) is None
        k=sum(mul(N//q,Q) is None for Q,e in points)
        ke=sum(e and mul(N//q,Q) is None for Q,e in points)
        window.append((p,q,N,r,len(points),k,ke))
assert fallback==2
assert sorted(window)==[(547,5,510,51,2,1,1),(9283,11,9174,417,2,1,1),(26237,13,26208,1008,4,1,1)]
for k in names:print(k,[hist[k][j] for j in range(7)])
print("window",sorted(window),"point-count fallbacks",fallback)
rows.sort(key=lambda z:(z[0],z[1]))
for X in (1000,10000,100000):
    first=[None]*(X+1)
    for r,p,A,C in rows:
        for a in {(j+u)%r for j in A for u in (-1,1)}:
            for m in range(a if a>=2 else a+r,X+1,r):
                if first[m] is None:first[m]=(r,C)
    hh={k:Counter() for k in names}
    for rec in first[2:]:
        if rec is None or rec[0]<=X:continue
        for k in names:hh[k][rec[1][k]]+=1
    print("first",X,{k:[hh[k][j] for j in range(7)] for k in names})
print("PASS")
