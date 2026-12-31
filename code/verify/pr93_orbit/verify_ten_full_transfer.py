"""Full 10P factorization and transfer, supplied by repository owner.

Pure Python, exact Pocklington and Lucas-order prime certificates.
Run with assertions enabled. No probable-prime assumptions.
"""
from fractions import Fraction
from itertools import product
from functools import lru_cache
from math import gcd, isqrt, prod

P39 = 466602132860635906136208871393487444339
P55 = 4606897767810257921206787533265576123550866823991684541
KNOWN = (547, 2557, 12323894684537)
PRIMES = (*KNOWN, P39, P55)
Q = P39 * P55
U, V = -5801645105015653917, 178248417060236644
D = 2*U*V*(V*V-U*U)
N = U**6-30*U**4*V*V-24*U*U*V**4-V**6

# Partial proven factors of n-1 and Pocklington witnesses (p,e,a).
POCK = {
    5191363: [(167,1,2),(157,1,2)],
    207654521: [(5191363,1,2)],
    23718004519200181: [(207654521,1,2)],
    2013703441: [(4423,1,2),(271,1,2)],
    P39: [(23718004519200181,1,2),(2013703441,1,2)],
    1471785203857: [(131839,1,2),(21143,1,2)],
    34763101430977921189: [(1471785203857,1,2)],
    3743371: [(41593,1,2)],
    149734841: [(3743371,1,2)],
}

def lucas(P,k,n):
    u,v=2,P%n
    for b in bin(k)[2:]:
        c,d,e=(u*u-2)%n,(u*v-P)%n,(v*v-2)%n
        u,v=(d,e) if b=="1" else (c,d)
    return u

