#!/usr/bin/env python3
"""Joint clock CRT and odd-factor switch; run from repository root."""
from pathlib import Path
import json
from math import gcd,lcm,log10,isqrt
clocks={609613:(304516,{42950,85900,218616,261566})}
for p,r,h,c in json.loads(Path("notes/data/pr92_clock_hits_B30000.json").read_text()):
    if c==1:
        rr,hs=clocks.setdefault(p,(r,set()))
        assert rr==r
        hs.update((h,(-h)%r))
def divisors(n):
    q=2
    while q*q<=n:
        if n%q==0:
            yield q
            while n%q==0:n//=q
        q+=1
    if n>1:yield n
def add(A,B,p):
    if A is None:return B
    if B is None:return A
    x,y=A;u,v=B
    if x==u and (y+v)%p==0:return None
    s=((3*x*x-4*x+2)*pow(2*y,-1,p) if x==u else (v-y)*pow(u-x,-1,p))%p
    w=(s*s+2-x-u)%p
    return w,(s*(x-w)-y)%p
def mul(n,p):
    A=None;B=(1,1)
    while n:
        if n%2:A=add(A,B,p)
        B=add(B,B,p);n//=2
    return A
for p,(r,hs) in clocks.items():
    assert all(p%d for d in range(2,isqrt(p)+1))
    assert mul(r,p) is None
    assert all(mul(r//q,p) is not None for q in divisors(r))
    for h in hs:
        Q=mul(h,p);assert Q is not None
        t=(1-Q[0])%p
        assert (t**6-30*t**4-24*t*t-1)%p==0
        assert pow(2*t*(1-t*t)%p,(p-1)//2,p)==1
assert len(clocks)==219 and sum(len(hs) for r,hs in clocks.values())==512
print("PASS listed periods and residues")
a,L=85900,304516
chosen=[(609613,L,a)];skipped=0
def report():
    d=(L-1).bit_length();b=((1-2**d)*a)%L
    assert 0<=b<2**d and (2**d*a+b)%L==a
    assert all(a%r==h for p,r,h in chosen)
    print(len(chosen),d,len(str(L)),log10(L//(L&-L)))
    return d,b
report()
for p,(r,hs) in clocks.items():
    if p==609613:continue
    g=gcd(L,r);h=next((h for h in sorted(hs) if (h-a)%g==0),None)
    if h is None:skipped+=1;continue
    q=r//g;a=(a+L*((h-a)//g*pow(L//g,-1,q)%q))%(L*q)
    L*=q;chosen.append((p,r,h))
    if len(chosen) in (2,4,8,16,32):report()
d,b=report()
assert len(chosen)==58 and skipped==161 and d==629
print("a",a);print("L",L);print("b",b)
L0=lcm(*(r for p,(r,hs) in clocks.items() if p!=609613))
M=lcm(L0,304516)
assert gcd(L0,76129)==1 and (M-1).bit_length()==1226
def active(n):return {p for p,(r,hs) in clocks.items() if n%r in hs}
off=a+4*L0
assert a%304516==85900 and off%304516==255780
assert all(a%r==off%r for p,(r,hs) in clocks.items() if p!=609613)
assert active(a)=={p for p,r,h in chosen}
assert active(off)==active(a)-{609613}
print("Active counts",len(active(a)),len(active(off)))
for n in (a,off):
    d=(M-1).bit_length();b=((1-2**d)*n)%M
    assert (2**d*n+b)%M==n%M and b<2**d
print("PASS both joint return words")
