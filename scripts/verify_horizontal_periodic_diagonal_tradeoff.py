"""Sharp tradeoff of absolute sign minority and periodic diagonal approximation."""
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
from itertools import product
from functools import lru_cache
from collections import defaultdict
import sys
# Refine the established elementary integral enclosure (integer Riemann sums).
# g(w)=2/sqrt((1-2*w)^2+w^4), x=((1-w)/w)^2.
N=2_000_000;S=10**10
def D(t):return t**6-30*t**4-24*t**2-1
def d(j):
    w=F(j,N)
    return D(1-((1-w)/w)**2)
a,b=1,N//2
assert d(a)>0>d(b)
while b-a>1:
    m=(a+b)//2
    if d(m)>0:a=m
    else:b=m
stops={a,b,N//2,N};sums={};lo=hi=0;A=2*N*N*S
for j in range(N):
    x=N-2*j;y=x-2
    mn=0 if y<=0<=x else min(x*x,y*y)
    mx=max(x*x,y*y)
    hmin=mn*N*N+j**4;hmax=mx*N*N+(j+1)**4
    assert hmin>0
    lo+=isqrt(A*A//hmax);hi+=isqrt(A*A//hmin)+1
    if j+1 in stops:sums[j+1]=(lo,hi)
alo=F(sums[N//2][0],2*hi);ahi=F(sums[N//2][1],2*lo)
blo=F(sums[a][0],2*hi);bhi=F(sums[b][1],2*lo)
assert F(4821562479,16310924966)<alo<ahi<F(477465708401,1614387789944)
assert F(830992704,8155462483)<blo<bhi<F(41151815891,403596947486)
dlo,dhi=alo-2*bhi,ahi-2*blo
assert 0<dlo<dhi<F(1,10)
print('alpha enclosure',alo,ahi,'beta enclosure',blo,bhi)
print('delta enclosure',dlo,dhi,float(dlo),float(dhi))
# Negative arcs of T across any joint block (length <=6) are disjoint:
# circular distances of j*alpha from integers exceed delta, j=1,...,5.
for h in range(1,6):
    k=(h*alo)//1
    assert k==(h*ahi)//1
    assert min(h*alo-k,k+1-h*ahi)>dhi

# Reuse earlier finite-orbit scan of j successive usable rails. No sign
# mask needed: the domain U depends only on zero masks and small rung masks.
L=432962091450;big={};onebit={}
with Path(sys.argv[1]).open() as f:
    for line in f:
        p,j,code,g,mask,c=map(int,line.split())
        if code==0 and j<=6:big[p,j,g]=big.get((p,j,g),0)+c
        if code==0 and j==1:onebit[p,g,mask]=c
def good(n):return n%10 not in (1,8) and n%1029 not in (1,1027)
U=[F(0)]
for j in range(1,7):
    sm=[0]*15
    for n in range(10290):
        if all(good(n+k) for k in range(j)):sm[n%15]+=1
    count=sum(sm[g]*big[307,j,0]*big[7743563,j,g] for g in range(15))
    U.append(F(count,L))
U+=[F(0),F(0)]
assert U[1:7]==[F(48779231059,61851727350),F(42069515426,72160348575),
                F(82918533896,216481045725),F(24534656957,86592418290),
                F(5798217139,30925863675),F(63943562,687241415)]
assert not any(all(good(n+k) for k in range(7)) for n in range(10290))
B=[F(0)]+[U[j]-2*U[j+1]+U[j+2] for j in range(1,7)]
assert all(b>=0 for b in B) and sum(j*B[j] for j in range(1,7))==U[1]
print('exact block densities',B[1:])

# For any periodic predictor, the finite mask e is fixed on a residue class.
# Real mask is 0 with probability 1-j*delta and exactly any one bit with
# probability delta. For each desired transition mask x, optimize over all
# actual masks y: minority of absolute signs + lambda * #mismatched transitions.
def minority(m,j):
    bit=ones=0
    for i in range(j):
        bit^=(m>>i)&1;ones+=bit
    return min(ones,j+1-ones)
total_checks=0
for lam in (1,2,3):
    C=F(0)
    for j in range(1,7):
        costs=[min(minority(y,j)+lam*(x^y).bit_count() for y in range(1<<j)) for x in range(1<<j)]
        goal=sum(min(lam,i,j+1-i) for i in range(1,j+1))
        for e in range(1<<j):
            b=costs[e]
            c=sum(costs[e^(1<<i)] for i in range(j))-j*b
            # All expected costs affine in delta: endpoint checks exact.
            assert min(b+(c-goal)*dlo,b+(c-goal)*dhi)>=0,(lam,j,e,b,c,goal)
            if e==0:assert b==0 and c==goal
            total_checks+=1
        C+=B[j]*goal
    print('lambda',lam,'exact slope',C,'bound',C*dlo,C*dhi,float(C*dlo),float(C*dhi))
    if lam==1:assert C==U[1]
    if lam==2:assert C==F(101458337041,86592418290)
    if lam==3:assert C==F(588466725151,432962091450)
print('PASS',total_checks,'finite periodic-mask optimizations')

# Exact period-two projection of A_n=K_n T(n alpha), n=m-1.
# Under an eventually constant absolute root sign, Q_1(m)=A_(m-1).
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
p1,p2=23,4241;w1,w2=eds(p1),eds(p2)
M=20580
def K1(n):return (-1)**n*chi(w1(n-1)*w1(n+2),p1)*chi(w2(n-1)*w2(n+2),p2)
small=defaultdict(int)
for n in range(M,2*M):
    if not good(n):continue
    z=K1(n);assert z in (-1,1) and K1(n+M)==z
    small[n%15,n%2,int(z<0)]+=1
counts={}
for e in (0,1):
    for s in (0,1):
        counts[e,s]=sum(small[g,e,a]*onebit[307,0,b]*onebit[7743563,g,c]
                        for g in range(15) for a,b,c in product((0,1),repeat=3)
                        if a^b^c==s)
assert counts=={(0,0):170727019176,(0,1):170727543336,
                (1,0):170726153962,(1,1):170728518352}
assert sum(counts.values())==2*L*U[1]
corr=F(sum((-1)**(e+s)*c for (e,s),c in counts.items()),2*L)
assert corr==F(2921,1374482830)
# On each residue, T has mean 1-2delta.
cmin,cmax=corr*(1-2*dhi),corr*(1-2*dlo)
agree_min,agree_max=(1+cmin/U[1])/2,(1+cmax/U[1])/2
print('period-two finite counts',counts,'signed finite mean',corr)
print('A alternation correlation per index',float(cmin),float(cmax))
print('A alternation agreement conditional on U',float(agree_min),float(agree_max))
assert agree_min>F(5000010999,10**10) and agree_max<F(5000011000,10**10)
# The following conservative bounds will be used in the theorem.
assert U[1]*dlo>F(7240648,10**8)
assert F(101458337041,86592418290)*dlo>F(10757273,10**8)
assert F(588466725151,432962091450)*dlo>F(12478615,10**8)
print('PASS exact alternation baseline and robust bounds')