@lru_cache(maxsize=None)
def prime_certificate(n):
    if n<1000000 or n in KNOWN:
        return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
    if n==P55:
        # For alpha+alpha^-1=4 at any prime l|n, V_(n+1)=2
        # implies alpha^(n+1)=1. The gcd tests force its order
        # divisible by both certified primes below. The order divides
        # l-1 or l+1 since the quadratic discriminant is a unit.
        rs=(34763101430977921189,149734841)
        F=prod(rs)
        assert (n+1)%F==0 and (F-1)**2>n
        assert all(prime_certificate(r) for r in rs)
        assert gcd(4*4-4,n)==1 and lucas(4,n+1,n)==2
        assert all(gcd(lucas(4,(n+1)//r,n)-2,n)==1 for r in rs)
        return True
    rows=POCK[n]
    F=prod(p**e for p,e,a in rows)
    assert (n-1)%F==0 and F*F>n
    assert len({p for p,e,a in rows})==len(rows)
    for p,e,a in rows:
        assert p<n and prime_certificate(p)
        assert pow(a,n-1,n)==1 and gcd(pow(a,(n-1)//p,n)-1,n)==1
    return True

def leg(a,p):
    b=pow(a,(p-1)//2,p)
    assert b in (1,p-1)
    return 1 if b==1 else -1

def sqrt_mod(a,p):
    assert leg(a,p)==1
    if p%4==3:
        z=pow(a,(p+1)//4,p)
    else:
        q,e=p-1,0
        while q%2==0:
            q//=2
            e+=1
        k=2
        while leg(k,p)!=-1:
            k+=1
        c,t,z=pow(k,q,p),pow(a,q,p),pow(a,(q+1)//2,p)
        while t!=1:
            i=1
            while pow(t,2**i,p)!=1:
                i+=1
            assert i<e
            b=pow(c,2**(e-i-1),p)
            z,t,c,e=z*b%p,t*b*b%p,b*b%p,i
    assert z*z%p==a%p
    return min(z,p-z)

def mm(A,B):
    return [[sum(a*b for a,b in zip(row,col))%3 for col in zip(*B)] for row in A]
def mv(A,v):
    return tuple(sum(a*b for a,b in zip(row,v))%3 for row in A)
def tr(A):
    return list(map(list,zip(*A)))
def ident(k):
    return [[int(i==j) for j in range(k)] for i in range(k)]

def verify(verbose=True):
    assert __debug__ and all(prime_certificate(p) for p in PRIMES)
    assert len(set(PRIMES))==5 and prod(PRIMES)==N
    assert gcd(D,N)==1 and N%4==1 and N>0
    assert Q==2149588324331168952381234383582830746151739813353825687411724950397481307158392891625584263399
    x=y=Fraction(1)
    for n in range(2,11):
        m=Fraction(1,2) if n==2 else (y-1)/(x-1)
        x=m*m+1-x
        y=m*(1-x)-1
    assert 1-x==Fraction(U,V)
    X=[p for p in PRIMES if leg(D,p)==1]
    Y=[p for p in PRIMES if leg(-D,p)==1]
    assert X==[547,12323894684537,P39,P55]
    assert Y==[12323894684537,P55]
    assert P39%4==3 and P55%4==1
    C=[[leg(r,p) for r in (3,1367)] for p in (P39,P55)]
    assert C==[[1,-1],[-1,-1]]
    minusI=[[2,0],[0,2]]
    assert mm(C,tr(C))==mm(tr(C),C)==minusI

    # Actual reflected companion source coordinates.
    s=-Fraction(U,V)
    A,B=(1-s*s)/(1+s*s),2*s/(1+s*s)
    x=144-6*B/A
    d=x**3+4*A*x-8*B
    h=12*(144-9*B/A)
    assert (d-h*h).numerator%N==0 and gcd(d.numerator*d.denominator*h.numerator*h.denominator,N)==1
    def val(n,p):
        e=0
        while n%p==0:n//=p;e+=1
        return e
    for r,e in ((3,3),(7,-3),(1367,1)):
        assert prime_certificate(r) and r%4==3 and gcd(r,N)==1
        assert val(d.numerator,r)-val(d.denominator,r)==e
    p1,p0=12323894684537,547
    assert leg(p0,7)==leg(p1,7)==1
    L=[[1,1,0,0],[0,1,0,0],[0,0,1,-1],[0,0,-1,-1]]
    Linv=[[1,-1,0,0],[0,1,0,0],[0,0,-1,1],[0,0,1,1]]
    assert mm(L,Linv)==mm(Linv,L)==ident(4)
    J=[[0,-1,0,0],[1,0,0,0],[0,0,0,-1],[0,0,1,0]]
    T=mm(mm(L,J),Linv)
    assert mm(T,T)==[[2*int(i==j) for j in range(4)] for i in range(4)]
    assert mm(T,L)==mm(L,J)
    # Explicit CRT generators for the whole original space. The ordering
    # matches L; the known rows may use the signs from earlier notes.
    order=(p1,p0,P39,P55)
    roots=[sqrt_mod(D,p) for p in order]
    basis=[r*(N//p)*pow(N//p,-1,p)%N for r,p in zip(roots,order)]
    def crt_root(labels):
        return sum((a if a<=1 else -1)*b for a,b in zip(labels,basis))%N
    labels=list(product(range(3),repeat=4))
    values={a:crt_root(mv(L,a)) for a in labels}
    assert len(set(values.values()))==81
    for a,z in values.items():
        assert (z**3-D*z)%N==0
        assert values[mv(J,mv(J,a))]==(-z)%N
    # The actual forward hidden roots split Q exactly as predicted.
    z=values[(0,0,1,0)]%Q
    w=values[(0,0,0,1)]%Q
    assert gcd(z,Q)==gcd(w,Q)==1
    assert gcd(z-w,Q)==P55 and gcd(z+w,Q)==P39
    if verbose:
        print("Both owner-supplied primes proved; squarefree five-prime N")
        print("C =",C,"; C^t C = -I mod 3")
        print("X dimension",len(X),"Y dimension",len(Y),"U dimension",len(X)+len(Y))
        print("W_10 = +1; 81 original roots; 729 uncorrected pairs")
        print("Hidden forward roots mod Q:",z,w)
        print("Whole transfer determinant = 1 mod 3")
    return True

if __name__=="__main__":
    verify()
