#!/usr/bin/env python3
"""Independent exact replay of binary traversal at 609613; stdlib only."""
from math import gcd,isqrt
p,r=609613,304516
S=[42950,85900,218616,261566]
assert all(p%d for d in range(2,isqrt(p)+1))
assert all(76129%d for d in range(2,isqrt(76129)+1))
def add(A,B):
    if A is None:return B
    if B is None:return A
    x,y=A;u,v=B
    if x==u and (y+v)%p==0:return None
    s=((3*x*x-4*x+2)*pow(2*y,-1,p) if x==u else (v-y)*pow(u-x,-1,p))%p
    w=(s*s+2-x-u)%p
    return w,(s*(x-w)-y)%p
A=None;hits=[[],[]]
for n in range(r):
    for j,B in enumerate([A,add(A,(0,0))]):
        if B is None:continue
        t=(1-B[0])%p
        if (t**6-30*t**4-24*t*t-1)%p==0 and pow(2*t*(1-t*t)%p,(p-1)//2,p)==1:
            hits[j].append(n)
    A=add(A,(1,1))
    if A is None:assert n+1==r
assert A is None and hits==[S,[]]
print("hits",hits)
mat=[[next(d for d in range(1,20) if (b-2**d*a)%r<2**d) for b in S] for a in S]
assert mat==[[17,1,12,11],[18,19,11,10],[18,16,17,18],[18,17,1,18]]
print("shortest positive paths",mat)
counts=[sum(max(0,(2**d-1-((s-2**d*85900)%r))//r+1) for s in S) for d in range(1,21)]
assert counts==[0,0,0,0,0,0,0,0,0,1,1,0,1,1,0,1,2,3,7,14]
print("word counts",counts)
assert 2**18<r<=2**19
for a,b,order in [(2**19,140520,19032),(2**27,75276336,6344)]:
    assert (a*85900+b)%r==85900
    assert gcd(a-1,r)==1 and gcd(a,r)==4
    assert pow(a,order,76129)==1
    assert all(pow(a,d,76129)!=1 for d in range(1,order) if order%d==0)
    basin=[x for x in range(r) if (a*x+b)%r==85900]
    assert len(basin)==4 and all((x-85900)%76129==0 for x in basin)
    print("return",a,b,"basin",basin,"nontrivial cycle length",order,"cycles",76128//order)
assert (2**16*1148+41008)==75276336
print("PASS")
