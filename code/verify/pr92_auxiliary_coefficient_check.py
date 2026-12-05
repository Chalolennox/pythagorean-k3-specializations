#!/usr/bin/env python3
"""AI-authored (ChatGPT), 2026-12-05. No human review.
Standalone stdlib replay of finite quotient/coefficient certificates from executed JS
calculations. The extension-field traces are supplied as coordinates; their origin
is recorded in the research note. Does not repeat the million-prime scan.
Python reconstruction runtime unmeasured; original JS calculations executed.
"""
from itertools import combinations, product
from math import gcd

cases = [
    (547,5,510,51,[(285,169),(49,458)],(1,3),[5]),
    (9283,11,9174,417,[(9228,3994),(7327,6315)],(1,7),[10]),
    (26237,13,26208,1008,[(13779,876),(19611,16018),(6628,7093)],(1,5,6),[13,5,10]),
]
for p,q,N,r,aux,expected_logs,expected_minima in cases:
    def add(A,B):
        if A is None:return B
        if B is None:return A
        x,y=A;u,v=B
        if x==u and (y+v)%p==0:return None
        k=((3*x*x-4*x+2)*pow(2*y,-1,p) if x==u else (v-y)*pow((u-x)%p,-1,p))%p
        z=(k*k+2-x-u)%p
        return z,(k*(x-z)-y)%p
    def mul(n,A):
        if n<0:
            return mul(-n,None if A is None else (A[0],-A[1]%p))
        B=None
        while n:
            if n&1:B=add(B,A)
            A=add(A,A);n//=2
        return B
    squares={x*x%p for x in range(1,p)}
    count=1+sum(1 if (f:=x*(x*x-2*x+2)%p)==0 else 2 if f in squares else 0 for x in range(p))
    assert count==N
    P=(1,1)
    assert mul(r,P) is None and N%r==0
    for d in range(1,r):
        assert mul(d,P) is not None
    assert N%q==0 and (N%(q*q)!=0 or (p-1)%q!=0)
    images=[]
    for x,y in aux:
        assert (y*y-x*(x*x-2*x+2))%p==0
        assert mul(N,(x,y)) is None
        images.append(mul(N//q,(x,y)))
    assert all(W is not None and mul(q,W) is None for W in images)
    logs=tuple(next(j for j in range(q) if mul(j,images[0])==W) for W in images)
    assert logs==expected_logs
    print("p,q,N,r,logs",p,q,N,r,logs)
    minima=[]
    for i,j in combinations(range(len(aux)),2):
        # (q,0) is always a relation, so the exhaustive box [-q,q]^2 suffices.
        s,a,b=min((a*a+b*b,a,b) for a,b in product(range(-q,q+1),repeat=2)
                  if (a or b) and (a*logs[i]+b*logs[j])%q==0
                  and (a>0 or (a==0 and b>0)))
        W=add(mul(a,aux[i]),mul(b,aux[j]))
        assert mul(N//q,W) is None
        print("pair",i,j,"minimum",s,"coefficients",a,b,"W",W)
        minima.append(s)
    assert minima==expected_minima
    if p==26237:
        W=add(add(aux[0],aux[1]),mul(-1,aux[2]))
        W2=add(aux[0],mul(2,aux[2]))
        assert W==(24832,10982) and W2==(13858,16966)
        assert mul(N//q,W) is None and mul(N//q,W2) is None
        print("two independent coefficient vectors",(1,1,-1),(1,0,2),"points",W,W2)
# F.2 relation space on the nine square classes:
rel=[7^56,7^448]
ys=[5,6,5<<3,6<<3,5<<6,6<<6]
span={0}
for v in rel+ys:span|={u^v for u in span}
assert len(span)==256
print("rank modulo the two F.2 relations = 6")
print("PASS")
