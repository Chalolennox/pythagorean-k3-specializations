"""Exact witnesses for finite-level eligible reciprocity transport.
No factorization of huge orbit values and no actual prime-tail estimate.
Python standard library only.
"""
from math import gcd, lcm, isqrt
ANCHORS = (197, 307, 12281)
L = lcm(2,92,163,1534)
assert L == 11501932
# mask, p, #J(Fp), ord(P), selected index mod ord, t, split/nonsplit/long-order Frobenius primes
ROWS = [
    (0, 1229, 1232, 616, 137, 39, 5, 7, 5),
    (1, 2293, 2328, 388, 129, 1743, 5, 19, 5),
    (2, 2131, 2062, 1031, 388, 1690, 7, 5, 5),
    (3, 547, 510, 51, 10, 284, 7, 5, 5),
    (4, 1319, 1308, 654, 245, 934, 43, 5, 5),
    (5, 1187, 1222, 611, 40, 776, 19, 5, 5),
    (6, 1483, 1522, 761, 50, 846, 7, 5, 5),
    (7, 823, 852, 426, 211, 816, 7, 5, 5),
]
def prime(p):
    return p>1 and all(p%d for d in range(2,isqrt(p)+1))
def char(x,p):
    y=pow(x%p,(p-1)//2,p)
    return -1 if y==p-1 else y
def count(p):
    squares={y*y%p for y in range(1,p)}
    return 1+sum(1 if z==0 else 2 if z in squares else 0
                 for x in range(p) for z in [x*(x*x-2*x+2)%p])
def add(Q,R,p):
    if Q is None:return R
    if R is None:return Q
    x,y=Q; u,v=R
    if x==u and (y+v)%p==0:return None
    m=((3*x*x-4*x+2)*pow(2*y,-1,p) if x==u else
       (v-y)*pow(u-x,-1,p))%p
    z=(m*m+2-x-u)%p
    return z,(m*(x-z)-y)%p
def mul(n,Q,p):
    A=None
    while n:
        if n%2:A=add(A,Q,p)
        Q=add(Q,Q,p);n//=2
    return A
def factors(n):
    out=[]
    for q in range(2,isqrt(n)+1):
        if n%q==0:
            out.append(q)
            while n%q==0:n//=q
    if n>1:out.append(n)
    return out
def trace(q):return q+1-count(q)
for p,r in zip(ANCHORS,(92,163,1534)):
    assert prime(p) and mul(r,(1,1),p) is None
    assert all(mul(r//q,(1,1),p) is not None for q in factors(r))
for mask,p,N,r,n,t,s,u,h in ROWS:
    assert prime(p) and p not in ANCHORS and p not in (2,3,23)
    assert count(p)==N and N%p!=0 and N%r==0
    assert mul(r,(1,1),p) is None
    assert all(mul(r//q,(1,1),p) is not None for q in factors(r))
    assert sum((char(a,p)==-1)*2**i for i,a in enumerate(ANCHORS))==mask
    Q=mul(n,(1,1),p)
    assert Q and (1-Q[0])%p==t
    assert (t**6-30*t**4-24*t*t-1)%p==0
    assert char(2*t*(1-t*t),p)==1
    g=gcd(L,r)
    assert (n-1)%g==0
    k=((n-1)//g*pow(L//g,-1,r//g))%(r//g)
    index=1+L*k
    assert index%2==1 and index%r==n%r and mul(index,(1,1),p)==Q
    for q,sign in [(s,1),(u,-1)]:
        a=trace(q)
        assert q!=p and a%p!=0 and char(a*a-4*q,p)==sign
    # Frobenius M satisfies M^2=a M-h*I, and is nonscalar.
    a=trace(h)
    assert h!=p and (a*a-4*h)%p!=0
    b,c=1,0
    for i in range(1,6):
        assert b%p!=0
        b,c=(b*a+c)%p,(-b*h)%p
    print(mask,p,N,r,n,t,index)
# local affine generation failure formula
for q in (3,5,7,11):
    size=rank1=rank0=0
    for a in range(q):
        for b in range(q):
            for c in range(q):
                for d in range(q):
                    if (a*d-b*c)%q==0:continue
                    size+=1
                    if (a,b,c,d)==(1,0,0,1):rank0+=1
                    elif ((a-1)*(d-1)-b*c)%q==0:rank1+=1
    assert size==q*(q-1)**2*(q+1)
    assert rank0==1 and rank1==q**3-2*q-1
    assert rank1*q+rank0*q*q==q*(q**3-q-1)
    assert (q**3-q-1)*1 <= 2*(q-1)**2*(q+1)
print("PASS: 8 eligible witnesses, progression compatibility, projective image certificates, affine count")
