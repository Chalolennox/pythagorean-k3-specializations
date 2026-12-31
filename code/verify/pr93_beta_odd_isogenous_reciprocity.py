from fractions import Fraction as F
from math import isqrt,prod
from sympy import primerange,factorint
from collections import Counter

def G(n):
    if n%2:return 1 if n%8 in (1,3) else -1
    m=n//2
    return -m if m%2==0 else m*(9 if m%8 in (3,5) else 1)
for m in range(64):
    a=8*G(m+2)*G(m)**3-G(m-1)*G(m+1)**3 if m%2==0 else G(m+2)*G(m)**3-8*G(m-1)*G(m+1)**3
    b=G(m)*(G(m+2)*G(m-1)**2-G(m-2)*G(m+1)**2)
    assert (a-G(2*m+1))%16==0 and (b-G(2*m))%16==0
print('normalized Ward 64 residue checks PASS')
def eds(n,init):
    w=init[:]
    for j in range(5,n+1):
        m=j//2
        w.append(w[m+2]*w[m]**3-w[m-1]*w[m+1]**3 if j%2 else w[m]*(w[m+2]*w[m-1]**2-w[m-2]*w[m+1]**2)//w[2])
    return w
w=eds(101,[0,1,2,3,-20]);v=eds(101,[0,1,8,64,-8192]);g=[v[n]//2**(3*(n*n//4)) for n in range(102)]
assert all(v[n]==g[n]*2**(3*(n*n//4)) and (g[n]-G(n))%16==0 for n in range(102))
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
    l=(3*x*x+2*a*x+b)/(2*y) if A==B else (v-y)/(u-x)
    z=l*l-a-x-u;return z,l*(x-z)-y
A=None;R=(F(2),F(4))
for n in range(1,82):
    A=add(A,R,4,-4)
    if n%2==0:continue
    x=A[0]/2;a,b=isqrt(x.numerator),isqrt(x.denominator)
    assert x==F(a*a,b*b) and abs(g[n])==b and w[n]==a*g[n]
    assert b%16 in (1,15)
    if n<=11:
        af,bf=factorint(a),factorint(b)
        assert prod(p**e for p,e in af.items())==a and prod(p**e for p,e in bf.items())==b
        assert all(p%8 in (1,3) for p in af) and all(p%16 in (1,15) for p in bf)
        print(n,af,bf)
print('exact EDS to 101 and rational odd indices to 81 PASS')
def mult(n,P,p,a,b):
    A=None
    while n:
        if n&1:A=add(A,P,a,b,p)
        P=add(P,P,a,b,p);n//=2
    return A
def order(P,p,a,b):
    h=p+1+2*(isqrt(p)+1);k=isqrt(h)+1;D={};A=None
    for j in range(k):
        if j and A is None:return j
        D[A]=j;A=add(A,P,a,b,p)
    B=A
    for i in range(1,h//k+2):
        if B in D:
            r=i*k-D[B]
            assert mult(r,P,p,a,b) is None and all(mult(r//int(q),P,p,a,b) is not None for q in factorint(r))
            return r
        B=add(B,A,a,b,p)
    raise AssertionError
C=Counter()
for p in primerange(5,10000):
    p=int(p);r=order((1,1),p,-2,2);s=order((2,4),p,4,-4)
    assert s in (r,2*r)
    if r%2:
        if s==r:
            assert p%16 in (1,15);C['B',p%16]+=1
        else:
            assert p%8 in (1,3);C['C',p%16]+=1
print('prime order classes',sorted(C.items()),'PASS')
