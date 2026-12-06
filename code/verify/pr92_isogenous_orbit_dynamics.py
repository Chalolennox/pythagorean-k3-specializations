#!/usr/bin/env python3
"""AI-authored (ChatGPT), 2026-12-05; no human review.
Exact neighbour-product and alternating-square-class checks.
Python 3 + SymPy. Run: python code/verify/pr92_isogenous_orbit_dynamics.py --n 40 --trial-bound 10000
Original source replayed in 5.2 s, identical stdout; header-only edits here.
Optional --factor-limit 2000 adds bounded SymPy factorint to residuals.
Large primes accepted by SymPy isprime are probable primes, not certificates.
Unresolved composite residuals never get assigned a global root number.
"""
import argparse
from fractions import Fraction as Q
from math import gcd, isqrt, prod
import sympy as S

ap=argparse.ArgumentParser(description=__doc__)
ap.add_argument('--n',type=int,default=20)
ap.add_argument('--trial-bound',type=int,default=10000)
ap.add_argument('--factor-limit',type=int,default=0)
ap.add_argument("--no-archived",action="store_true",help="Disable archived known factor hints")
args=ap.parse_args()
assert args.n>=3 and args.trial_bound>=5

t,z,u=S.symbols('t z u')
D=t**6-30*t**4-24*t**2-1
H=S.Poly(S.cancel((2*z)**6*D.subs(t,(1-z*z)/(2*z))),z)
# The two neighbours satisfy Psi(t,u)=0. Its leading coefficient is t².
Psi=t*t*u*u+(4-2*t)*u+4*t-3
G=S.Poly(S.resultant(Psi,D.subs(t,u),u),t)
K=S.Poly(S.cancel((2*z)**12*G.as_expr().subs(t,(1-z*z)/(2*z))),z)
print('H =',H.as_expr())
print('G =',G.as_expr())
for name,F in [('H',H),('H(u²)',S.Poly(H.as_expr().subs(z,u*u),u)),('H(2u²)',S.Poly(H.as_expr().subs(z,2*u*u),u)),('G',G),('K',K)]:
    factors=F.factor_list()[1]
    print(name,'factor degrees and exponents',[(f.degree(),e) for f,e in factors])
    assert len(factors)==1 and factors[0][1]==1
assert S.gcd(G,S.Poly(D,t)).degree()==0
assert S.gcd(G,S.Poly((1-t)*(1+t*t),t)).degree()==0
assert S.gcd(G,G.diff()).degree()==0
print('Resultant and squarefree checks PASS',flush=True)

def add(A,B,a,b):
    if A is None:return B
    if B is None:return A
    x,y=A;w,v=B
    if x==w and y==-v:return None
    m=(3*x*x+2*a*x+b)/(2*y) if x==w else (v-y)/(w-x)
    q=m*m-a-x-w
    return q,m*(x-q)-y

def hom(F,q):
    a,b=q.numerator,q.denominator
    cs=[int(c) for c in F.all_coeffs()]
    v=cs[0];d=1
    for c in cs[1:]:
        d*=b;v=v*a+c*d
    return v

def ev(F,q):return Q(hom(F,q),q.denominator**F.degree())
def square(q):return q>=0 and isqrt(q.numerator)**2==q.numerator and isqrt(q.denominator)**2==q.denominator

P=(Q(1),Q(1));R=(Q(2),Q(4));A=B=None
zs=[None];ts=[None];Fs=[None]
Dpoly=S.Poly(D,t)
for n in range(1,args.n+1):
    A=add(A,P,-2,2);B=add(B,R,4,-4)
    X,Y=B
    assert (Y*Y/(4*X*X),Y*(X*X+4)/(8*X*X))==A
    q=X/2;v=1-A[0]
    assert v==(1-q*q)/(2*q)
    assert square(q if n%2 else q/2)
    assert ev(H,q)==(2*q)**6*ev(Dpoly,v)
    zs.append(q);ts.append(v);Fs.append(hom(Dpoly,v))
for n in range(2,args.n):
    q=zs[n];v=ts[n]
    assert zs[n-1]*zs[n+1]==((q+1)/(q-1))**2
    assert zs[n-1]+zs[n+1]==2*(q*q+4*q-1)/(q-1)**2
    assert ts[n-1].denominator*ts[n+1].denominator==v.numerator**2
    assert Fs[n-1]*Fs[n+1]==hom(G,v)
    assert ev(H,zs[n-1])*ev(H,zs[n+1])==2**12*ev(K,q)/(q-1)**24
