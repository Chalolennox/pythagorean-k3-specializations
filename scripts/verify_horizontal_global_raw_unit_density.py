from math import isqrt,gcd,lcm
from fractions import Fraction as Q
import sympy as s
P=(1,1)
def add(A,B,p):
    if A is None:return B
    if B is None:return A
    x,y=A;z,w=B
    if x==z and (y+w)%p==0:return None
    m=((y-w)*pow(x-z,-1,p) if x!=z else (3*x*x-4*x+2)*pow(2*y,-1,p))%p
    u=(m*m+2-x-z)%p
    return u,(m*(x-u)-y)%p
def mul(n,P,p):
    if n<0:return mul(-n,(P[0],-P[1]%p),p)
    X=None
    while n:
        if n&1:X=add(X,P,p)
        P=add(P,P,p);n//=2
    return X
def order(p):
    low=p+1-isqrt(4*p);hi=p+1+isqrt(4*p)
    Q=mul(low,P,p)
    for N in range(low,hi+1):
        if Q is None:break
        Q=add(Q,P,p)
    else:raise AssertionError(p)
    r=N
    for ell in s.factorint(N):
        while r%ell==0 and mul(r//ell,P,p) is None:r//=ell
    assert mul(r,P,p) is None
    return r
def tv(A,p):return (1,0) if A is None else ((1-A[0])%p,1)
def F(u,v,p):return (u**6-30*u**4*v*v-24*u*u*v**4-v**6)%p
def rawbad(n,k,p):
    u,v=tv(mul(n,P,p),p)
    a,b=tv(mul(n+k,P,p),p)
    return F(u,v,p)*F(a,b,p)%p==0 and u*v*a*b*(a*v-u*b)%p==0
S={1:{3,7,103,113,23,4241},2:{3,18637,23,4241,307,7743563}}
# derive exact necessary prime sets by doubling resultants and anchor factors
x=s.symbols('x')
H=(1-x)**6-30*(1-x)**4-24*(1-x)**2-1
f=x**3-2*x*x+2*x
A={0:1,1:-1,2:-97543,3:-2377273841}
for k,a,b in [(1,1,1),(2,1,4)]:
    R=int(s.resultant(H,b*(x*x-2)**2-4*a*f,x))
    fac=set(s.factorint(abs(R*A[k-1]*A[k]*A[k+1])))
    assert fac-{2}==S[k],(k,fac,S[k])
bad_by_p={}
bad4={}
for p in sorted(S[1]|S[2]):
    assert s.isprime(p)
    r=order(p);assert r>2
    out=[]
    E=set()
    for k in (1,2):
        # n=0,±1 or n+k=0,±1 or 2n+k=0 modulo r
        C={n%r for n in [0,1,-1,-k,1-k,-1-k]}
        g=gcd(2,r)
        if k%g==0:
            d=r//g
            a=(-k//g*pow(2//g,-1,d))%d
            C.update((a+i*d)%r for i in range(g))
        B=sorted(n for n in C if rawbad(n,k,p))
        if p not in S[k]:assert not B
        # small order brute-force verification
        if r<20000:assert B==[n for n in range(r) if rawbad(n,k,p)]
        out.append(B)
        E.update((n-i)%r for n in B for i in range(4-k))
    print(p,r,'bad1',out[0],'bad2',out[1],'bad4',sorted(E),'frac',Q(len(E),r),flush=True)
    bad_by_p[p]=(r,out)
    if E:bad4.setdefault(r,set()).update(E)
print('bad4 moduli',bad4)
print('union-bound good',1-sum(Q(len(B),r) for r,B in bad4.items()))
print('lcm',lcm(*bad4))
from itertools import combinations,product
def density(graph):
    # graph is list of (offset,k) for required raw-unit edges
    bad={}
    for p,(r,bs) in bad_by_p.items():
        E={(a-off)%r for off,k in graph for a in bs[k-1]}
        if E:bad.setdefault(r,set()).update(E)
    groups=list(bad.items())
    val=Q(1)
    for j in range(1,len(groups)+1):
        for subset in combinations(groups,j):
            L=lcm(*(r for r,_ in subset))
            count=0
            for aa in product(*(B for _,B in subset)):
                if all((aa[u]-aa[v])%gcd(subset[u][0],subset[v][0])==0 for u,v in combinations(range(j),2)):
                    count+=1
            val+=(-1)**j*Q(count,L)
    return val
g1=density([(0,1)])
g2=density([(0,2)])
g3=density([(0,1),(1,1),(0,2)])
g4=density([(0,1),(1,1),(2,1),(0,2),(1,2)])
for name,v in [('gap1',g1),('gap2',g2),('triangle',g3),('four block',g4)]:
    print(name,'valid density',v,float(v))
# Alpha upper rational bound from exact angular certificate
alpha_hi=Q(477465708401,1614387789944)
beta_lo=Q(830992704,8155462483)
beta_hi=Q(41151815891,403596947486)
alpha_lo=Q(4821562479,16310924966)
flip_lo=g4*(1-2*alpha_hi)
print('four-block reversal density strict lower',flip_lo,float(flip_lo))
print('at least one gap reversal upper density strict lower',float(flip_lo/2))
# defect - and + each have density >= min(2(alpha-beta),1-2(alpha-beta)) on raw triangles.
tri_lo=g3*2*(alpha_lo-beta_hi)
print('each triangle defect sign density strict lower',float(tri_lo))
print('gap1 J each sign lower',float(g1*alpha_lo))
print('gap2 J each sign lower',float(g2*2*beta_lo))
print('absolute root signs if gap1 eventually constant',float(g1*alpha_lo/2))
print('absolute root signs if gap2 eventually constant',float(g2*beta_lo))
# triangle real normalized defect arc H, check inequalities used
assert alpha_lo>2*beta_hi
assert 3*alpha_hi-2*beta_lo<1
assert 2*alpha_hi<1
assert 2*(alpha_hi-beta_lo)<Q(1,2)
# Strictly lower rational certificate
assert flip_lo > Q(1584556,10**7)
assert g2*beta_lo>Q(803,10000)
