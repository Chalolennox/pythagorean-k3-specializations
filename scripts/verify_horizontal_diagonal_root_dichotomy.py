"""Exact forced absolute-sign proportions if the joint diagonal product is fixed."""
from fractions import Fraction as Q
from collections import defaultdict
from functools import lru_cache
from math import lcm,gcd
from pathlib import Path
import sys
M=lcm(20,2058)
L=lcm(M,163,3872025)
assert M==20580 and L==865924182900 and gcd(M,3872025)==15 and gcd(163,M*3872025)==1
alo=Q(4821562479,16310924966);ahi=Q(477465708401,1614387789944)
blo=Q(830992704,8155462483);bhi=Q(41151815891,403596947486)
am=(alo+ahi)/2;bm=(blo+bhi)/2
def val(t,a=am,b=bm):return t[0]+t[1]*a+t[2]*b
def bounds(t):
    v=[val(t,a,b) for a in (alo,ahi) for b in (blo,bhi)]
    return min(v),max(v)
def plus(x,y):return tuple(a+b for a,b in zip(x,y))
def minus(x,y):return tuple(a-b for a,b in zip(x,y))
def scale(x,c):return tuple(c*a for a in x)
def mod(t):
    k=val(t)//1;w=(t[0]-k,t[1],t[2])
    lo,hi=bounds(w);assert 0<=lo<=hi<=1
    return w
def angle(j):
    arcs=[(mod((0,-(i+1),1)),mod((0,-i,-1))) for i in range(j)]
    cuts=sorted({(0,0,0),(1,0,0),*(x for ar in arcs for x in ar)},key=val)
    for a,b in zip(cuts,cuts[1:]):assert bounds(minus(b,a))[0]>0
    weights=[(0,0,0)]*(1<<j)
    for a,b in zip(cuts,cuts[1:]):
        q=(val(a)+val(b))/2;m=0
        for i,(l,r) in enumerate(arcs):
            x,y=val(l),val(r)
            m|=int(x<q<y if x<y else (q>x or q<y))<<i
        weights[m]=plus(weights[m],minus(b,a))
    assert tuple(map(sum,zip(*weights)))==(1,0,0)
    return weights
