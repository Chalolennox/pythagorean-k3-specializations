#!/usr/bin/env python3
"""Independent check of numerical/identity claims in PR #93 notes of 2026-12-21.
Written by Claude (a language model), independent of the PR author's scripts.
No human has checked it. Evidence from Claude only; NOT a human check, NOT Certified.

Checks (stdlib only, exact integer/Fraction arithmetic, no floating point claims):
 A. Complete sextic hit list for all primes 5<=p<=1100 (orbit of P=(1,1) on
    J: y^2=x^3-2x^2+2x, t=1-x, D(t)=t^6-30t^4-24t^2-1, eligible = gamma(t)=2t(1-t^2)
    a nonzero square mod p) versus the list transcribed in
    notes/correction_endpoint_exact_finite_prime_means.md; plus q=1229, 1367 data.
 B. Exact rational multiples of P: [98]P (t mod 529, v_23(D)=1) and [690]P
    (v_1367 of x,y), and D'(853) mod 1367.
 C. Algebraic identities at many rational points (gamma ratio, D under the 2-torsion
    translate, isogeny map, genus-2 equation) and Res(D,-2B) by an exact Sylvester
    determinant; gcd(D,B) mod 7,103,519521 and absence of hits there.
 D. Densities: 1/7084, rho, and the exact conditional mean E(C^1100|E_1367) and the
    mean shift of the note (rational arithmetic), and the 2x2 table given e,o,mu.
Does NOT check: the p-adic equidistribution/independence assumptions, the
formal-group argument beyond the two valuations computed, Faltings/Mordell-Lang
finiteness, the rank-zero 2-descent for L_d, mu=-fhat(0) (taken from the note).
Runtime: about 1-2 minutes (CPython, one core).
"""
from fractions import Fraction as F
from math import gcd, lcm
from itertools import combinations
import random, time
T0=time.time()

def primes(n):
    s=bytearray([1])*(n+1); s[0:2]=b'\0\0'
    for i in range(2,int(n**.5)+1):
        if s[i]: s[i*i::i]=bytearray(len(s[i*i::i]))
    return [i for i in range(n+1) if s[i]]
