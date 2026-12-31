"""All-translated-orbit inert square correction audit and rigorous tail constants.

Run from anywhere: python code/verify/pr93_all_translated_inert_square.py
Requires Python 3 and g++ (C++17). No third-party modules or huge rational factorizations.
"""
from pathlib import Path
from tempfile import TemporaryDirectory
import csv
import math
import subprocess

def xy(n, m):
    def dbl(P):
        x,z=P
        return (x*x-2*z*z)**2%m,4*x*z*(x*x-2*x*z+2*z*z)%m
    def diff(P,Q):
        x,z=P;y,w=Q
        return (x*y-2*z*w)**2%m,(x*w-y*z)**2%m
    P,Q=(1,0),(1,1)
    for b in bin(n)[2:]:
        C=diff(P,Q)
        if b=='0':P,Q=dbl(P),C
        else:P,Q=C,dbl(Q)
    return P

def D(t,m):
    return (t**6-30*t**4-24*t*t-1)%m

def t(n,m):
    x,z=xy(n,m)
    return (1-2*z*pow(x,-1,m))%m

# Use exactly the same root enumeration and minimal-order checks as the
# selected-progression scanner, but scan ALL nP+T, with offset T and step P.
source=Path(__file__).with_name("pr93_translated_inert_square_bsgs.cpp").read_text()
old="Pt Q=add(mult(3,P),Pt{0,0}), R=mult(864,P);"
assert source.count(old)==1
source=source.replace(old,"Pt Q={0,0}, R=P;")
with TemporaryDirectory() as folder:
    work=Path(folder)
    (work/"scan.cpp").write_text(source)
    subprocess.run(["g++","-O3","-std=c++17",str(work/"scan.cpp"),"-o",str(work/"scan")],check=True)
    with (work/"hits.csv").open("w") as out:
        subprocess.run([str(work/"scan"),"1000000"],stdout=out,check=True)
    rows={}
    with (work/"hits.csv").open() as f:
        for a in csv.DictReader(f):
            p,r,k=map(int,(a['p'],a['r'],a['k_mod_r']))
            assert p%4==3 and 0<=k<r
            if p not in rows:rows[p]=(r,[])
            assert rows[p][0]==r and k not in rows[p][1]
            rows[p][1].append(k)

S=10**14
verified={}
for p,(r,hs) in rows.items():
    x,z=xy(r,p**3)
    assert x%p and z%(p*p)==0 and z%p**3!=0
    for k in hs:
        m=p*p
        a=t(k,m);b=t(k+r,m)
        assert D(a,p)==0 and a%p==b%p
        assert (6*a**5-120*a**3-48*a)%p!=0
        assert (D(b,m)-D(a,m))%m!=0
    verified[p]=(r,len(hs))
for X in [100,1000,10000,100000,1000000]:
    lower=upper=0; primes=hits=0
    for p,(r,n) in verified.items():
        if p>X:continue
        primes+=1;hits+=n
        den=r*(p+1)
        lower+=S*n//den
        upper+=(S*n+den-1)//den
    print(X,'primes',primes,'hits',hits,'even duty interval',lower/S,upper/S)
assert len(verified)==4824 and sum(n for r,n in verified.values())==13266
assert upper==992323101211

# Exact duplication replay: x(16P) has height at most 2^160.
a,b=1,1
for j in range(4):
    A=(a*a-2*b*b)**2
    B=4*a*b*(a*a-2*a*b+2*b*b)
    d=math.gcd(A,B)
    a,b=A//d,B//d
