"""Exact sparse-cutoff refinement and certified finite-shell lower bounds.
Run with Python 3 and g++17. Optionally pass a previously generated eligible CSV.
No full orbit factorization or full root-number assertion.
"""
import csv,sys,subprocess
from collections import defaultdict
from math import gcd,lcm
from pathlib import Path
if len(sys.argv)>1:path=Path(sys.argv[1])
else:
    src=Path(__file__).resolve().parent
    exe=Path('/tmp/pr93_sparse_eligible_scan')
    subprocess.run(['g++','-O3','-std=c++17',str(src/'pr93_sparse_cutoff_eligible_scan.cpp'),'-o',str(exe)],check=True)
    path=Path('/tmp/pr93_sparse_eligible_2m.csv')
    with path.open('w') as f:subprocess.run([str(exe),'2000000'],stdout=f,check=True)
rows=[tuple(int(row[k]) for k in ('p','r','h')) for row in csv.DictReader(path.open())]
assert len(rows)==22558 and len({r[0] for r in rows})==9674
assert len([r for r in rows if r[0]<=1000000])==11894
assert len({r[0] for r in rows if r[0]<=1000000})==5123
M=65079936171330232152;z=23
assert M==lcm(2,*[r for p,r,h in rows if p<1483])
def strip761(r):
    while r%761==0:r//=761
    return r
def clocks(L,B):
    C=defaultdict(set);R={}
    for p,r,h in rows:
        if p>B:break
        g=gcd(L,r);m=r//g
        if (h-z)%g:continue
        C[p].add(((h-z)//g*pow(L//g,-1,m))%m if m>1 else 0)
        R[p]=m
    return C,R
S=10**15
lo=lambda a,b:a*S//b
hi=lambda a,b:(a*S+b-1)//b
def moments(L,A,B,seed=None):
    D,R=clocks(L,B)
    Q=[p for p in D if A<p<=B]
    def inter(p,q):
        m,n=R[p],R[q];g=gcd(m,n)
        c=sum((a-b)%g==0 for a in D[p] for b in D[q])
        return c,m//g*n
    s1=sum(lo(len(D[p]),R[p]) for p in Q)
    s2=sum(hi(*inter(p,q)) for i,p in enumerate(Q) for q in Q[:i])
    si=sum(hi(*inter(seed,p)) for p in Q) if seed else 0
    return len(Q),s1,s2,si,s1-2*s2-si
for B,expected in [(3541,211218958824365),(10000,259101863895426),(100000,288045676659187),(1000000,294426024965381)]:
    a=moments(M,1483,B,1483);assert a[-1]==expected
    print('original shell',B,a)
# Anchor sextic and projective modular ladder.
w=[0,1,2,3,-20]
for j in range(5,25):
    m=j//2
    w.append(w[m+2]*w[m]**3-w[m-1]*w[m+1]**3 if j%2 else w[m]*(w[m+2]*w[m-1]**2-w[m-2]*w[m+1]**2)//2)
u=w[22]*w[24];v=w[23]**2
F=abs(u**6-30*u**4*v**2-24*u**2*v**4-v**6)
assert gcd(u,v)==1 and gcd(F,6)==1 and len(str(F))==596
assert F%83**2 and F%307**2
for p,sgn in ((83,1),(307,306)):
    assert F%p==0 and pow(2*(u*pow(v,-1,p)%p)*(1-(u*pow(v,-1,p)%p)**2)%p,(p-1)//2,p)==sgn
def xy(n):
    def dbl(P):
        x,z=P;return ((x*x-2*z*z)**2%F,4*x*z*(x*x-2*x*z+2*z*z)%F)
    def add(P,Q):
        x,z=P;y,w=Q;return ((x*y-2*z*w)**2%F,(x*w-y*z)**2%F)
    P,Q=(1,0),(1,1)
    for bit in bin(n)[2:]:
        C=add(P,Q)
        if bit=='0':P,Q=dbl(P),C
        else:P,Q=C,dbl(Q)
        assert gcd(gcd(*P),F)==gcd(gcd(*Q),F)==1
    return P
assert gcd(F,xy(M)[1])==25481
for B,bits in [(3541,155),(10000,406),(100000,3609),(1000000,30386)]:
    L=lcm(M,*[strip761(r) for p,r,h in rows if p<=B])
    assert L.bit_length()==bits and L%761!=0 and gcd(F,xy(L)[1])==25481
    C,R=clocks(L,B)
    assert set(C)=={83,1483} and R=={83:1,1483:761} and len(C[1483])==2
    print('refined cutoff',B,bits,'exact positive fraction 2/761, frozen gcd 25481')
a=moments(L,1000000,2000000,1483);assert a[-1]==8301509558227
print('refined shell',a)
L=lcm(L,*[strip761(r) for r in range(1,10001)])
assert L.bit_length()==34882 and gcd(F,xy(L)[1])==25481
C,R=clocks(L,1000000);assert set(C)=={83,1483} and R[1483]==761
a=moments(L,1000000,2000000,1483);assert a[-1]==6836134166888
print('extra low-order refinement',a)
L*=761
assert L.bit_length()==34891 and gcd(F,xy(L)[1])==25481
assert all(L%r==0 for r in range(1,10001))
C,R=clocks(L,1000000);assert set(C)=={83} and R[83]==1
a=moments(L,1000000,2000000);assert a[-1]==6854272722834
print('full low-order freeze, shell',a,'PASS')