D=lambda t:t**6-30*t**4-24*t**2-1
def chi(a,p):
    a%=p
    if a==0: return 0
    return 1 if pow(a,(p-1)//2,p)==1 else -1
def orbit(p):
    P=(1,1%p); Q=P; out={}; n=1
    while True:
        out[n]=Q
        x1,y1=Q; x2,y2=P
        if x1==x2:
            if (y1+y2)%p==0: break
            lam=(3*x1*x1-4*x1+2)*pow(2*y1,-1,p)%p
        else:
            lam=(y2-y1)*pow(x2-x1,-1,p)%p
        x3=(lam*lam+2-x1-x2)%p; y3=(lam*(x1-x3)-y1)%p
        Q=(x3,y3); n+=1
    return n+1,out
def hits(p):
    o,out=orbit(p); el=[];inel=[]
    for n,(x,y) in out.items():
        t=(1-x)%p
        if D(t)%p==0:
            (el if chi(2*t*(1-t*t),p)==1 else inel).append(n)
    return o,sorted(el),sorted(inel)

print("== A. hit lists")
raw_note=[(23,10,[],[2,8]),(83,39,[12,16,23,27],[]),(149,84,[16,68],[]),(197,92,[33,59],[]),
(307,163,[3,37,126,160],[23,53,110,140]),(467,227,[],[94,133]),(541,288,[],[8,40,248,280]),
(547,51,[10,41],[]),(599,306,[],[9,297]),(631,338,[67,271],[6,332]),(653,348,[],[24,324]),
(757,356,[72,84,272,284],[]),(823,426,[22,211,215,404],[126,183,243,300])]
mine=[]
for p in primes(1100):
    if p<5: continue
    o,e,i=hits(p)
    if e or i: mine.append((p,o,e,i))
print("computed list equals note list (p<=1100):", mine==raw_note, " number of primes with hits:",len(mine))
for q in (1229,1367):
    print(q,hits(q))
for q in (7,103):
    print(q,"order",orbit(q)[0],"hits",hits(q)[1:])

print("== B. exact multiples")
def add(A,B):
    if A is None: return B
    if B is None: return A
    (x1,y1),(x2,y2)=A,B
    if x1==x2:
        if y1+y2==0: return None
        lam=(3*x1*x1-4*x1+2)/(2*y1)
    else: lam=(y2-y1)/(x2-x1)
    x3=lam*lam+2-x1-x2
    return (x3,lam*(x1-x3)-y1)
def mul(n,P):
    R=None; Q=P
    while n:
        if n&1: R=add(R,Q)
        Q=add(Q,Q); n>>=1
    return R
P=(F(1),F(1))
def vp(fr,p):
    a,b=fr.numerator,fr.denominator; v=0
    while a and a%p==0: a//=p; v+=1
    while b%p==0: b//=p; v-=1
    return v
Q98=mul(98,P); x98=Q98[0]; t98=1-x98
print("[98]P: t mod 529 =", t98.numerator*pow(t98.denominator,-1,529)%529,
      " v23(x)=",vp(x98,23)," v23(D(t))=",vp(D(t98),23))
Q690=mul(690,P)
print("[690]P: v1367(x)=",vp(Q690[0],1367)," v1367(y)=",vp(Q690[1],1367),
      " (bits of numerator of x: %d)"%Q690[0].numerator.bit_length())
Q592=mul(592,P)
print("[592]P x equals [98]P x:", Q592[0]==x98)
t=853; Dp=lambda t:6*t**5-120*t**3-48*t
print("D(853) mod 1367 =",D(t)%1367," D'(853) mod 1367 =",Dp(t)%1367)
x1367=(1-853)%1367
print("t mod 1367 at n=98,592:",[ (1-orbit(1367)[1][n][0])%1367 for n in (98,592)])

print("== C. identities")
random.seed(1)
Bp=lambda t:27*t**6-27*t**4-32*t**3-27*t**2+27
ok=True
for _ in range(200):
    x=F(random.randint(-50,50),random.randint(1,30))
    if x in (0,): continue
    t=1-x; tp=(t+1)/(t-1) if t!=1 else None
    if tp is None: continue
    g=lambda t:2*t*(1-t*t)
    ok&= (g(tp)==4*g(t)/x**4) and (g(t)==2*x*(x-1)*(x-2))
    ok&= ((1-t)**6*D(tp)==-2*Bp(t)) and (tp==1-2/x)
    X=x-2+2/x
    ok&= (g(t)==2*x*x*(X-1))
    # isogeny map: y^2=x(x^2-2x+2) -> Y^2=X^3+4X^2-4X (with y^2 as value)
    y2=x*(x*x-2*x+2); Y2=y2*(1-2/x**2)**2
    ok&= (Y2==X**3+4*X**2-4*X)
    ok&= (D(1-x)*D(1-2/x)==-2*(27*X**6-999*X**4+2030*X**3-1365*X**2+312*X-32))
    d=F(random.randint(1,9)*random.choice((1,-1)),random.randint(1,5)); u=F(random.randint(1,9),random.randint(1,9))
    Xd=1+2*d*u*u
    ok&= (Xd**3+4*Xd**2-4*Xd==1+14*d*u**2+28*d**2*u**4+8*d**3*u**6)
print("identities hold at 200 random rational points:",ok)
# resultant via Sylvester determinant (exact)
def det(M):
    n=len(M); M=[[F(v) for v in r] for r in M]; d=F(1)
    for c in range(n):
        piv=next((r for r in range(c,n) if M[r][c]!=0),None)
        if piv is None: return F(0)
        if piv!=c: M[c],M[piv]=M[piv],M[c]; d=-d
        d*=M[c][c]
        for r in range(c+1,n):
            f=M[r][c]/M[c][c]
            if f:
                for k in range(c,n): M[r][k]-=f*M[c][k]
    return d
def res(f,g): # coefficient lists, high->low
    m,n=len(f)-1,len(g)-1; N=m+n; S=[]
    for i in range(n): S.append([0]*i+f+[0]*(N-m-1-i))
    for i in range(m): S.append([0]*i+g+[0]*(N-n-1-i))
    return det(S)
Dc=[1,0,-30,0,-24,0,-1]; B2=[-54,0,54,64,54,0,-54]
r=res(Dc,B2); print("Res(D,-2B) =",r," equals 2^17*7*103*519521^2:",r==2**17*7*103*519521**2)
def pmod(a,p): return [x%p for x in a]
def pgcd(a,b,p):
    def trim(a):
        while a and a[0]%p==0: a=a[1:]
        return a
    a,b=trim(pmod(a,p)),trim(pmod(b,p))
    while b:
        while len(a)>=len(b) and a:
            f=a[0]*pow(b[0],-1,p)%p
            a=[(a[i]-f*(b[i] if i<len(b) else 0))%p for i in range(len(a))]
            a=trim(a)
        a,b=b,a
    inv=pow(a[0],-1,p); return [x*inv%p for x in a]
Bc=[27,0,-27,-32,-27,0,27]
for p in (7,103,519521):
    g=pgcd(Dc,Bc,p)
    roots=[t for t in range(p) if sum(c*pow(t,len(g)-1-i,p) for i,c in enumerate(g))%p==0] if p<1000 else None
    o,out=orbit(p)
    gv=lambda t:sum(c*pow(t,len(g)-1-i,p) for i,c in enumerate(g))%p
    h=[n for n,(x,y) in out.items() if gv((1-x)%p)==0]
    print("p=%d gcd(D,B)=%s order(P)=%d hit indices=%s"%(p,g,o,h))

print("== D. densities and means")
print("2/lcm(92,616) =",F(2,lcm(92,616)),"; product of marginals =",F(2,616)*F(2,92))
rho=F(2,690)*F(1367,1368); print("rho =",rho,float(rho))
raw=[x for x in raw_note if x[0] not in (541,653)]
def cond_mean(active,H,restrict=None,start=F(1),skip=()):
    s=F(0);cnt=0
    for n in range(H):
        if restrict and n%690 not in restrict: continue
        m=start
        for p,o,e,i in active:
            if p in skip: continue
            g=gcd(H,o)
            ep=F(1) if p%4==1 else F(1,p+1); ip=F(0) if p%4==1 else F(p,p+1)
            m*=1-2*(sum((x-n)%g==0 for x in e)*ep+sum((x-n)%g==0 for x in i)*ip)/F(o,g)
        s+=m;cnt+=1
    return s/cnt,cnt
H0=lcm(2,*(gcd(a[1],b[1]) for a,b in combinations(raw,2)))
print("H(B=1100) =",H0)
sums=[F(0),F(0)]
for n in range(H0):
    m=F(1)
    for p,o,e,i in raw:
        g=gcd(H0,o); ep=F(1) if p%4==1 else F(1,p+1); ip=F(0) if p%4==1 else F(p,p+1)
        m*=1-2*(sum((x-n)%g==0 for x in e)*ep+sum((x-n)%g==0 for x in i)*ip)/F(o,g)
    sums[n%2]+=m
ev,od=[2*x/H0 for x in sums]; mean=(ev+od)/2
print("Mean(C^1100) =",mean,float(mean)," even =",float(ev)," odd =",float(od))
H1=lcm(H0,690); print("H1 =",H1)
Ec,cnt=cond_mean(raw,H1,restrict=(98,592),start=F(-1),skip=(23,))
print("classes:",cnt," E(C^1100|E_1367) =",Ec,float(Ec))
print("note value matches:",Ec==F(-9671430535617358295920,12879100216482743522097))
shift=-2*rho*Ec; print("shift =",shift,float(shift)," matches note:",shift==F(661042277109446439526132,151960503454279890817222503))
print("new mean =",float(mean+shift))
mu=0.5922653741610511
for a in (1,-1):
    row=[((1+a*float(ev))*(1+a*b*mu)+(1+a*float(od))*(1-a*b*mu))/8 for b in (1,-1)]
    print("table row X=%+d:"%a,row)

print("== E. extra")
Q592=mul(592,P); t592=1-Q592[0]
print("[592]P: t mod 529 =",t592.numerator*pow(t592.denominator,-1,529)%529," v23(D(t))=",vp(D(t592),23))
p=519521; print("roots -37491, 134939 are roots of gcd poly mod 519521:",[ (t*t-97448*t+97449)%p==0 for t in (-37491,134939)], " sum/product:",( -37491+134939-97448)%p==0, (-37491*134939-97449)%p==0)
# discriminant of X^3-30X^2-24X-1 : disc of a x^3+b x^2+c x+d
a,b,c,d=1,-30,-24,-1
print("disc(X^3-30X^2-24X-1) =",18*a*b*c*d-4*b**3*d+b*b*c*c-4*a*c**3-27*a*a*d*d)
def count(dd,p):
    n=1
    for Z in range(p):
        r=(Z**3+8*dd*Z*Z-16*dd*dd*Z)%p
        n+= 1 if r==0 else (2 if pow(r,(p-1)//2,p)==1 else 0)
    return n
for dd in (1,-1): print("#L_d(F_p), d=%d, p=7,11:"%dd,count(dd,7),count(dd,11))
print("runtime %.1f s"%(time.time()-T0))
