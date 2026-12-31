"""Exact rational replay of zero_twist_orbit_dyadic_phase.md.
Python 3 standard library. The all-prime sums are supplied by the companion C++ scan.
"""
from fractions import Fraction as Q
from collections import defaultdict
P=(Q(1),Q(1));R=P

def loc(q,p):
    a,b=q.numerator,q.denominator;e=0
    assert a
    while a%p==0:a//=p;e+=1
    while b%p==0:b//=p;e-=1
    return e,Q(a,b)
def mod(q,m):return q.numerator*pow(q.denominator,-1,m)%m
def add(P,R):
    x,y=P;z,v=R;m=(3*x*x-4*x+2)/(2*y) if P==R else (v-y)/(z-x)
    X=m*m+2-x-z;return X,m*(x-X)-y
ph=defaultdict(dict);hits=[];ev=[]
for n in range(1,33):
    z,y=R;t=1-z
    if n==4:assert R==(Q(961,400),Q(21359,8000)) and loc(-z/y,2)[0]==2
    if n==10:assert loc(-z/y,23)[0]==1
    if n<=10:
        if n==10:assert loc(z,23)[0]==-2
        else:
            T=mod(t,23);D=lambda x:x**6-30*x**4-24*x*x-1
            if D(T)%23==0:hits.append((n,T))
    if n%2:
        j=mod(t/8,8); assert j not in ph[n%4];ph[n%4][j]=n
    else:
        d=64*t*(t**6-30*t**4-24*t*t-1)/((1+t*t)*(1-t*t)**3)
        e,h=loc(d,2);assert e%2==0 and mod(h,8) in (1,5);ev.append(mod(h,8))
    R=add(R,P)
assert hits==[(2,18),(8,18)] and (6*18**5-120*18**3-48*18)%23==9
for a in (1,3):
    assert set(ph[a])==set(range(8))
    assert all(ph[a][j]%8==ph[a][-j%8]%8 for j in range(8))
print('23 hits',hits,'depth 1; derivative 9')
print('dyadic chart mod 8 reflection PASS; even twist units',ev)
B=Q('46.4')*Q('11.51')*Q('.2062')
all_tail=12*(Q('2.08')/4*(1+1/Q('46.4'))+2*Q('.6932'))/B
high_tail=6*(Q('2.08')*(Q(9,64)+Q(3,4)/Q('46.4'))+2*Q('.6932')/3)/B
M=(Q(11186861360,10**12)+all_tail)/2+Q(1,240)
Mhi=Q(808800177,2*10**12)+high_tail
lo=Q(1,2)-2*M;hi=Q(1,2)+2*Mhi
pos=Q(1,2)-Q('.114')*hi;neg=Q(1,2)+Q('.113')*lo
assert pos>Q('.433') and neg>Q('.5306')
print('all support tail upper',float(all_tail),'high odd rare tail upper',float(high_tail))
print('rare masses upper',float(M),float(Mhi))
print('mean bounds',float(lo),float(hi))
print('hybrid sign lower bounds',float(pos),float(neg))
