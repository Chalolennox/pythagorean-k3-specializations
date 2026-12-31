from fractions import Fraction as F
from math import gcd,isqrt,prod
from sympy import factorint,divisors

def eds(N,w,normalized=False):
    for j in range(5,N+1):
        m=j//2
        if normalized:
            v=(8*w[m+2]*w[m]**3-w[m-1]*w[m+1]**3 if m%2==0 else w[m+2]*w[m]**3-8*w[m-1]*w[m+1]**3) if j%2 else w[m]*(w[m+2]*w[m-1]**2-w[m-2]*w[m+1]**2)
        else:
            v=w[m+2]*w[m]**3-w[m-1]*w[m+1]**3 if j%2 else w[m]*(w[m+2]*w[m-1]**2-w[m-2]*w[m+1]**2)//2
        w.append(v)
    return w
w=eds(82,[0,1,2,3,-20]);g=eds(82,[0,1,1,1,-2],True)
for n in range(1,42,2):
    assert g[2*n]%w[n]==0
    cs=g[2*n]//w[n]
    assert cs%8==1
    if n<=11:
        f=factorint(abs(cs));assert all(p%8 in (1,7) for p in f)
        assert (-1)**sum(e for p,e in f.items() if p%8==7)==(1 if cs>0 else -1)
        print('T',n,cs,f)
cores={}
for r in range(1,13):
    f=factorint(abs(w[r]));assert prod(p**e for p,e in f.items())==abs(w[r])
    for p,e in f.items():
        if p>=5 and p not in cores:cores[p]=(r,e)
for r in (7,9,11):
    h=abs(w[2*r])//(2*abs(g[2*r]));c=abs(g[2*r]//w[r])
    assert abs(w[2*r])==2*abs(w[r])*c*h
    f=factorint(h*c);assert prod(p**e for p,e in f.items())==h*c
    for p,e in f.items():
        if p>=5 and p not in cores:cores[p]=(2*r,e)

def add(A,B,p):
    if A is None:return B
    if B is None:return A
    x,y=A;u,v=B
    if x==u and (y+v)%p==0:return None
    l=((3*x*x-4*x+2)*pow(int(2*y),-1,int(p)) if x==u else (v-y)*pow(int(u-x),-1,int(p)))%p
    z=(l*l+2-x-u)%p;return z,(l*(x-z)-y)%p

def mul(n,p):
    A=None;B=(1,1)
    while n:
        if n&1:A=add(A,B,p)
        B=add(B,B,p);n//=2
    return A
beta={};eps={};gamma={};tau={}
for p,(r,s) in cores.items():
    assert mul(r,p) is None and all(mul(r//int(q),p) is not None for q in factorint(r))
    if p%4==1:
        beta[r]=beta.get(r,0)^1
        if r%4==2:
            if mul(r//2,p)==(0,0):tau[r//2]=tau.get(r//2,0)^1
            else:
                assert p%8==1
                gamma[r]=gamma.get(r,0)^1
    elif s%2==0:eps[r]=eps.get(r,0)^1
b=lambda r:beta.get(r,0);e=lambda r:eps.get(r,0);ga=lambda r:gamma.get(r,0);t=lambda r:tau.get(r,0)
for r in (3,5,7,9,11):
    assert b(2*r)==ga(2*r)^t(r)
    th=b(r)^b(2*r);rho=th^e(r)^e(2*r);kap=b(r)^ga(2*r)
    print('fold',r,b(r),b(2*r),ga(2*r),t(r),rho,kap)
for n in range(3,12,2):
    k=(n-1)//2
    def B(m):return sum(b(r) for r in divisors(m))%2
    def A(m):return (B(m)+sum(e(r) for r in divisors(m))+sum(factorint(m).get(p,0) for p,(r,s) in cores.items() if p%4==3 and m%r==0))%2
    direct=(A(n-1)+A(n+1)+B(n)+sum(ga(2*r) for r in divisors(n)))%2
    def rho(r):return b(2*r)^e(2*r)^((b(r)^e(r)) if r%2 else 0)
    def kap(r):return b(r)^ga(2*r)
    folded=(sum(rho(r) for r in divisors(k))+sum(rho(r) for r in divisors(k+1))+sum(kap(r) for r in divisors(n))+sum(factorint(m).get(p,0) for m in (n-1,n+1) for p,(r,s) in cores.items() if p%4==3 and m%r==0))%2
    assert direct==folded
    print('Q',n,(-1)**direct)
print('PASS')
