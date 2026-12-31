"""Check the source round-trip criterion and exact fingerprint countermodels.

Python 3.10+, standard library only. Not a factorization of the actual Q.
"""
from fractions import Fraction
from itertools import product
from math import gcd, prod, isqrt

def jacobi(a,n):
    assert n>0 and n%2
    a%=n
    s=1
    while a:
        while a%2==0:
            a//=2
            if n%8 in (3,5):
                s=-s
        a,n=n,a
        if a%4==n%4==3:
            s=-s
        a%=n
    return s if n==1 else 0

def val(n,r):
    k=0
    while n%r==0:
        n//=r
        k+=1
    return k

def gram(rows):
    return [[sum(row[i]*row[j] for row in rows)%3 for j in range(2)]
            for i in range(2)]

def rank(rows):
    if not rows:
        return 0
    return 2 if any((x[0]*y[1]-x[1]*y[0])%3 for x in rows for y in rows) else 1

u,v=-5801645105015653917,178248417060236644
D=2*u*v*(v*v-u*u)
N=u**6-30*u**4*v*v-24*u*u*v**4-v**6
Q=2149588324331168952381234383582830746151739813353825687411724950397481307158392891625584263399
p0,p1,p2=547,12323894684537,2557
assert N==Q*p0*p1*p2
s=-Fraction(u,v)
A=(1-s*s)/(1+s*s)
B=2*s/(1+s*s)
x=144-6*B/A
d=x**3+4*A*x-8*B
poles=(3,7,79,1367,1831,2143,2351,3271)
for r in poles:
    assert all(r%k for k in range(2,isqrt(r)+1))
    assert r%4==3 and gcd(r,N)==1
    assert (val(d.numerator,r)-val(d.denominator,r))%2
chars=(-1,D,*poles,p0,p2,p1)
sig=lambda n:tuple(jacobi(c,n) for c in chars)
assert sig(Q)==(-1,1,-1,-1,-1,1,-1,-1,-1,1,-1,1,1)

# Pocklington-certified synthetic 32-digit primes, then 47-digit primes.
# These are NOT prime factors of Q or points of the elliptic orbit.
mersenne=2**61-1
z=4
for _ in range(59):
    z=(z*z-2)%mersenne
assert z==0 # Lucas-Lehmer, exponent 61 prime
triple=(11000000483493267698423056229719,
        12000000992590657071992130150499,
        13000000590981514898557495960123)
pair=(40000000003289723951843899151700020778506227057,
      50000000010471303236898127090071412438687495231)
def pocklington(n,r):
    assert (n-1)%r==0 and r*r>n
    assert pow(2,n-1,n)==1 and gcd(pow(2,(n-1)//r,n)-1,n)==1
for p in triple:
    pocklington(p,mersenne)
for p,r in zip(pair,triple):
    pocklington(p,r)
for ps in (pair,triple):
    m=prod(ps)
    assert len(str(m))==94 and all(p>10**30 for p in ps)
    assert m!=Q and sig(m)==sig(Q)
    assert len(set(ps))==len(ps)
    assert all(jacobi(D,p)==1 for p in ps)
def rows(ps):
    return [(jacobi(3,p),jacobi(1367,p)) for p in ps if jacobi(D,p)==1]
assert gram(rows(pair))==[[2,0],[0,2]] and rank(rows(pair))==2
assert gram(rows(triple))==[[0,0],[0,0]] and rank(rows(triple))==1

# Exhaust the factor-count <=3 possibilities for hidden rows.
for a in range(4):
    for flat in product((-1,1),repeat=2*a):
        C=list(zip(flat[::2],flat[1::2]))
        G=gram(C)
        assert G[0][0]==G[1][1]==a%3
        assert (G==[[2,0],[0,2]]) == (a==2 and rank(C)==2)
        assert (rank(C)==0)==(a==0)
        # Complete parity retrieval from one diagonal and a zero-column test.
        b=G[0][0]
        sign=1 if b==2 or (b==0 and a==0) else -1
        assert sign==(-1)**a

# Explicit gcd readout on the synthetic examples. Tonelli-Shanks for the
# certified primes, CRT for the local columns. This part uses known synthetic
# factors; no analogous values have been computed for actual Q.
def sqrtmod(a,p):
    assert jacobi(a,p)==1
    if p%4==3:
        return pow(a,(p+1)//4,p)
    q,e=p-1,0
    while q%2==0:
        q//=2
        e+=1
    k=2
    while jacobi(k,p)!=-1:
        k+=1
    c=pow(k,q,p)
    t=pow(a,q,p)
    z=pow(a,(q+1)//2,p)
    while t!=1:
        i=1
        while pow(t,2**i,p)!=1:
            i+=1
        assert i<e
        b=pow(c,2**(e-i-1),p)
        z=z*b%p
        t=t*b*b%p
        c=b*b%p
        e=i
    assert z*z%p==a%p
    return z
def crt(ps,xs):
    m=prod(ps)
    return sum(x*(m//p)*pow(m//p,-1,p) for p,x in zip(ps,xs))%m
for ps in (pair,triple):
    m=prod(ps)
    AR=[sqrtmod(D,p) for p in ps]
    z=crt(ps,[a*jacobi(3,p) for a,p in zip(AR,ps)])
    w=crt(ps,[a*jacobi(1367,p) for a,p in zip(AR,ps)])
    assert (z**3-D*z)%m==(w**3-D*w)%m==0
    E=m//gcd(z,m)
    ep,em=gcd(z-w,E),gcd(z+w,E)
    assert ep*em==E and gcd(ep,em)==1
    assert ep==prod(p for p in ps if jacobi(4101,p)==1)
    assert em==prod(p for p in ps if jacobi(4101,p)==-1)
    if ps==pair:
        assert {ep,em}==set(pair)
    else:
        assert ep==1 and em==m
print("PASS: round-trip cases, five prime certificates, same-fingerprint models, gcd extraction")
print("Actual Q's source Gram matrix and parity remain unevaluated.")
