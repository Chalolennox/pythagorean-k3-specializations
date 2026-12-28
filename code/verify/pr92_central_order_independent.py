#!/usr/bin/env python3
"""Independent exact re-check of part of PR #92's central-order note (stdlib only, no SymPy).
Written by Claude (a language model), independent of the PR author's scripts; no human has checked it.
Runtime: under 1 second (measured 0.12 s) (Python 3, no packages).

Checks (exact integer arithmetic):
 (1) G(x) printed in notes/ORDER_SIEVE_CENTRAL_TAIL_2026-12-04.md equals Res_z(h, q_x) at 25 integer x
     (Sylvester determinant, Bareiss); deg G = 12 so 25 points determine it.
 (2) R2=Res_x(G,f), R3=Res_x(G,P3), R4=Res_x(G,P4) equal the stated integers; the stated factorizations of
     |R3| and |R4| multiply back to |R3|, |R4|, and each stated factor > 2^30 is a strong probable prime
     (Miller-Rabin with 12 fixed bases, deterministic below 3.3e24).
 (3) For p in {83, 74101}: all m mod r with ord(mP)=3 for which a neighbour (m+-1)P is 'eligible'
     (t=1-x satisfies t^6-30t^4-24t^2-1=0 and 2t(1-t^2) is a nonzero square mod p) are listed by brute force
     over the whole cyclic group <P>; compare with the note's classes {13,26} mod 39 and {12416,24832} mod 37248.
 (4) p=18637: N=18736, ord(P)=9368, and both neighbours of 4684P are not eligible.
Does NOT check: factorization of 11895289402564762433 beyond primality, the p=217133753689 exclusion,
the d=4 candidates other than 7,71,409 sanity, the height/denominator argument, or any asymptotic claim.
"""
from fractions import Fraction
from math import prod

def det(M):
    n=len(M); M=[[Fraction(v) for v in r] for r in M]; d=Fraction(1)
    for i in range(n):
        piv=next((r for r in range(i,n) if M[r][i]!=0),None)
        if piv is None: return 0
        if piv!=i: M[i],M[piv]=M[piv],M[i]; d=-d
        d*=M[i][i]
        for r in range(i+1,n):
            f=M[r][i]/M[i][i]
            if f:
                for c in range(i,n): M[r][c]-=f*M[i][c]
    assert d.denominator==1
    return int(d)

def res(a,b):
    """Resultant of integer polys, coefficient lists highest degree first."""
    m=len(a)-1; n=len(b)-1; N=m+n
    M=[]
    for i in range(n): M.append([0]*i+a+[0]*(N-m-1-i))
    for i in range(m): M.append([0]*i+b+[0]*(N-n-1-i))
    return det(M)

h=[1,-6,-15,100,-189,162,-54]
G=[1,180,8370,15780,-62469,-142128,429402,-489924,264141,-208700,114048,-29160,2916]
def ev(c,x):
    v=0
    for a in c: v=v*x+a
    return v
for x in range(-12,13):
    q=[(x-1)**2,-2*x*x+2*x-4,x*x-4*x+4]
    assert res(h,q)==ev(G,x),x
print("(1) G(x)=Res_z(h,q_x) at 25 integer points: PASS")

f=[1,-2,2,0]; P3=[3,-8,12,0,-4]; P4=[2,-8,20,0,-40,32,-16]
R2=res(G,f); R3=res(G,P3); R4=res(G,P4)
assert R2==2**12*3**6*18637**2
assert R3==-299665759115732874309475692544
assert R4==-18582959615201687883282017670344920159748096
print("(2a) R2,R3,R4 equal the stated integers: PASS")
def mr(n):
    if n<2: return False
    bs=[2,3,5,7,11,13,17,19,23,29,31,37]
    for q in bs:
        if n%q==0: return n==q
    d=n-1;s=0
    while d%2==0: d//=2;s+=1
    for a in bs:
        x=pow(a,d,n)
        if x in(1,n-1): continue
        for _ in range(s-1):
            x=x*x%n
            if x==n-1: break
        else: return False
    return True
F3=[(2,12),(83,1),(74101,1),(11895289402564762433,1)]
F4=[(2,30),(7,3),(71,1),(409,1),(1151,1),(154417,1),(45023729,1),(217133753689,1)]
assert prod(p**e for p,e in F3)==-R3 and prod(p**e for p,e in F4)==-R4
for p,e in F3+F4:
    if p>2**30: assert mr(p),p
assert all(mr(p) for p,e in F3+F4)
print("(2b) stated factorizations multiply to |R3|,|R4|; all factors are probable primes: PASS")

def add(A,B,p):
    if A is None: return B
    if B is None: return A
    x,y=A;u,v=B
    if x==u:
        if (y+v)%p==0: return None
        k=(3*x*x-4*x+2)*pow(2*y,-1,p)%p
    else: k=(v-y)*pow(u-x,-1,p)%p
    X=(k*k+2-x-u)%p
    return X,(k*(x-X)-y)%p
def elig(Q,p):
    if Q is None: return False
    t=(1-Q[0])%p
    return (t**6-30*t**4-24*t*t-1)%p==0 and pow(2*t*(1-t*t)%p,(p-1)//2,p)==1
def orbit(p):
    pts=[None]; P=(1,1); Q=None
    assert (1-2+2-1)==0  # 1=1-2+2 so (1,1) lies on y^2=x^3-2x^2+2x
    pts=[]; Q=P
    while Q is not None: pts.append(Q); Q=add(Q,P,p)
    return pts   # pts[m-1]=mP, m=1..r-1; r=len+1
for p,exp in((83,[13,26]),(74101,[12416,24832])):
    pts=orbit(p); r=len(pts)+1
    mp=lambda m: None if m%r==0 else pts[m%r-1]
    def order(m):
        from math import gcd
        return r//gcd(m,r)
    got=[m for m in range(1,r) if order(m)==3 and (elig(mp(m+1),p) or elig(mp(m-1),p))]
    print(f"(3) p={p}: ord(P)={r}, eligible central order-3 classes {got}")
    assert r==(39 if p==83 else 37248) and got==exp
p=18637; pts=orbit(p); r=len(pts)+1
assert r==9368
mid=pts[4684-1]; assert mid==(3767,0)
assert not elig(pts[4683-1],p) and not elig(pts[4685-1],p)
print("(4) p=18637: ord(P)=9368, 4684P=(3767,0), neighbours not eligible: PASS")
