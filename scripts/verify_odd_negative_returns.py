"""Integer enclosures for the odd-index return law. Standard Python."""
from fractions import Fraction as Q
from math import isqrt

def D(t):
    return t**6-30*t**4-24*t**2-1

N=10000
assert D(Q(5548,1000))<0<D(Q(5549,1000))
assert Q(7190,N-7190)**2 < Q(6548,1000)
assert Q(7191,N-7191)**2 > Q(6549,1000)
scale=10**10
def bounds(start):
    low=high=0
    for i in range(start,N):
        a,b=sorted((abs(2*i-N),abs(2*i+2-N)))
        lo=a*a*N*N+(N-i-1)**4
        hi=b*b*N*N+(N-i)**4
        num=(2*N*scale)**2
        low+=isqrt(num//hi)
        high+=isqrt(num//lo)+1
    return low,high

L,U=bounds(0)
A,B=bounds(N//2)
wlo,whi=Q(A,2*U),Q(B,2*L)
elo,ehi=Q(bounds(7191)[0],U),Q(bounds(7190)[1],L)
print("omega",float(wlo),float(whi),"ell",float(elo),float(ehi))
assert Q(2954,10000)<wlo<whi<Q(2960,10000)
assert Q(203,1000)<elo<ehi<Q(205,1000)

for j in (1,3,4,6):
    k=int(2*j*wlo)
    assert k+ehi<2*j*wlo<2*j*whi<k+1-ehi
ulo,uhi=4*wlo-1,4*whi-1
vlo,vhi=3-10*whi,3-10*wlo
assert 0<vlo<vhi<ulo<uhi<elo and ulo+vlo>ehi
assert ehi<2-6*whi and 3*(2-6*wlo)<1-ehi
print('PASS: returns 4,10,14 and four disjoint translates at step 6')
