#!/usr/bin/env python3
"""Independent stdlib-only re-check of the order-side sieve in PR #92.

Written by Claude (a language model), independent of the PR author's scripts
(pr92_order_side_scan.cpp / pr92_order_side_filter.py). No human has checked it.

Curve J: y^2 = x^3 - 2x^2 + 2x, P = (1,1), t_n = 1 - x(nP).
What it checks (exact integer/rational arithmetic only, no floats, no packages):
  1. psi_n(P) from the division-polynomial recurrence w_0..w_4 = 0,1,2,3,-20
     satisfy t_n = w_{n-1}w_{n+1}/w_n^2 against the group law in Fractions, n<=40.
  2. For each reduction order r<=R, strip the 6-part and w_{r/q} from |w_r|,
     take gcds with Phi(U_a,V_a)=U^6-30U^4V^2-24U^2V^4-V^6 for 2<=a<=r/2,
     factor the gcds by trial division / Pollard rho, keep primes p>=5 of exact
     order r with (2t(1-t^2)/p)=1, and compute the forbidden classes B(r).
  3. Prints the eligible (r, p, classes) rows and the exact density delta_200
     (by exact CRT inclusion-exclusion) for comparison with
     notes/data/pr92_order_side_verified450.txt (done by diff, not in code).
What it does NOT check: the mathematical claims about completeness of the
sieve, anything beyond r<=R, or the global tail. It does not check x and y^2
square conditions beyond the single character used by the PR's own filter.
Usage: python3 -I pr92_claude_order_side_check.py [R=400]
Runtime: about 105 s for R=400 (about 2 s for R=200, 21 s for R=300). R=450 would
take longer than two minutes and was not run. Only R<=400 is covered.
"""
import sys, time, random
from fractions import Fraction
from math import gcd

R = int(sys.argv[1]) if len(sys.argv) > 1 else 400
t0 = time.time()

# --- w_n ---
w = [0]*(R+3); w[1]=1; w[2]=2; w[3]=3; w[4]=-20
for n in range(5, R+2):
    m = n//2
    if n % 2: w[n] = w[m+2]*w[m]**3 - w[m-1]*w[m+1]**3
    else:
        num = w[m]*(w[m+2]*w[m-1]**2 - w[m-2]*w[m+1]**2)
        assert num % 2 == 0; w[n] = num//2

# --- check 1: against group law ---
def add(A,B):
    if A is None: return B
    if B is None: return A
    x,y=A; X,Y=B
    if x==X:
        if y+Y==0: return None
        s=(3*x*x-4*x+2)/(2*y)
    else: s=(Y-y)/(X-x)
    z=s*s+2-x-X
    return z, s*(x-z)-y
P=(Fraction(1),Fraction(1)); Q=None
for n in range(1,41):
    Q=add(Q,P)
    assert Q[1]**2==Q[0]**3-2*Q[0]**2+2*Q[0]
    assert 1-Q[0]==Fraction(w[n-1]*w[n+1], w[n]**2), n
print("CHECK1 ok: t_n = w_{n-1}w_{n+1}/w_n^2 for n<=40")

# --- primality / factoring ---
def isprime(n):
    if n<2: return False
    for p in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n%p==0: return n==p
    d=n-1;s=0
    while d%2==0: d//=2;s+=1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37):
        x=pow(a,d,n)
        if x in (1,n-1): continue
        for _ in range(s-1):
            x=x*x%n
            if x==n-1: break
        else: return False
    return True
def rho(n):
    if n%2==0: return 2
    while True:
        c=random.randrange(1,n); x=y=random.randrange(n); d=1
        while d==1:
            x=(x*x+c)%n; y=(y*y+c)%n; y=(y*y+c)%n; d=gcd(abs(x-y),n)
        if d!=n: return d
def factor(n,out=None):
    out = {} if out is None else out
    if n==1: return out
    if isprime(n): out[n]=out.get(n,0)+1; return out
    for p in range(2,1000):
        if n%p==0:
            out[p]=out.get(p,0)+1; return factor(n//p,out)
    d=rho(n); factor(d,out); factor(n//d,out); return out
random.seed(1)

def strip(a,b):
    while a!=1:
        g=gcd(a,b)
        if g==1: break
        a//=g
    return a

def ec_mul_mod(n,p):
    # multiples of P mod p, affine; returns None for infinity
    def ad(A,B):
        if A is None: return B
        if B is None: return A
        x,y=A;X,Y=B
        if x==X:
            if (y+Y)%p==0: return None
            s=(3*x*x-4*x+2)*pow(2*y,-1,p)%p
        else: s=(Y-y)*pow(X-x,-1,p)%p
        z=(s*s+2-x-X)%p
        return z,(s*(x-z)-y)%p
    Qn=None;A=(1,1)
    while n:
        if n&1: Qn=ad(Qn,A)
        A=ad(A,A); n//=2
    return Qn

rows=[]; elig={}
for r in range(2,R+1):
    b=strip(abs(w[r]),6)
    for q in factor(r):
        b=strip(b,w[r//q])
    if b==1: continue
    for a in range(2,r//2+1):
        U=w[a-1]*w[a+1]%b; V=w[a]*w[a]%b
        U2=U*U%b; V2=V*V%b
        F=(U2*U2*U2-30*U2*U2*V2-24*U2*V2*V2-V2*V2*V2)%b
        g=gcd(b,F)
        if g>1: rows.append((r,a,g))
print("GCD rows:",len(rows))
for r,a,g in rows:
    for p,e in factor(g).items():
        assert p>=5 and ec_mul_mod(r,p) is None
        assert all(ec_mul_mod(r//q,p) is not None for q in factor(r))
        Qa=ec_mul_mod(a,p); t=(1-Qa[0])%p
        assert (pow(t,6,p)-30*pow(t,4,p)-24*t*t-1)%p==0
        ch=pow(2*t*(1-t*t)%p,(p-1)//2,p)
        if ch==1: elig.setdefault((r,p),set()).update((a,(-a)%r))
B={}
for (r,p),aa in sorted(elig.items()):
    assert not any((a+2)%r in aa for a in aa)
    B.setdefault(r,set()).update((a+u)%r for a in aa for u in (-1,1))
    print("ELIGIBLE",r,p,sorted(aa))
for r,bb in sorted(B.items()):
    print("FORBIDDEN",r,len(bb),sorted(bb))

def crt(a,m,b,n):
    g=gcd(m,n)
    if (b-a)%g: return None
    d=n//g; k=((b-a)//g*pow(m//g,-1,d))%d if d>1 else 0
    return (a+m*k)%(m*d), m*d
def density(items,i=0,a=0,m=1):
    if i==len(items): return Fraction(1,m)
    r,bb=items[i]; ans=density(items,i+1,a,m)
    for b in bb:
        x=crt(a,m,b,r)
        if x is not None: ans-=density(items,i+1,*x)
    return ans
if R>=200:
    d=density([(r,bb) for r,bb in sorted(B.items()) if r<=200])
    print("DENSITY_200",d)
if R>=450:
    d=density([(r,bb) for r,bb in sorted(B.items()) if r<=200])
    tail=sum((Fraction(len(bb),r) for r,bb in B.items() if r>200),Fraction(0))
    print("TAIL_SUM",tail); print("LOWER_BOUND",d-tail)
print("elapsed seconds: %.0f"%(time.time()-t0))