print('Exact orbit/isogeny/square-class checks:',args.n)
print('Exact neighbour identities:',args.n-2,'PASS',flush=True)

primes=list(map(int,S.primerange(5,args.trial_bound+1)))
# Exact divisibility and primality are rechecked before use. Hints from
# canonical paper F.31/F.38 and PR92 archived rational-witness output.
ARCHIVED={4:[4372373],5:[2851,12281],6:[631,6907,69736487,42860533277935211047396357],7:[2479847,6272027,346414885467478394713,1504836637469463028067],8:[23,541,55102940955616303821050453,1962865819290420917439766320759157138315321],9:[599,27269502419,505725298418800171,941088050120417071,949422469729513196700385704989772978754361],12:[83,18397,3022285517285783321]}
def factor_bounded(N,n):
    f={};r=N
    for p in ([] if args.no_archived else ARCHIVED.get(n,[])):
        assert S.isprime(p) and r%p==0
        e=0
        while r%p==0:r//=p;e+=1
        f[p]=e
    for p in primes:
        if p*p>r:break
        if r%p==0:
            e=0
            while r%p==0:r//=p;e+=1
            f[p]=e
    if r>1 and args.factor_limit and not S.isprime(r):
        # Keep composite factors in an explicitly unresolved residual.
        extra=S.factorint(r,limit=args.factor_limit);r=1
        for p,e in extra.items():
            p,e=int(p),int(e)
            if S.isprime(p):f[p]=f.get(p,0)+e
            else:r*=p**e
    if r>1 and S.isprime(r):f[r]=f.get(r,0)+1;r=1
    assert prod(p**e for p,e in f.items())*r==N
    return f,r

def eps(n):return 1 if n%6 in (0,1,5) else -1
stats={};print('n branch digits eligible-known unresolved-digits W corrected-lambda status Hminus-tail-eligible-parity tail-Jacobi',flush=True)
for n in range(1,args.n+1):
    a,b=ts[n].numerator,ts[n].denominator;N=abs(Fs[n]);g=2*a*b*(b*b-a*a)
    assert gcd(N,6)==1
    j=int(S.jacobi_symbol(g,N)) if N>1 else 1
    assert j==eps(n)
    f,r=factor_bounded(N,n);eligible=set();c=0
    for p,e in f.items():
        chi=int(S.legendre_symbol(g,p));assert chi in (-1,1)
        q=zs[n];zz=q.numerator*pow(q.denominator,-1,p)%p
        assert chi==int(S.legendre_symbol((-3 if n%2 else -6)*(1-zz*zz),p))
        if chi==1:eligible.add(p);c+=e%2==0
    W=None if r>1 else (-1)**len(eligible)
    lam=None if r>1 else (-1)**sum(f.values())
    cor=None if r>1 else lam*(-1)**c
    if W is not None:assert W==eps(n)*cor
    qual='?' if W is None else ('PRP' if any(p>=2**64 for p in f) else 'exact')
    stats[n]=(W,c,lam,f,eligible,r)
    tailj=int(S.jacobi_symbol(g,r)) if r>1 else 1
    knownj=prod(int(S.legendre_symbol(g,p))**e for p,e in f.items())
    assert knownj*tailj==j
    need=(1-len(eligible))%2
    print(n,'odd' if n%2 else 'even',len(str(N)),len(eligible),len(str(r)) if r>1 else 0,W,cor,qual,need,tailj,flush=True)
print('n centre | W(n-1)W(n+1) | corrected lambda of |G_h| | H^- required')
for n in range(2,args.n):
    L,cL,lL,fL,eL,rL=stats[n-1];R,cR,lR,fR,eR,rR=stats[n+1]
    assert not(eL&eR) # F.57(f), original branch; also tests known support if unresolved
    actual=None if L is None or R is None else L*R
    corr=None if lL is None or lR is None else lL*lR*(-1)**(cL+cR)
    target=1 if n%3==0 else -1
    if actual is not None:assert corr==target*actual
    print(n,actual,corr,target,flush=True)
print('PASS. Unknown entries are not evidence for or against eventual W=-1.')