assert max(abs(a),b)<2**160
# log 2 < 0.694 => L < (160+2/3)*0.694/256 < 0.44,
# log 8/6 < 0.35. See the math proof for uniform h and reciprocal-order bounds.
from fractions import Fraction as F
assert (160+F(2,3))*F(694,1000)/256 < F(44,100)
assert F(694,1000)/2 < F(35,100)
# Dyadic shell coefficient < 0.22*2.01+0.007+log(2) < 1.144.
# 2^(-1/3) < 0.794 because (0.794)^3 > 1/2.
assert F(794,1000)**3>F(1,2)
assert (F(22,100)*F(201,100)+F(7,1000)+F(694,1000))/(1-F(794,1000))<6
bound=upper/S+72/(100*math.log(10**6))
print('regular moving-cutoff negative upper:',bound)
print('required residual duty if full reflected transfer eventually periodic:',.2038673129195-bound)

# Independence witness for S=Q-T in the fixed sextic zero-point field.
def ecadd(A,B,p):
    if A is None:return B
    if B is None:return A
    x,y=A;u,v=B
    if x==u and (y+v)%p==0:return None
    l=((3*x*x-4*x+2)*pow(2*y,-1,p) if x==u else
       (v-y)*pow(u-x,-1,p))%p
    X=(l*l+2-x-u)%p
    return X,(l*(x-X)-y)%p

def order(A,p):
    B=None
    for n in range(1,p+2+2*math.isqrt(p)+2):
        B=ecadd(B,A,p)
        if B is None:return n
    raise AssertionError("order not found")

for p,tt,xx,yy,o in [(7,3,5,1,12),(47,9,39,7,56)]:
    assert D(tt,p)==0 and xx==(1-tt)%p
    assert (yy*yy-xx*(xx*xx-2*xx+2))%p==0
    assert (6*tt**5-120*tt**3-48*tt)%p and yy%p
    assert order(ecadd((xx,yy),(0,0),p),p)==o
    print('S reduction order',p,o)

# Rigorous enclosure of the real carrier's positive phase mass.
# M=int_0^1 (2/sqrt(1-2s^2+2s^4)+2/sqrt(2-2s^2+s^4)) ds.
# delta=int_0^b 2/sqrt(1-2s^2+2s^4) ds / M,
# b=1/sqrt(1+sqrt(s0)), s0 positive root of the cubic in D.
b0,b1=F(3907907,10**7),F(3907908,10**7)
def real_D_at_b(b):
    t=1-1/b**2
    return t**6-30*t**4-24*t**2-1
assert real_D_at_b(b0)>0>real_D_at_b(b1)

def integral(kind,end=F(1),N=100000):
    S=10**10
    den=2*N*end.denominator
    d2=den*den;d4=d2*d2
    total=0
    for i in range(N):
        u=(2*i+1)*end.numerator
        u2=u*u;u4=u2*u2
        q=(d4-2*u2*d2+2*u4 if kind==1 else 2*d4-2*u2*d2+u4)
        total+=math.isqrt((4*S*S*d4)//q)
    # Floor each integrand to 1/S and use midpoint Lipschitz error.
    # |f1'|<=36, |f2'|<=8 on [0,1], since q1>=1/2, q2>=1.
    L=36 if kind==1 else 8
    err=L*end**2/(4*N)
    return end*F(total,N*S)-err,end*F(total+N,N*S)+err
lo1,hi1=integral(1);lo2,hi2=integral(2)
lo,_=integral(1,b0);_,hi=integral(1,b1)
dl,du=lo/(hi1+hi2),hi/(lo1+lo2)
assert F(20385,100000)<dl<du<F(20389,100000)
print('certified real delta enclosure',float(dl),float(du))
assert F(20385,100000)-F(6203857,10**8)>F(1418,10000)

# Numerically displayed tail bound has a rational certificate.
z=F(9,11)
log10lo=2*sum((z**(2*k+1)/ (2*k+1) for k in range(100)),F(0))
assert 6*log10lo>F(1381551055,10**8)
assert F(upper,S)+F(72,100)/F(1381551055,10**8)<F(6203857,10**8)
z=F(1,3)
log2hi=2*sum((z**(2*k+1)/(2*k+1) for k in range(10)),F(0))+2*z**21/(21*(1-z*z))
assert log2hi<F(694,1000)
