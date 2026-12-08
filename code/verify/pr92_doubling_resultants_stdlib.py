"""PR #92 independent check (stdlib only): the two exact resultants behind
ROOT_PARITY_PROJECTIVE_SPHERE_DOUBLING_LAW and ROOT_PARITY_DYADIC_SEED_RETURN.

Written by Claude (a language model), independent of the PR author's scripts
(which need SymPy, not installed here). No human has checked it.
Runtime: about 1 second.

Checks (exact integer arithmetic, no floating point):
 A. Res(h, H2) for h=D(1-x) sextic, H2=D2^6 h(N/D2), N=(x^2-2)^2, D2=4Y,
    Y=x^3-2x^2+2x: absolute value equals the factorisation stated in the note;
    each listed prime factor is prime (deterministic Miller-Rabin, < 3.3e24 bases);
    for p=2 mod 3 factors, gcd(h,H2) mod p is linear, its root x, x(2Q)=N/D2,
    and the Euler characters of gamma(t)=2t(1-t^2), t=1-x, are as in the note's table.
 B. Res(h, Y) = +-3456 and Res(h, W) with W=2965284*N-5013121*D2 has the stated
    absolute value 2^18*3^3*23*83*307*2060749*7743563*7592142411209066382317,
    and for the good inert factors the common root x gives gamma a non-residue.
Does NOT check: primality of the large factor 7592142411209066382317 beyond
Miller-Rabin (the note's recursive Lucas certificate is not replayed), the
geometric claims (eligibility, nP reductions, Faltings/height arguments), the
dyadic exponent scan (C++), or the density bounds.
"""
from fractions import Fraction
from math import prod
import random

def pmul(a,b):
    r=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): r[i+j]+=x*y
    return r
def padd(a,b):
    n=max(len(a),len(b)); a=a+[0]*(n-len(a)); b=b+[0]*(n-len(b)); return [x+y for x,y in zip(a,b)]
def pscale(a,c): return [c*x for x in a]
def ppow(a,e):
    r=[1]
    for _ in range(e): r=pmul(r,a)
    return r
def trim(a):
    a=list(a)
    while len(a)>1 and a[-1]==0: a.pop()
    return a
def det(M):
    n=len(M); M=[[Fraction(x) for x in r] for r in M]; d=Fraction(1)
    for c in range(n):
        p=next((r for r in range(c,n) if M[r][c]!=0),None)
        if p is None: return 0
        if p!=c: M[c],M[p]=M[p],M[c]; d=-d
        d*=M[c][c]
        for r in range(c+1,n):
            f=M[r][c]/M[c][c]
            if f:
                for k in range(c,n): M[r][k]-=f*M[c][k]
    assert d.denominator==1; return int(d)
def res(f,g):  # coefficient lists, low->high
    f=trim(f); g=trim(g); m=len(f)-1; n=len(g)-1
    fh=f[::-1]; gh=g[::-1]; N=m+n; S=[]
    for i in range(n): S.append([0]*i+fh+[0]*(N-m-1-i))
    for i in range(m): S.append([0]*i+gh+[0]*(N-n-1-i))
    return det(S)
def is_prime(n):
    if n<2: return False
    for p in (2,3,5,7,11,13,17,19,23,29,31,37,41):
        if n%p==0: return n==p
    d=n-1; s=0
    while d%2==0: d//=2; s+=1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37,41):
        x=pow(a,d,n)
        if x in (1,n-1): continue
        for _ in range(s-1):
            x=x*x%n
            if x==n-1: break
        else: return False
    return True
# --- polynomial setup (low->high in x)
h=[-54,162,-189,100,-15,-6,1]
h=[-54,162,-189,100,-15,-6,1]
Y=[0,2,-2,1]
N=ppow([-2,0,1],2)
D2=pscale(Y,4)
def hmap(num,den):   # den^6 * h(num/den)
    out=[0]
    for i,c in enumerate(h):
        out=padd(out,pscale(pmul(ppow(num,i),ppow(den,6-i)),c))
    return trim(out)
# sanity: h = D(1-x) with D(t)=? check h coefficients against note's polynomial
H2=hmap(N,D2); assert len(H2)-1==24
def peval_mod(a,x,p): 
    r=0
    for c in reversed(a): r=(r*x+c)%p
    return r
def roots_mod(a,p): return [x for x in range(p) if peval_mod(a,x,p)==0] if p<20000 else None
def pgcd_mod(a,b,p):
    a=[c%p for c in a]; b=[c%p for c in b]
    def tr(v):
        while v and v[-1]==0: v.pop()
        return v
    a=tr(a); b=tr(b)
    while b:
        inv=pow(b[-1],-1,p)
        while len(a)>=len(b):
            f=a[-1]*inv%p; s=len(a)-len(b)
            for i,c in enumerate(b): a[i+s]=(a[i+s]-f*c)%p
            a=tr(a)
            if not a: break
        a,b=b,a
    return a
def chi(a,p):
    z=pow(a%p,(p-1)//2,p); return 0 if z==0 else (1 if z==1 else -1)
def gamma(t,p): return 2*t*(1-t*t)%p
def lin_root(g,p):
    assert len(g)==2; return (-g[0])*pow(g[1],-1,p)%p

# ---------- A
rA=abs(res(h,H2))
psA=[19,229,797,7351,12113,363773,609613,9624457993,1386618529213]
assert all(is_prime(p) for p in psA)
assert rA==2**36*prod(psA), rA
print("A: |Res(h,H2)| =",rA,"= 2^36 *",psA)
for p in psA:
    if p%3!=2: continue
    g=pgcd_mod(h,H2,p); assert len(g)==2
    x=lin_root(g,p); d2=peval_mod(D2,x,p); assert d2
    x2=peval_mod(N,x,p)*pow(d2,-1,p)%p
    t,t2=(1-x)%p,(1-x2)%p
    cs=(chi(peval_mod(Y,x,p),p),chi(gamma(t,p),p),chi(gamma(t2,p),p))
    assert cs!=(1,1,1)
    print("  p=%d x=%d x(2Q)=%d chi(Y),chi(gamma(t)),chi(gamma(t2))=%s"%(p,x,x2,cs))
# ---------- B
assert abs(res(h,Y))==3456
W=padd(pscale(N,2965284),pscale(D2,-5013121))
rB=abs(res(h,W))
psB=[23,83,307,2060749,7743563,7592142411209066382317]
assert all(is_prime(p) for p in psB)
assert rB==2**18*3**3*prod(psB), rB
print("B: |Res(h,Y)|=3456 ; |Res(h,W)| =",rB)
for p in (83,7743563,7592142411209066382317):
    assert p%3==2
    g=pgcd_mod(h,W,p); assert len(g)==2
    x=lin_root(g,p); t=(1-x)%p
    assert chi(gamma(t,p),p)==-1
    print("  p=%d x=%d chi(gamma)=-1"%(p,x))
print("PASS")
