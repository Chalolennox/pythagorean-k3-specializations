from math import gcd,isqrt
from sys import argv
import time

"""Exact order-wise simultaneous exceptional sieve; default R=300.
Uses only integer modular arithmetic for the sweep. Optional height check uses SymPy.
"""

def divisors_prime(n):
    p=2
    while p*p<=n:
        if n%p==0:
            yield p
            while n%p==0:n//=p
        p+=1
    if n>1:yield n
def strip(a,b):
    while (d:=gcd(a,b))>1:a//=d
    return a
def eds(N):
    w=[0,1,2,3,-20]
    for n in range(5,N+1):
        k=n//2
        w.append(w[k+2]*w[k]**3-w[k-1]*w[k+1]**3 if n%2 else w[k]*(w[k+2]*w[k-1]**2-w[k-2]*w[k+1]**2)//2)
    return w
def det_bareiss(A):
    A=[r[:] for r in A]; n=len(A); d=1;sg=1
    for k in range(n-1):
        if A[k][k]==0:
            j=next((j for j in range(k+1,n) if A[j][k]),None)
            if j is None:return 0
            A[j],A[k]=A[k],A[j];sg=-sg
        p=A[k][k]
        for i in range(k+1,n):
            for j in range(k+1,n):
                a=A[i][j]*p-A[i][k]*A[k][j]
                assert a%d==0
                A[i][j]=a//d
            A[i][k]=0
        d=p
    return sg*A[-1][-1]
class Ring:
    def __init__(self,m):
        self.m=m
        self.zero=(0,)*6
        self.one=(1,0,0,0,0,0)
        self.t=(0,1,0,0,0,0)
    def const(self,a):return (a%self.m,0,0,0,0,0)
    def add(self,a,b):return tuple((x+y)%self.m for x,y in zip(a,b))
    def sub(self,a,b):return tuple((x-y)%self.m for x,y in zip(a,b))
    def n(self,a,k):return tuple(x*k%self.m for x in a)
    def mul(self,a,b):
        c=[0]*11
        for i,x in enumerate(a):
            if x:
                for j,y in enumerate(b):
                    c[i+j]+=x*y
        for k in range(10,5,-1):
            f=c[k]%self.m
            c[k-6]+=f;c[k-4]+=24*f;c[k-2]+=30*f
        return tuple(x%self.m for x in c[:6])
    def sq(self,a):return self.mul(a,a)
    def dbl(self,P):
        x,z=P;xx=self.sq(x);zz=self.sq(z);xz=self.mul(x,z)
        return self.sq(self.sub(xx,self.n(zz,2))),self.n(self.mul(xz,self.add(self.sub(xx,self.n(xz,2)),self.n(zz,2))),4)
    def diff(self,P,Q,S):
        x,z=P; u,v=Q;a,b=S
        return self.mul(self.sq(self.sub(self.mul(x,u),self.n(self.mul(z,v),2))),b),self.mul(self.sq(self.sub(self.mul(x,v),self.mul(z,u))),a)
    def ladder(self,r):
        S=(self.const(2),self.sub(self.one,self.t))
        P,Q=(self.one,self.zero),S
        for bit in bin(r)[2:]:
            C=self.diff(P,Q,S)
            if bit=="0":P,Q=self.dbl(P),C
            else:P,Q=C,self.dbl(Q)
        return P
    def norm(self,a):
        cols=[a]
        for i in range(5):cols.append(self.mul(cols[-1],self.t))
        M=[list(z) for z in zip(*cols)]
        return det_bareiss(M)%self.m
def main(N):
    w=eds(N)
    z0=time.time()
    gs=[]
    for r in range(1,N+1):
        a=strip(abs(w[r]),2*3*23)
        for q in divisors_prime(r):a=strip(a,abs(w[r//q]))
        if a==1:continue
        R=Ring(a)
        x,z=R.ladder(r)
        g=gcd(a,R.norm(z))
        if g!=1:gs.append((r,g))
        if r%10==0 or g!=1:
            print(r,'bits',a.bit_length(),'gcd',g if g.bit_length()<1000 else str(g.bit_length())+' bits','time',round(time.time()-z0,2),flush=True)
    print('nonunit gcds',gs)
    if N==300:
        expected=[(32,2113),(36,229),(39,83),(72,4073),(83,163),(84,149),(92,35657),(96,173),(136,1151),(155,617),(156,2141),(163,307),(169,673),(196,397),(202,1601),(215,1259),(220,2269),(241,491),(261,1009),(280,557),(288,541),(292,9281)]
        assert gs==expected
        assert all(not any(g%(d*d)==0 for d in range(2,isqrt(g)+1)) for r,g in gs)
        assert max(g for r,g in gs)==35657
        print('all 300 orders certified, all 22 nonunit gcds squarefree')


def height_certificate():
    import sympy as s
    from fractions import Fraction as F
    x,t=s.symbols('x t')
    # Local Bezout certificates for the two affine Kummer charts.
    f=(x*x-2)**2; g=4*x*(x*x-2*x+2)
    a=12*x*x-16*x+16; b=-3*x**3-2*x*x+10*x+8
    assert s.expand(a*f+b*g)==64
    f=(1-2*x*x)**2; g=4*x*(1-2*x+2*x*x)
    a=192*x*x-128*x+64; b=-96*x**3-32*x*x+80*x+32
    assert s.expand(a*f+b*g)==64
    # Four doublings of Q (same x as 16S), in Q[t]/D.
    D=s.Poly(t**6-30*t**4-24*t*t-1,t)
    A,B=s.Poly(1-t,t),s.Poly(1,t)
    for j in range(4):
        A,B=((A*A-2*B*B)**2).rem(D),(4*A*B*(A*A-2*A*B+2*B*B)).rem(D)
    res=s.Poly(s.resultant(D.as_expr(),B.as_expr()*x-A.as_expr(),t),x).primitive()[1]
    assert res.degree()==6
    hsum=sum(abs(int(z)) for z in res.all_coeffs())
    assert hsum<2**1652
    # Rational logarithm enclosures via atanh expansion.
    def log_bounds(z,n):
        u=F(z-1,z+1)
        l=2*sum((u**(2*k+1)/(2*k+1) for k in range(n)),F(0))
        return l,l+2*u**(2*n+1)/((2*n+1)*(1-u*u))
    _,log2hi=log_bounds(2,20)
    _,log20hi=log_bounds(20,200)
    assert log2hi<F(6932,10000) and log20hi<3
    assert (1652*log2hi/6+log20hi/3)/256<F(75,100)
    # log624 = log(39/4) + 6 log2; check using log 624= log(39)+4 log2.
    _,log39hi=log_bounds(39,400)
    assert (log39hi+4*log2hi)/3<F(215,100)
    # At L>=17 all factors in this bound decrease with L.
    L=17
    c=6*(F(119,100)*L*(L+1)**2*(2*L+1)/6+F(215,100)*(L+1)**2)/L**4
    assert c<3
    # 1/sqrt(2)<.708, log2<.694.
    assert F(708,1000)**2>F(1,2)
    assert (3+4*log2hi)/(1-F(708,1000))<20
    log10lo,_=log_bounds(10,100)
    assert F(992323101211,10**14)+F(240,1000)/(6*log10lo)<F(2729502,10**8)
    assert F(20385,100000)-F(2729502,10**8)>F(17655,100000)
    print('height, rank-two shell, and regular duty certificates passed')

if __name__=='__main__':
    if '--height-only' not in argv:
        main(int(argv[1]) if len(argv)>1 else 300)
    height_certificate()
