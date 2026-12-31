# Exact torsion-translation replay. Python 3.10+ and SymPy.
from fractions import Fraction as F
from math import isqrt,gcd
from sympy import factorint,divisors,mobius
def ch2(n): return 1 if n%8 in (1,7) else -1
def ch4(n): return 1 if n%4==1 else -1
def G(n):
    if n%2:return ch2(n)*ch4(n)
    m=n//2;return -m if m%2==0 else m
def H(n):return n*ch2(n) if n%2 else G(n)
for f in (G,H):
    for m in range(16):
        a=8*f(m+2)*f(m)**3-f(m-1)*f(m+1)**3 if m%2==0 else f(m+2)*f(m)**3-8*f(m-1)*f(m+1)**3
        b=f(m)*(f(m+2)*f(m-1)**2-f(m-2)*f(m+1)**2)
        assert (a-f(2*m+1))%8==0 and (b-f(2*m))%8==0
def normalized(N,w):
    for n in range(5,N+1):
        m=n//2
        w.append(8*w[m+2]*w[m]**3-w[m-1]*w[m+1]**3 if n%2 and m%2==0 else w[m+2]*w[m]**3-8*w[m-1]*w[m+1]**3 if n%2 else w[m]*(w[m+2]*w[m-1]**2-w[m-2]*w[m+1]**2))
    return w
def eds(N,w):
    for n in range(5,N+1):
        m=n//2
        w.append(w[m+2]*w[m]**3-w[m-1]*w[m+1]**3 if n%2 else w[m]*(w[m+2]*w[m-1]**2-w[m-2]*w[m+1]**2)//2)
    return w
def add(A,B):
    if A is None:return B
    if B is None:return A
    x,y=A;u,v=B
    if x==u and y==-v:return None
    l=(3*x*x+8*x-4)/(2*y) if A==B else (v-y)/(u-x)
    X=l*l-4-x-u;return X,l*(x-X)-y
N=82;g=normalized(N,[0,1,1,1,-2]);h=normalized(N,[0,1,1,-3,-2]);w=eds(N,[0,1,2,3,-20])
assert all((g[n]-G(n))%8==0 and (h[n]-H(n))%8==0 for n in range(1,N+1))
assert all(g[n]==h[n] for n in range(2,N+1,2))
A=B=None;R=(F(2),F(4));S=(F(-2),F(4));vals={}
for n in range(1,42):
    A=add(A,R);B=add(B,S)
    if n%2==0:assert A==B;continue
    X=A[0]/2;a,b=isqrt(X.numerator),isqrt(X.denominator)
    assert X==F(a*a,b*b) and B[0]==-F(2*b*b,a*a)
    c=isqrt((a**4+2*a*a*b*b-b**4)//2);Hn=(a**4+b**4)//2
    assert 2*c*c==a**4+2*a*a*b*b-b**4
    assert h[n]==ch4(n)*a and abs(g[n])==b and g[n]*h[n]==ch4(n)*w[n]
    assert abs(g[2*n])==a*b*c and abs(w[2*n])==2*a*b*c*Hn
    vals[n]=(a,b,c,Hn)
print('mod8 Ward residues and exact identities through odd n=41 PASS')
def core(seq,r):
    z=F(1)
    for d in divisors(r):
        v=abs(seq[d]);v//=2**((v&-v).bit_length()-1)
        while v%3==0:v//=3
        z*=F(v)**int(mobius(r//d))
    assert z.denominator==1
    v=z.numerator
    while (q:=gcd(v,r))>1:v//=q
    return v
for r in range(1,N+1):
    if r%4==0:assert core(g,r)==core(h,r)
    if r%2 and 2*r<=N:
        G1,H1,G2,H2=core(g,r),core(h,r),core(g,2*r),core(h,2*r)
        assert gcd(G1,H1)==1 and G1*G2==H1*H2
        assert G2%H1==H2%G1==0 and G2//H1==H2//G1
        if r<=11:print(r,G1,H1,G2//H1)
print('primitive core identities through index 82 PASS')
for n in [1,3,5,7,9,11]:
    a,b,c,Hn=vals[n]
    f=[factorint(v) for v in (a,b,c)]
    print(n,[(-1)**sum(ff.values()) for ff in f],f)
