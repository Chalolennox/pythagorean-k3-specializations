#!/usr/bin/env python3
"""Independent check of notes/twin_cutoffs_lag_two.md (PR #93, head 297a2bc).
Written by Claude (a language model), independent of the PR author's scripts
(scripts/verify_twin_lag_two.py needs SymPy and cypari2, not used here).
No human has checked it. Evidence from Claude only; NOT a human check, NOT Certified.
Standard library only, exact integer arithmetic. Runtime: about 5 seconds.

Curve J: y^2 = x^3-2x^2+2x, P=(1,1), T=(0,0), 2P=(1/4,-5/8), t=1-x,
D(t)=t^6-30t^4-24t^2-1.
Checks:
 A. For every prime 5<=p<5000, all pairs (Q, Q+2P) of affine points of J(F_p)
    with D(1-x)=0 mod p at both: list the primes with such a pair, plus 47, 18637,
    36997 individually (pairs of t residues, note's table).
 B. p=18637: order of P is 9368, and [4683]P+T has t=14873.
 C. Twin primes 1913939, 1913941: primality, (2/p), #J(F_p)=2m by Euler
    criterion count, order of P equals m, gcd(m,m')=1, largest prime factor of
    the product, the listed simple root t, eligibility symbol (2t(1-t^2)/p),
    x square, [m]P=O, and the +-127 offset window hit pattern.
DOES NOT check: completeness of the resultant factorisation (needs a CAS),
the CRT/cylinder arguments, or the tail-periodicity obstruction.
"""
from math import gcd
def isprime(n):
    if n<2: return False
    i=2
    while i*i<=n:
        if n%i==0: return False
        i+=1
    return True
def leg(a,p):
    a%=p
    if a==0: return 0
    return 1 if pow(a,(p-1)//2,p)==1 else -1
def D(t,p): return (t**6-30*t**4-24*t**2-1)%p
def add(A,B,p):
    if A is None: return B
    if B is None: return A
    x1,y1=A;x2,y2=B
    if x1==x2:
        if (y1+y2)%p==0: return None
        h=(3*x1*x1-4*x1+2)*pow(2*y1,-1,p)%p
    else:
        h=(y2-y1)*pow(x2-x1,-1,p)%p
    x3=(h*h+2-x1-x2)%p
    return (x3,(h*(x1-x3)-y1)%p)
def mul(n,A,p):
    if n<0: A=(A[0],(-A[1])%p) if A else None; n=-n
    R=None
    while n:
        if n&1: R=add(R,A,p)
        A=add(A,A,p); n>>=1
    return R
def sqrt_mod(a,p):
    a%=p
    if a==0: return 0
    if leg(a,p)!=1: return None
    if p%4==3:
        r=pow(a,(p+1)//4,p); return r if r*r%p==a else None
    # Tonelli-Shanks
    q=p-1;s=0
    while q%2==0: q//=2;s+=1
    z=2
    while leg(z,p)!=-1: z+=1
    c=pow(z,q,p);r=pow(a,(q+1)//2,p);t=pow(a,q,p);m=s
    while t!=1:
        i=0;tt=t
        while tt!=1: tt=tt*tt%p;i+=1
        b=pow(c,1<<(m-i-1),p);r=r*b%p;c=b*b%p;t=t*c%p;m=i
    return r if r*r%p==a else None
def sextic_points(p):
    out=[]
    for t in range(p):
        if D(t,p)==0:
            x=(1-t)%p
            y=sqrt_mod(x**3-2*x*x+2*x,p)
            if y is None: continue
            out.append((t,x,y))
            if y: out.append((t,x,(-y)%p))
    return out
def inv(a,p): return pow(a,-1,p)
def pairs(p):
    shift=(inv(4,p),(-5*inv(8,p))%p)
    res=[]
    for t,x,y in sextic_points(p):
        V=add((x,y),shift,p)
        if V is not None and D(1-V[0],p)==0:
            res.append((t,(1-V[0])%p))
    return res
def order(P,p,bound):
    R=P
    for k in range(1,bound+1):
        if R is None: return k
        R=add(R,P,p)
    return None
def factor_max(n):
    m=1;i=2
    while i*i<=n:
        while n%i==0: m=max(m,i); n//=i
        i+=1
    return max(m,n) if n>1 else m

print("A. primes 5<=p<5000 with an adjacent (Q, Q+2P) pair of sextic roots")
for p in range(5,5000):
    if isprime(p):
        r=pairs(p)
        if r: print(" ",p,sorted(set(r)))
for p in (18637,36997):
    print("  p=%d pairs (t,t')"%p,sorted(set(pairs(p))))
p=18637;P=(1,1)
print("B. order of P mod 18637:",order(P,p,20000),
      "; t of [4683]P+T:", (1-add(mul(4683,P,p),(0,0),p)[0])%p)
print("C. twin primes")
ms={}
for p,m,t0,chi in [(1913939,956847,764642,-1),(1913941,956732,306184,1)]:
    assert isprime(p)
    cnt=1+sum(1+leg(x**3-2*x*x+2*x,p) for x in range(p))
    P=(1,1)
    # exact order: m*P=O and m/q*P != O for each prime q|m
    n=m;qs=[];i=2
    while i*i<=n:
        if n%i==0:
            qs.append(i)
            while n%i==0: n//=i
        i+=1
    if n>1: qs.append(n)
    exact=mul(m,P,p) is None and all(mul(m//q,P,p) is not None for q in qs)
    print("  p=%d (2/p)=%d #J=%d (2m=%d) order(P)=m:%s  largest prime of m=%d"%(p,leg(2,p),cnt,2*m,exact,max(qs)))
    ms[p]=m
    x=(1-t0)%p
    print("   D(t0)=%d  x square=%d  (2t(1-t^2)/p)=%d (note %d)  p mod 4=%d"%(D(t0,p),leg(x,p),leg(2*t0*(1-t0*t0),p),chi,p%4))
    y=sqrt_mod(x**3-2*x*x+2*x,p)
    for lbl,Y in (("+y",y),("-y",(-y)%p)):
        Q=(x,Y)
        inP=mul(m,Q,p) is None
        hits=[]
        for j in range(-127,128):
            V=add(Q,mul(j,P,p),p)
            for i,W in enumerate((V,add(V,(0,0),p))):
                if W is not None and D(1-W[0],p)==0: hits.append((i,j))
        hh=[]
        for j in range(-127,128):
            V=mul(j,P,p)
            for i,W in enumerate((V,add(V,(0,0),p))):
                if W is not None and D(1-W[0],p)==0: hh.append((i,j))
        print("   lift %s: [m]Q=O:%s window hits %s ; off-choice (Q=O) hits %s"%(lbl,inP,hits,hh))
print("gcd(m,m')=",gcd(ms[1913939],ms[1913941])," largest prime of m*m'=",factor_max(ms[1913939]*ms[1913941]))
