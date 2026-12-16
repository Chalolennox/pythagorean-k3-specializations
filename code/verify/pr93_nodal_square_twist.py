"""PR93 section 41: nodal-square twist certificate. Python 3 + SymPy.
Exact finite certificates, not a new independent root-number computation.
"""
from math import isqrt, lcm
from fractions import Fraction as Q
import sympy as S
k=12

def add(A,B,p):
    if A is None:return B
    if B is None:return A
    x,y=A;u,v=B
    if x==u and (y+v)%p==0:return None
    m=((3*x*x-4*x+2)*pow(2*y,-1,p) if x==u else
       (v-y)*pow(u-x,-1,p))%p
    z=(m*m+2-x-u)%p
    return z,(m*(x-z)-y)%p

def mul(n,p):
    A=None;B=(1,1)
    while n:
        if n&1:A=add(A,B,p)
        B=add(B,B,p);n//=2
    return A

def order(p):
    m=isqrt(p+1+2*isqrt(p)+2)+1
    A=None;tab={}
    for j in range(m):
        if A in tab:return j
        tab[A]=j;A=add(A,(1,1),p)
    B=A
    for i in range(1,m+2):
        if B in tab:
            r=i*m-tab[B]
            for q in S.factorint(r):
                while r%q==0 and mul(r//q,p) is None:r//=q
            assert mul(r,p) is None
            return r
        B=add(B,A,p)
    raise RuntimeError

ps=[5,13,767397887];rs=[]
for p in ps:
    assert S.isprime(p)
    r=order(p);rs.append(r);print(p,r,S.factorint(r))
M=lcm(512,27,*rs)
assert M==13814060544
print('M',M)

def tmod(n,m):
    def dbl(A):
        X,Z=A
        return ((X*X-2*Z*Z)**2%m,4*X*Z*(X*X-2*X*Z+2*Z*Z)%m)
    def diff(A,B):
        X,Z=A;Y,W=B
        return ((X*Y-2*Z*W)**2%m,(X*W-Y*Z)**2%m)
    A,B=(1,0),(1,1)
    for bit in bin(n)[2:]:
        T=diff(A,B);A,B=(dbl(A),T) if bit=='0' else (T,dbl(B))
    X,Z=A
    return (1-X*pow(Z,-1,m))%m

for p in [27,*ps]:assert tmod(1+M,p)==0
print('modular checks at odd primes PASS')
t=S.symbols('t');D=t**6-30*t**4-24*t**2-1
R=int(S.resultant(D,k*k*(1-t*t)-18*t,t))
assert R==2**6*3**12*767397887
assert k**4+64==2**6*5**2*13
print('exceptional resultants PASS',R,k**4+64)
d=k*k*(k**4+4)
assert d==2986560 and (d//64)%8==1 and (d//9)%3==1
P=(Q(d*k*k),Q(d*d));a4=4*d*d
assert P[1]**2==P[0]**3+a4*P[0]
def qadd(P,R):
    x,y=P;u,v=R
    l=(v-y)/(u-x) if x!=u else (3*x*x+a4)/(2*y)
    X=l*l-x-u;Y=l*(x-X)-y
    return X,Y
P3=qadd(qadd(P,P),P)
assert P3[0]==Q(309875840031469839344640,6504853339434241)
assert P3[0].denominator>1
print('non-torsion by 3P PASS',P3[0])
