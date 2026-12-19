"""Exact arithmetic replay of notes/full_circle_balanced_reflection.md.
Python 3 + SymPy; canonical local formula, not independent root-number engine.
"""
from fractions import Fraction as Q
from math import gcd
from collections import Counter
from sympy import factorint, symbols, discriminant
t=symbols('t')
assert discriminant(t**6-30*t**4-24*t*t-1,t)==2**6*3**18*23**2
S={(0,1),(1,0),(4,9),(8,1),(9,4),(12,9),(15,0),(15,8)}
def mod(x,m): return x.numerator*pow(x.denominator,-1,m)%m
def w(a,b):return -1 if (mod(a,16),mod(b,16)) in S else 1
def loc(x,p):
    x=Q(x);a,b=x.numerator,x.denominator;e=0
    while a%p==0:a//=p;e+=1
    while b%p==0:b//=p;e-=1
    return e,Q(a,b)
def chi4(x):return 1 if mod(x,4)==1 else -1
def c2(t):
    if t.numerator%2==0:return [1,1,-1,-1][mod(t,8)//2]
    if t.denominator%2==0:return [-1,1,-1,1][mod(1/t,8)//2]
    A=(1-t*t)/(1+t*t); k,a=loc(A,2)
    return 1 if k%2 else chi4(a)
C=Counter(); J=Counter()
for v in range(1,65):
    for u in range(-64,65):
        if gcd(u,v)!=1:continue
        t=Q(u,v);A=(1-t*t)/(1+t*t);B=2*t/(1+t*t)
        F=u**6-30*u**4*v*v-24*u*u*v**4-v**6
        e2,h=loc(F,2);e3,_=loc(F,3)
        B2=w(A,B)*w(A,-B)*chi4(h)
        if u%2==0:assert B2==[-1,1,-1,1][mod(t,8)//2]
        elif v%2==0:assert B2==1
        else:assert B2==-1
        a=mod(A,9);f3=0 if mod(B,3)==0 else {0:2,3:3,6:4}[a]
        B3=(-1)**(e3+f3);assert B3==(-1 if a==0 else 1)
        factors=factorint(abs(F))
        R=w(A,B)*w(A,-B)*(-1)**f3*(-1)**sum(p>=5 and p%4==3 for p in factors)
        G=(1 if F>0 else -1)*B2*B3*(-1)**sum(p>=5 and p%4==3 and e%2==0 for p,e in factors.items())
        assert R==G
        C[B2,B3]+=1
        if abs(u)!=v:J[c2(t),c2(-t),B2]+=1
assert C=={(-1,1):2109,(1,1):2100,(1,-1):436,(-1,-1):394}
assert J=={(1,1,-1):1539,(-1,-1,-1):962,(-1,-1,1):852,(1,1,1):842,(1,-1,1):421,(-1,1,1):421}
print('reflection replay:',C,'total',sum(C.values()))
print('joint dyadic replay:',J)
M=Counter({(1,1,-1):Q(1,12),(-1,-1,-1):Q(1,12),(1,-1,1):Q(1,12),(-1,1,1):Q(1,12),(1,1,1):Q(1,6),(-1,-1,1):Q(1,6)})
M[1,1,-1]+=Q(2,9);M[-1,-1,-1]+=Q(1,9)
assert sum(M.values())==1 and sum(m*b for (c,e,b),m in M.items())==0
assert M[1,1,-1]==Q(11,36) and M[-1,-1,-1]==Q(7,36)
assert sum([Q(1,2),Q(1,6),Q(1,24),Q(1,8)])==Q(5,6)
p=767397887; gamma=.0203994061810861
print('joint lower bound',5/72*(1-2*gamma)*(p-1)/(p+1))
