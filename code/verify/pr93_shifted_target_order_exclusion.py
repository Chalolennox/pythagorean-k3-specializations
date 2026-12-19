"""Complete shifted-target order <=4 certificate at anchor P=(1,1).
Python 3, SymPy. Uses exact polynomial arithmetic and BSGS, no orbit factorization.
"""
import sympy as S
from math import gcd,isqrt,lcm,prod
from functools import lru_cache
x=S.symbols('x')
D=S.Poly((1-x)**6-30*(1-x)**4-24*(1-x)**2-1,x,domain='ZZ')
def rem(a):return a.rem(D)
def mul(a,b):return rem(a*b)
def sq(a):return mul(a,a)
def dbl(P):
    a,b=P;aa=sq(a);bb=sq(b)
    return sq(aa-2*bb),4*mul(mul(a,b),aa-2*mul(a,b)+2*bb)
def add(P,Q,B):
    a,b=P;c,d=Q;u,v=B
    return mul(v,sq(mul(a,c)-2*mul(b,d))),mul(u,sq(mul(a,d)-mul(b,c)))
def ladder(n,B):
    P=(S.Poly(1,x),S.Poly(0,x));Q=B
    for bit in bin(n)[2:]:
        C=add(P,Q,B)
        if bit=='0':P,Q=dbl(P),C
        else:P,Q=C,dbl(Q)
    return P
B=(S.Poly(x,x),S.Poly(1,x));A=(S.Poly(1,x),S.Poly(1,x))
factors={1:{2:1,3:3},2:{2:22,3:15,18637:1},3:{2:15,3:9,83:1,74101:1,11895289402564762433:1},4:{2:64,3:51,7:3,71:1,409:1,1151:1,18637:1,154417:1,45023729:1,217133753689:1}}
@lru_cache(None)
def cert(p):
    if p<10**6:
        assert p>=2 and all(p%d for d in range(2,isqrt(p)+1));return
    f=S.factorint(p-1);assert prod(q**e for q,e in f.items())==p-1
    for q in f:cert(int(q))
    a=next(a for a in range(2,1000) if pow(a,p-1,p)==1 and all(gcd(pow(a,(p-1)//int(q),p)-1,p)==1 for q in f))
    print('Pocklington',p,a,f)
def order_hits(p,s):
    def ecadd(A,B):
        if A is None:return B
        if B is None:return A
        x,y=A;u,v=B
        if x==u and (y+v)%p==0:return None
        a=((3*x*x-4*x+2)*pow(2*y,-1,p) if x==u else (v-y)*pow(u-x,-1,p))%p
        z=(a*a+2-x-u)%p;return z,(a*(x-z)-y)%p
    P=(1,1)
    def ecmul(n):
        A=None;B=P
        while n:
            if n&1:A=ecadd(A,B)
            B=ecadd(B,B);n//=2
        return A
    H=p+1+2*(isqrt(p)+1);m=isqrt(H)+1;baby={};A=None;r=0
    for j in range(m):
        if j and A is None:r=j;break
        baby[A]=j;A=ecadd(A,P)
    if not r:
        G=A
        for i in range(1,H//m+2):
            if G in baby:r=i*m-baby[G];break
            G=ecadd(G,A)
    assert r and ecmul(r) is None and all(ecmul(r//int(q)) is not None for q in S.factorint(r))
    hits=[];g=gcd(s,r)
    for k in range(g):
        n=(1+k*(r//g))%r;Q=ecmul(n)
        if Q is None:continue
        t=(1-Q[0])%p
        if (t**6-30*t**4-24*t*t-1)%p==0 and pow(2*t*(1-t*t)%p,(p-1)//2,p)==1:hits.append(n)
    return r,hits
L=2;actual={}
for s,fs in factors.items():
    a,b=ladder(s,B);c,d=ladder(s,A);f=rem(mul(a,d)-mul(b,c))
    R=abs(int(D.resultant(f)));assert R==prod(p**e for p,e in fs.items())
    print('resultant',s,'digits',len(str(R)))
    for p in fs:
        cert(p)
        if p in (2,3,23):continue
        g=S.gcd(S.Poly(D.as_expr(),x,modulus=p),S.Poly(f.as_expr(),x,modulus=p))
        roots=[]
        for h,e in S.factor_list(g)[1]:
            if h.degree()==1:
                z=-int(h.nth(0))*pow(int(h.nth(1)),-1,p)%p;t=(1-z)%p
                roots.append((z,t,int(S.legendre_symbol(2*t*(1-t*t),p)),int(S.legendre_symbol(z*(z*z-2*z+2),p))))
        print('candidate',s,p,roots)
        if not any(a==b==1 for z,t,a,b in roots):continue
        r,hs=order_hits(p,s);print('order/hits',p,s,r,hs)
        if hs:actual[s,p]=(r,hs);L=lcm(L,r)
assert actual=={(3,83):(39,[27]),(3,74101):(37248,[12417])}
assert L==484224
print('complete candidate exclusion through shifted order 4 PASS, modulus',L)
