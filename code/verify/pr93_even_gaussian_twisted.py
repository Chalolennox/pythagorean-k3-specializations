"""Exact Gaussian label character inversion and even primitive certificates.
Run with Python/SymPy; optional ordinary scan CSV from pr93_packet_cutoff.cpp.
"""
from fractions import Fraction
from math import gcd,prod,isqrt
from sympy import factorint,divisors,mobius,isprime
from functools import lru_cache
import csv,sys

def eds(N,w,norm=False):
    for n in range(5,N+1):
        m=n//2
        if norm:
            a=(8*w[m+2]*w[m]**3-w[m-1]*w[m+1]**3 if m%2==0 else w[m+2]*w[m]**3-8*w[m-1]*w[m+1]**3) if n%2 else w[m]*(w[m+2]*w[m-1]**2-w[m-2]*w[m+1]**2)
        else:
            a=w[m+2]*w[m]**3-w[m-1]*w[m+1]**3 if n%2 else w[m]*(w[m+2]*w[m-1]**2-w[m-2]*w[m+1]**2)//2
        w.append(a)
    return w
N=160; w=eds(N,[0,1,2,3,-20]);g=eds(N,[0,1,1,1,-2],True)
H={m:abs(w[2*m])//(2*abs(g[2*m])) for m in range(1,N//2+1)}
c={m:abs(g[2*m]//w[m]) for m in H}
assert all(abs(w[2*m])==2*abs(w[m])*c[m]*H[m] for m in H)
def ch2(e):return 1 if e%8 in (1,7) else -1
def swap(e,v):return v if e%4==1 else v[::-1]
def logs(a):return {1:0,5:1,9:2,13:3}[a%16]
def expect(j,e):
    if j==1:return swap(e,(2,3) if ch2(e)==-1 else (0,1))
    if j==2:return swap(e,(1,3))
    if j==3:return (2,2)
    return (0,0)
Ls={}
for m in range(2,N//2+1,2):
    l=m//2;a=H[l]*(1 if g[m]>0 else -1);b=abs(g[m])
    L=(a*a-2*a*b+2*b*b,a*a+2*a*b+2*b*b)
    assert gcd(a,b)==1 and gcd(*L)==1 and prod(L)==H[m]
    j=(m&-m).bit_length()-1;e=m>>j
    assert tuple(map(logs,L))==expect(j,e)
    assert c[m]==abs(c[l]**4-2*w[l]**4)
    Ls[m]=L
print('all 40 even indices <=80, exact Gaussian mod16 and c duplication PASS')
def strip(n,e):
    while (q:=gcd(n,e))>1:n//=q
    return n
P={}
for m,L in Ls.items():
    j=(m&-m).bit_length()-1;e=m>>j
    out=[Fraction(1),Fraction(1)]
    for d in divisors(e):
        v=swap(d,Ls[2**j*d]);mu=int(mobius(e//d))
        for i in (0,1):out[i]*=Fraction(v[i])**mu
    assert all(x.denominator==1 for x in out)
    out=tuple(x.numerator for x in out)
    P[m]=swap(e,tuple(strip(x,e) for x in out))
    assert gcd(*P[m])==1
    expected={1:(0,1),2:(1,3),3:(2,2)}.get(j,(0,0)) if e==1 else ((2,2) if j==1 and len(factorint(e))==1 and ch2(int(next(iter(factorint(e)))))==-1 else (0,0))
    assert tuple(map(logs,out))==expected
    rec=[1,1]
    for d in divisors(e):
        v=swap(e//d,P[2**j*d])
        for i in (0,1):rec[i]*=v[i]
    for p,k in factorint(e).items():
        for i in (0,1):
            if L[i]%p==0:
                assert p%4==1 and rec[i]%p==0
                rec[i]*=p**k
    assert tuple(rec)==L
print('twisted primitive extraction and reconstruction <=80 PASS')
def add(A,B,p):
    if A is None:return B
    if B is None:return A
    x,y=A;u,v=B
    if x==u and (y+v)%p==0:return None
    l=((3*x*x-4*x+2)*pow(2*y,-1,p) if x==u else (v-y)*pow(u-x,-1,p))%p
    z=(l*l+2-x-u)%p;return z,(l*(x-z)-y)%p
def mul(n,p):
    A=None;B=(1,1)
    while n:
        if n&1:A=add(A,B,p)
        B=add(B,B,p);n//=2
    return A
if len(sys.argv)>1:
    n7=nT=nH=0;classes={}
    with open(sys.argv[1]) as f:
        for row in csv.DictReader(f):
            p,r=int(row['p']),int(row['r'])
            if p%16==7:assert r%4==2;n7+=1
            if r%4:continue
            if mul(r//2,p)==(0,0):
                nT+=1;assert p%16 in (1,15)
                if p%16==1:assert pow(2,(p-1)//4,p)==1
                classes[p%16]=classes.get(p%16,0)+1
            else:nH+=1;assert p%4==1
    print('finite prime-order scan: p=7 mod16',n7,'T even layer',nT,classes,'H even layer',nH,'PASS')
@lru_cache(None)
def certify(p):
    if p<10**7:
        assert p>=2 and all(p%d for d in range(2,isqrt(p)+1));return
    f={int(q):int(e) for q,e in factorint(p-1).items()}
    assert prod(q**e for q,e in f.items())==p-1
    for q in f:certify(q)
    a=next(a for a in range(2,1000) if pow(a,p-1,p)==1 and all(gcd(pow(a,(p-1)//q,p)-1,p)==1 for q in f))
    print('Pocklington',p,a,f)
F24=(1637,35537,93229,37,94993,80141,243405282559)
F28=(254176702079580593,269,2449554617,5842877,127,1087,411071,44106241)
for r,F,T in ((24,F24,c[12]//c[4]),(28,F28,c[14])):
    m=r//2
    assert prod(F)==prod(P[m])*T and len(set(F))==len(F)
    d=Fraction(1)
    for k in divisors(r):
        x=abs(w[k])
        for p in (2,3):
            while x%p==0:x//=p
        d*=Fraction(x)**int(mobius(r//k))
    assert d.denominator==1 and strip(d.numerator,r)==prod(F)
    for p in F:
        certify(p)
        assert mul(r,p) is None and all(mul(r//int(q),p) is not None for q in factorint(r))
    print('D',r,'certified',F,'rho',sum(p%4==1 for p in F)%2,'residues',tuple(v%16 for v in (*P[m],T)))
assert sum(p%4==1 for p in F24)%2==0 and sum(p%4==1 for p in F28)%2==1
assert tuple(v%16 for v in (*P[12],c[12]//c[4]))==tuple(v%16 for v in (*P[14],c[14]))==(1,1,15)
