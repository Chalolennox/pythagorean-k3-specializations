"""PR93 section 43: uniform nodal-square twist certificates and k=84 example.
Python 3 + SymPy. No orbit-value factorization or root-number engine.
"""
from math import isqrt,lcm,gcd
import sympy as S
t,k=S.symbols('t k')
D=t**6-30*t**4-24*t*t-1
assert S.expand(S.resultant(D,k*k*(1-t*t)-18*t,t)
                -2916*(k**12+81*k**8-11664))==0
u=S.symbols('u')
Q=3*u*u+24*u-16
assert S.rem(Q,u+4,u)==-64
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
        if A in tab:
            r=j
            break
        tab[A]=j;A=add(A,(1,1),p)
    else:
        B=A
        for i in range(1,m+2):
            if B in tab:
                r=i*m-tab[B]
                break
            B=add(B,A,p)
        else:raise RuntimeError("no annihilator")
    for q in S.factorint(r):
        while r%q==0 and mul(r//q,p) is None:r//=q
    assert mul(r,p) is None
    assert all(mul(r//q,p) is not None for q in S.factorint(r))
    return r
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
k=84
R=int(S.resultant(D,k*k*(1-t*t)-18*t,t))
assert R==359865040735316973333578688
ps=sorted(set(S.factorint(k*R*(k**4+64)))-{2,3})
assert ps==[5,7,19,29,37,7433,128431,583333651]
rs=[]
for p in ps:
    assert S.isprime(p)
    r=order(p);rs.append(r);print(p,r,S.factorint(r))
assert rs==[4,6,11,12,24,930,32282,41668181]
M=lcm(512,27,*rs)
assert M==15852329396121208320
assert lcm(M,165064220767785646080)==37856660866970619850581721295738880
for p in [27,*ps]:assert tmod(1+M,p)==0
print("k=84 modulus",M,"odd local checks PASS")
for k in [12,24,84]:
    q=3*k**8+24*k**4-16
    assert q%32==16 and q//16>1 and q%3!=0
    assert gcd(q,k*(k**4+4)) & (gcd(q,k*(k**4+4))-1)==0
    print("k",k,"psi3 factor",q,"odd factor",q//16)
print("uniform polynomial identities and sample certificates PASS")