def chi(x,p):
    a=pow(x%p,(p-1)//2,p)
    return 0 if not a else 1 if a==1 else -1
def eds(p):
    @lru_cache(None)
    def psi(n):
        if n<0:return -psi(-n)%p
        if n<=4:return [0,1,2,3,-20][n]%p
        m=n//2
        if n%2:return (psi(m+2)*psi(m)**3-psi(m-1)*psi(m+1)**3)%p
        return psi(m)*(psi(m+2)*psi(m-1)**2-psi(m-2)*psi(m+1)**2)*pow(2,-1,p)%p
    return psi
p1,p2=23,4241
ps1,ps2=eds(p1),eds(p2)
def good(n):return n%10 not in (1,8) and n%1029 not in (1,1027)
def K1(n):return (-1)**n*chi(ps1(n-1)*ps1(n+2),p1)*chi(ps2(n-1)*ps2(n+2),p2)
sm=[]
for n in range(M,2*M):
    if not good(n):sm.append(None);continue
    z=K1(n);assert z in (-1,1) and K1(n+M)==z
    sm.append(int(z<0))
assert sm.count(0)==sm.count(1)==8216
def small_bins(j):
    out=defaultdict(int)
    for n in range(M):
        a=[sm[(n+i)%M] for i in range(j)]
        if None in a:continue
        out[n%15,sum(v<<i for i,v in enumerate(a))]+=1
    return out
if sys.argv[1]=='--shapes':
    for j in (2,4,5,6):print(j,0)
    sys.exit()
big={}
with Path(sys.argv[1]).open() as f:
    for line in f:
        p,j,code,g,mask,c=map(int,line.split())
        if code==0 and j<=6:big[p,j,g,mask]=c
def fwht(a):
    a=list(a);h=1
    while h<len(a):
        for j in range(0,len(a),2*h):
            for i in range(j,j+h):
                x,y=a[i],a[i+h];a[i]=x+y;a[i+h]=x-y
        h*=2
    return a
def counts(j):
    k=1<<j
    bins=[[0]*k for _ in range(15)]
    for (g,m),c in small_bins(j).items():bins[g][m]+=c
    u=fwht([big[307,j,0,a] for a in range(k)])
    s=[0]*k
    for g in range(15):
        t=fwht(bins[g]);v=fwht([big[7743563,j,g,a] for a in range(k)])
        for a in range(k):s[a]+=t[a]*u[a]*v[a]
    s=fwht(s);assert all(x>=0 and x%k==0 for x in s)
    return [x//k for x in s]
P={}
for j in range(1,7):
    c=counts(j)
    sectors=angle(j)
    print('j',j,'usable',float(Q(sum(c),L)))
    P[j]=[]
    for target in range(1<<j):
        m=(0,0,0)
        for a,w in enumerate(sectors):m=plus(m,scale(w,Q(c[a^target],L)))
        P[j].append(m);assert bounds(m)[0]>=0
    assert tuple(map(sum,zip(*P[j])))==(Q(sum(c),L),0,0)
P[7]=[(0,0,0)]*128;P[8]=[(0,0,0)]*256
assert not small_bins(7)
q=sum(x[0] for x in P[1]);assert tuple(map(sum,zip(*P[1])))==(Q(48779231059,61851727350),0,0)
print('joint density',q)
print('A+/- density',[(float(val(x)),x,tuple(map(float,bounds(x)))) for x in P[1]])
B=[(0,0,0),(0,0,0)];mass=(0,0,0);vertices=(0,0,0)
for j in range(1,7):
    for m,p in enumerate(P[j]):
        e=p
        for a in (0,1):
            e=minus(e,P[j+1][a+2*m])
            e=minus(e,P[j+1][m+(a<<j)])
        for a in (0,1):
            for b in (0,1):e=plus(e,P[j+2][a+2*m+(b<<(j+1))])
        assert bounds(e)[0]>=0
        mass=plus(mass,scale(e,j));vertices=plus(vertices,scale(e,j+1))
        for b in (0,1):
            bit=ones=0
            for r in range(j):
                bit^=((m>>r)&1)^b
                ones+=bit
            B[b]=plus(B[b],scale(e,min(ones,j+1-ones)))
assert mass==(q,0,0)
print('forced-edge component vertex density',vertices,float(val(vertices)))
for b in (0,1):
    print('fixed Q',(-1)**b,'min absolute sign density',float(val(B[b])), 'exact', B[b],
          'bounds',tuple(map(float,bounds(B[b]))))
print('periodic transition uniform Q-status density',float(q*(am-2*bm)), 'bounds',
      float(q*(alo-2*bhi)),float(q*(ahi-2*blo)))
print('PASS')
assert bounds(B[0])[0]>Q(3118221612,10**10)
assert bounds(B[1])[0]>Q(3118212046,10**10)
assert bounds(B[1])[1]<bounds(B[0])[0]
assert bounds(P[1][0])[0]>Q(3943225569,10**10)
assert bounds(P[1][1])[0]>Q(3943252801,10**10)
assert q*(alo-2*bhi)>Q(723016131,10**10)
print('CERTIFIED dichotomy bounds PASS')
# Exhaustive independent check of the short-block objective and correction inequality.
from itertools import product
cases=0
for j in range(1,7):
    for a in product((-1,1),repeat=j):
        for e in (-1,1):
            pref=[1]
            for s in a:pref.append(pref[-1]*e*s)
            target=min(pref.count(1),pref.count(-1))
            exact=j+1
            for w in product((-1,1),repeat=j+1):
                errors=sum(w[i]*w[i+1]!=e*a[i] for i in range(j))
                minority=min(w.count(1),w.count(-1))
                assert minority+3*errors>=target
                if not errors:exact=min(exact,minority)
                cases+=1
            assert exact==target
print('PASS',cases,'exhaustive block assignments')
