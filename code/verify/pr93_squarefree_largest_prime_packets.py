from fractions import Fraction
from math import gcd, isqrt, prod
from sympy import divisors, mobius, factorint, primerange, isprime
from functools import lru_cache

# Exact integral EDS, normalized isogenous EDS.
w=[0,1,2,3,-20]; g=[0,1,1,1,-2]
for j in range(5,85):
    m=j//2
    w.append(w[m+2]*w[m]**3-w[m-1]*w[m+1]**3 if j%2 else w[m]*(w[m+2]*w[m-1]**2-w[m-2]*w[m+1]**2)//2)
    g.append((8*g[m+2]*g[m]**3-g[m-1]*g[m+1]**3 if m%2==0 else g[m+2]*g[m]**3-8*g[m-1]*g[m+1]**3) if j%2 else g[m]*(g[m+2]*g[m-1]**2-g[m-2]*g[m+1]**2))
def strip(n):
    n=abs(n)
    for p in (2,3):
        while n%p==0:n//=p
    return n
W=[0]+[strip(x) for x in w[1:]]
H={n:abs(w[2*n])//(2*abs(g[2*n])) for n in range(1,43,2)}
T={n:abs(g[2*n]//w[n]) for n in H}
B={n:abs(g[n]) for n in H}; C={n:abs(w[n]//g[n]) for n in H}
def core(seq,r):
    z=Fraction(1)
    for d in divisors(r):z*=Fraction(strip(seq[d]))**int(mobius(r//d))
    assert z.denominator==1
    z=z.numerator
    while (p:=gcd(z,r))>1:z//=p
    return z
D={r:core(W,r) for r in range(1,85)}
G={r:core(H,r) for r in H}

def add(A,B,p):
    if A is None:return B
    if B is None:return A
    x,y=A;u,v=B
    if x==u and (y+v)%p==0:return None
    l=((3*x*x-4*x+2)*pow(2*y,-1,p) if x==u else (v-y)*pow(u-x,-1,p))%p
    z=(l*l+2-x-u)%p;return z,(l*(x-z)-y)%p
def mul(m,p):
    A=None;B=(1,1)
    while m:
        if m&1:A=add(A,B,p)
        B=add(B,B,p);m//=2
    return A

# Reproducible Pocklington certificates with complete p-1 factorization,
# recursively certifying the larger factors; trial division on small leaves.
@lru_cache(None)
def prime_cert(p):
    if p<=10**7:
        assert p>=2 and all(p%d for d in range(2,isqrt(p)+1));return
    f={int(q):int(e) for q,e in factorint(p-1).items()}
    assert prod(q**e for q,e in f.items())==p-1
    for q in f:prime_cert(q)
    a=next(a for a in range(2,1000) if pow(a,p-1,p)==1 and all(gcd(pow(a,(p-1)//q,p)-1,p)==1 for q in f))
    print('Pocklington',p,a,f)
F21={'B':(7200239720177333281,), 'C':(249859,2927468481739), 'T':(1863985172090917087,65845478036392151)}
for label,ps in F21.items():
    seq={'B':B,'C':C,'T':T}[label];r=42 if label=='T' else 21
    assert prod(ps)==core(seq,21)
    for p in ps:
        prime_cert(p)
        assert mul(r,p) is None and all(mul(r//int(q),p) is not None for q in factorint(r))
        if label=='T': assert mul(21,p)==(0,0)
        print(label,p,'order',r,'mod8',p%8)
assert D[21]==prod(F21['B']+F21['C'])
assert D[42]==prod(F21['T'])*G[21]
assert G[21]%200929==0;prime_cert(200929)
assert mul(42,200929) is None and all(mul(42//q,200929) is not None for q in (2,3,7))
co=G[21]//200929
assert not isprime(co) # SymPy compositeness test; not a factorization.
print('G21=',G[21], 'unfactored composite remainder=',co)

# Verify group-product identities at all small q,a permitted by table.
checks=0
for q in primerange(5,43):
    q=int(q)
    for a in range(1,43//q+1):
        if 2*q*a>84 or any(p>=q for p in factorint(a)):continue
        f=prod(D[2*q*d] for d in divisors(a))*prod(D[q*d] for d in divisors(a) if d%2)
        assert W[2*q*a]==W[2*a]*q**int(mul(2*a,q) is None)*f
        if a%2:
            assert W[q*a]==W[a]*q**int(mul(a,q) is None)*prod(D[q*d] for d in divisors(a))
            assert H[q*a]==H[a]*q**int(H[a]%q==0)*prod(G[q*d] for d in divisors(a))
        checks+=1
print('exact packet quotient checks',checks,'PASS')

# Finite telescoping/counting check for a deterministic artificial h.
# This is a check of the counting identity, NOT a model of EDS coefficients.
X=5000;Y=11
h=lambda d: int((d*d+3*d+7)%11 in (0,1,3,4))
bit=lambda m: sum(h(d) for d in divisors(m))%2
bad=0;events=0
for m in range(1,X+1):
    fac=factorint(m)
    if any(q>Y and e>1 for q,e in fac.items()):continue
    a=prod(q**e for q,e in fac.items() if q<=Y);start=a;changes=0
    for q in sorted(q for q in fac if q>Y):
        change=sum(h(q*d) for d in divisors(a))%2
        assert change==bit(a*q)^bit(a)
        changes+=change;a*=q
    assert a==m and changes%2==bit(m)^bit(start)
    bad+=int(bit(m)!=bit(start));events+=changes
print('artificial telescope: mismatches',bad,'total nonzero packet changes',events,'PASS')
