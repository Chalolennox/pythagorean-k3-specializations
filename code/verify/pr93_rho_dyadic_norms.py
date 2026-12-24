# Exact all-index duplication and rho(13) counterexample.
from fractions import Fraction as F
from math import isqrt,gcd,prod
from sympy import factorint
def add(A,B,a,b,p=None):
    if A is None:return B
    if B is None:return A
    x,y=A;u,v=B
    if p:
        if x==u and (y+v)%p==0:return None
        l=((3*x*x+2*a*x+b)*pow(2*y,-1,p) if x==u else (v-y)*pow(u-x,-1,p))%p
        z=(l*l-a-x-u)%p;return z,(l*(x-z)-y)%p
    if x==u and y==-v:return None
    l=(3*x*x+2*a*x+b)/(2*y) if A==B else (v-y)/(u-x)
    z=l*l-a-x-u;return z,l*(x-z)-y
def mult(n,p):
    A=None;B=(1,1)
    while n:
        if n&1:A=add(A,B,-2,2,p)
        B=add(B,B,-2,2,p);n//=2
    return A
def eds(N,w,norm=False):
    for n in range(5,N+1):
        m=n//2
        if norm:
            t=(8*w[m+2]*w[m]**3-w[m-1]*w[m+1]**3 if m%2==0 else w[m+2]*w[m]**3-8*w[m-1]*w[m+1]**3) if n%2 else w[m]*(w[m+2]*w[m-1]**2-w[m-2]*w[m+1]**2)
        else:t=w[m+2]*w[m]**3-w[m-1]*w[m+1]**3 if n%2 else w[m]*(w[m+2]*w[m-1]**2-w[m-2]*w[m+1]**2)//2
        w.append(t)
    return w
w=eds(82,[0,1,2,3,-20]);g=eds(82,[0,1,1,1,-2],True)
A=B=None
for n in range(1,42):
    A=add(A,(F(1),F(1)),-2,2);B=add(B,(F(2),F(4)),4,-4)
    t=1-A[0];H=isqrt(t.numerator**2+t.denominator**2);c=isqrt(A[0].numerator)
    assert H*H==t.numerator**2+t.denominator**2 and c*c==A[0].numerator
    assert abs(w[2*n])==2*abs(w[n])*c*H
    assert abs(w[2*n])==2*abs(g[2*n])*H
    assert abs(g[2*n])==abs(w[n])*c
    X=B[0]/(2 if n%2 else 1);a,b=isqrt(X.numerator),isqrt(X.denominator)
    assert X==F(a*a,b*b) and abs(g[n])==b
    if n%2==0:
        assert a%2==1 and c*c==a**4+4*a*a*b*b-4*b**4
        assert abs(w[n])==2*a*b
        assert t==F(4*b**4-a**4,4*a*a*b*b)
        L=a*a-2*a*b+2*b*b;M=a*a+2*a*b+2*b*b
        assert L*M==H and gcd(L,M)==1
        assert L%8 in (1,5) and M%8 in (1,5)
        if n%4==0:assert L%8==M%8==(5 if n%8==4 else 1)
        if n<=8:print('even',n,'a,b,c,H,L-,L+',a,b,c,H,L,M)
print('all-index duplication and even norm checks through 41 PASS')
def trial(p):return p>=2 and all(p%d for d in range(2,isqrt(p)+1))
q=176178935359458019;p=863763037122936397232441
qf={2:1,3:2,13:1,2441:1,50581:1,6097937:1}
assert prod(r**e for r,e in qf.items())==q-1 and all(trial(r) for r in qf)
assert pow(10,q-1,q)==1 and all(gcd(pow(10,(q-1)//r,q)-1,q)==1 for r in qf)
assert q*q>p and (p-1)%q==0 and pow(2,p-1,p)==1 and gcd(pow(2,(p-1)//q,p)-1,p)==1
P13=[607,7411,12577,72767];P26=[130923391,55492903,45894161,p]
assert all(trial(x) for x in P13+P26[:-1])
assert prod(P13)==abs(w[13]) and prod(P26)==abs(w[26]//(2*w[13]))
for r,fs in [(13,P13),(26,P26)]:
    for x in fs:
        assert mult(r,x) is None and all(mult(r//int(q),x) is not None for q in factorint(r))
    print(r,[(x,x%4) for x in fs])
print('rho13 =',sum(x%4==1 for x in P13+P26)%2,'certificate PASS')
