"""Exact odd-index quartic reciprocity replay, standard Python + SymPy.
No full-tail claim. Factorization tests only through odd n=11.
"""
from fractions import Fraction as F
from math import gcd,isqrt,prod
from sympy import factorint,divisors,mobius

P=(F(1),F(1)); R=(F(2),F(4))
def add(A,B,a,b,p=None):
    if A is None:return B
    if B is None:return A
    x,y=A;u,v=B
    if p:
        if x==u and (y+v)%p==0:return None
        l=((3*x*x+2*a*x+b)*pow(2*y,-1,p) if x==u else (v-y)*pow(u-x,-1,p))%p
        z=(l*l-a-x-u)%p
        return z,(l*(x-z)-y)%p
    if x==u and y==-v:return None
    l=(3*x*x+2*a*x+b)/(2*y) if x==u else (v-y)/(u-x)
    z=l*l-a-x-u
    return z,l*(x-z)-y

def mult(n,p):
    A=None;B=(1,1)
    while n:
        if n&1:A=add(A,B,-2,2,p)
        B=add(B,B,-2,2,p);n//=2
    return A

def prime64(n):
    assert n<2**64
    if n<2:return False
    for p in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n%p==0:return n==p
    d=n-1;s=0
    while d%2==0:d//=2;s+=1
    for a in (2,325,9375,28178,450775,9780504,1795265022):
        if a%n==0:continue
        x=pow(a,d,n)
        if x in (1,n-1):continue
        for _ in range(s-1):
            x=x*x%n
            if x==n-1:break
        else:return False
    return True

H={};cs={};A=B=None
for n in range(1,42):
    A=add(A,P,-2,2);B=add(B,R,4,-4)
    x,y=B
    assert A[0]==(x*x+4*x-4)/(4*x)
    if n==4:assert B==(F(25,4),F(155,8))
    if n%2==0:continue
    a,b=isqrt((x/2).numerator),isqrt((x/2).denominator)
    assert F(a*a,b*b)==x/2 and a%2==b%2==1 and gcd(a,b)==1
    t=1-A[0];h=isqrt(t.numerator**2+t.denominator**2)
    assert h*h==t.numerator**2+t.denominator**2
    assert h==(a**4+b**4)//2 and h%16==n*n%16
    c=isqrt(A[0].numerator)
    assert c*c==A[0].numerator==(a**4+2*a*a*b*b-b**4)//2
    H[n]=h;cs[n]=c
print('Odd indices 1..41: dual map, quartic, mod16 PASS')
w=[0,1,2,3,-20]
for n in range(5,23):
    m=n//2
    w.append(w[m+2]*w[m]**3-w[m-1]*w[m+1]**3 if n%2 else w[m]*(w[m+2]*w[m-1]**2-w[m-2]*w[m+1]**2)//2)
def Bsign(m):return (-1)**sum(p>=5 and p%4==1 for p in factorint(abs(w[m])))
for m in (1,3,5,7,9,11):
    f=factorint(H[m])
    assert prod(p**e for p,e in f.items())==H[m]
    assert all(prime64(int(p)) and p%8==1 for p in f)
    D=F(1)
    for d in divisors(m):D*=F(H[d])**int(mobius(m//d))
    assert D.denominator==1
    ff=factorint(D.numerator);bit=0;delta9=0
    for p,e in ff.items():
        p=int(p)
        if mult(2*m,p) is None and all(mult(2*m//int(q),p) is not None for q in factorint(2*m)):
            assert mult(m,p) not in (None,(0,0))
            bit^=1
            if p%16==9:delta9^=e%2
        else:assert m%p==0
    cf=factorint(cs[m])
    assert all(p%8==1 for p in cf if p%4==1)
    T=(-1)**sum(p>=5 and p%4==1 for p in cf)
    assert Bsign(m)*(-1)**len(f)==Bsign(2*m)*T
    print(m,D,ff,'gamma',bit,'weighted delta9',delta9)
assert H[7]==1476087601 and prime64(H[7])
print('PASS')
