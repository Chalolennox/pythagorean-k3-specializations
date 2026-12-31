"""Exact eligible-clock scan and CRT compensation budgets on one fixed progression.
Uses original nP, outside 2,3,23, and the canonical original-branch root formula.
Run Python 3 with SymPy. No full root-number computations.
"""
from fractions import Fraction as F
from math import gcd,lcm
from sympy import primerange

def add(A,B,p):
    if A is None:return B
    if B is None:return A
    x,y=A;u,v=B
    if x==u and (y+v)%p==0:return None
    s=((3*x*x-4*x+2)*pow(2*y,-1,p) if x==u else (v-y)*pow(u-x,-1,p))%p
    z=(s*s+2-x-u)%p;return z,(s*(x-z)-y)%p
rows=[]
for p in primerange(5,3542):
    if p==23:continue
    A=(1,1);h=1;hits=[]
    while A is not None:
        t=(1-A[0])%p
        if (t**6-30*t**4-24*t*t-1)%p==0 and pow(2*t*(1-t*t)%p,(p-1)//2,p)==1:hits.append(h)
        A=add(A,(1,1),p);h+=1
    if hits:rows.append((p,h,hits))
M=lcm(2,*[r for p,r,h in rows if p<1483]);z=23
assert M==65079936171330232152
assert [p for p,r,h in rows if p<1483 and z%r in h]==[83]
clocks={}
for p,r,hs in rows:
    if p<1483:continue
    g=gcd(M,r);m=r//g
    cs={((h-z)//g*pow(M//g,-1,m))%m for h in hs if (h-z)%g==0} if m>1 else {0 for h in hs if (h-z)%g==0}
    if cs:clocks[p]=(m,cs)
assert clocks[1483][0]==761 and len(clocks[1483][1])==2
assert clocks[3541][0]==5 and len(clocks[3541][1])==1
print('ACTIVE CLOCKS:')
for p,(m,c) in clocks.items():print(p,m,sorted(c))
groups=[]
for p,(m,c) in clocks.items():
    same=[i for i,G in enumerate(groups) if gcd(m,lcm(*[clocks[t][0] for t in G]))>1]
    new=[p]
    for i in reversed(same):new+=groups.pop(i)
    groups.append(new)
print('GROUPS:',groups)
dist={(0,0,0,0):F(1)}
for G in groups:
    L=lcm(*[clocks[p][0] for p in G]);counts={}
    for k in range(L):
        H=[p for p in G if k%clocks[p][0] in clocks[p][1]]
        key=(len(H)%2,int(1483 in H),int(3541 in H),sum(p not in (1483,3541) for p in H))
        counts[key]=counts.get(key,0)+1
    nex={}
    for (b,s,t,i),v in dist.items():
        for (bb,ss,tt,ii),count in counts.items():
            key=(b^bb,s+ss,t+tt,i+ii)
            nex[key]=nex.get(key,F(0))+v*F(count,L)
    dist=nex
assert sum(dist.values())==1
D=lambda test:sum(v for key,v in dist.items() if test(*key))
for name,fn in [('seed',lambda b,s,t,i:s),('p3541 and outside seed',lambda b,s,t,i:t and not s),('p3541 only postseed hit and seed absent',lambda b,s,t,i:t and not s and i==0),('p3541 hit and W3541 positive',lambda b,s,t,i:t and b),('W3541 positive',lambda b,s,t,i:b),('shell nonempty outside seed',lambda b,s,t,i:not s and (t or i)),('odd shell outside seed',lambda b,s,t,i:not s and b),('p3541 only or other intermediate hit and W3541 positive outside seed',lambda b,s,t,i:not s and b and (t or i))]:
    a=D(fn);print(name,a, float(a))
assert D(lambda b,s,t,i:t and not s and i==0)==F(37010091502107595872,190710751389302478575)
assert D(lambda b,s,t,i:b)==F(40723810370333219152,190710751389302478575)
assert D(lambda b,s,t,i:not s and (t or i))==F(24056305669207785963,110878343830989813125)
