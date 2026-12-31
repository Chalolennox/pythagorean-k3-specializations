"""Known-root complementary quadratic norm extraction, no factor lists in extraction.
Python 3 + SymPy for fixture generation and deterministic primality on <2^64.
No prime scan beyond existing cutoff. Optional research replay; not default CI-wired.
"""
from fractions import Fraction as Q
from math import gcd,isqrt,prod
from time import monotonic

def add(P,Q):
    if P is None:return Q
    if Q is None:return P
    x,y=P;u,v=Q
    if x==u and y==-v:return None
    l=(v-y)/(u-x) if x!=u else (3*x*x-4*x+2)/(2*y)
    z=l*l+2-x-u
    return z,l*(x-z)-y

def input_at(t):
    u,v=t.numerator,t.denominator
    F=u**6-30*u**4*v*v-24*u*u*v**4-v**6
    N=abs(F)
    for p in (2,3,23):
        while N%p==0:N//=p
    return N,F

def params(t,N):
    assert N>1
    T=t.numerator*pow(t.denominator,-1,N)%N
    assert gcd(T,N)==1
    assert (T**6-30*T**4-24*T*T-1)%N==0
    a=(30-T*T+2*pow(T,-1,N))%N
    b=(30-T*T-2*pow(T,-1,N))%N
    assert gcd(a*b,N)==1
    # (a*b)*g'(t^2)^2 = disc(g) at a root.
    assert (a*b*(3*T**4-60*T*T-24)**2-3**9*23)%N==0
    return a,b

def jac(a,n):
    assert n>0 and n%2
    a%=n;z=1
    while a:
        while a%2==0:
            a//=2
            if n%8 in (3,5):z=-z
        a,n=n,a
        if a%4==n%4==3:z=-z
        a%=n
    return z if n==1 else 0

def saturation(N,g):
    C=N
    while (d:=gcd(C,g))>1:C//=d
    return N//C

def square_support(N,a,M):
    # Exact full powers of primes with a witnessed root among 0..M.
    G=1;x2=0
    for x in range(M+1):
        G=(G*(x2-a))%N
        if G==0:return N
        x2=(x2+2*x+1)%N
    return saturation(N,G)

def audit(t,N,M):
    a,b=params(t,N)
    da=square_support(N,a,M);db=square_support(N,b,M)
    rem=N//(da//gcd(da,db)*db)
    sa=jac(a,N//db);sb=jac(b,N//da)
    assert sa in (-1,1) and sb in (-1,1)
    return da,db,rem,sa,sb,jac(a,rem),jac(b,rem)

def exact_small(t,N):
    if N==1:return 1,1
    da,db,R,sa,sb,ra,rb=audit(t,N,(N-1)//2)
    assert sa==sb==ra==rb
    return R,ra

def fixture_replay():
    from sympy import primerange
    roots={p:next((t for t in range(1,p) if (t**6-30*t**4-24*t*t-1)%p==0),0) for p in primerange(5,1001) if p!=23}
    roots={p:t for p,t in roots.items() if t}
    # Reference factorizations only for TEST FIXTURES, never the extractor.
    X=30000;fixtures={1:()}
    for p,t in roots.items():
        for m,fac in list(fixtures.items()):
            q=p;e=1
            while m*q<=X:
                fixtures[m*q]=fac+((p,e),);q*=p;e+=1
    count=0;nontrivial=0;powers=0
    for N,fac in sorted(fixtures.items()):
        if N==1:continue
        t=0;m=1;N2=1
        for p,e in fac:
            h=roots[p];q=p
            for j in range(1,e):
                f=h**6-30*h**4-24*h*h-1
                der=6*h**5-120*h**3-48*h
                h+=q*(-(f//q)*pow(der,-1,p)%p);q*=p
            t+=m*((h-t)*pow(m,-1,q)%q);m*=q
            a,b=params(Q(h),q)
            if jac(a,p)==jac(b,p)==-1:N2*=q
        assert m==N
        C,sign=exact_small(Q(t),N)
        a,b=params(Q(t),N)
        assert C==N2 and sign==jac(a,N2)==jac(b,N2)
        assert jac(a*b,N)==jac(69,N)
        count+=1;nontrivial+=C>1;powers+=any(e>1 for p,e in fac)
    print('fixture replay',count,'nontrivial P2 parts',nontrivial,'with repeated factors',powers,'PASS')
    p=149;t=roots[p];q=p
    for e in range(1,4):
        if e>1:
            f=t**6-30*t**4-24*t*t-1;der=6*t**5-120*t**3-48*t
            t+=q*(-(f//q)*pow(der,-1,p)%p);q*=p
        a,b=params(Q(t),q);assert jac(a,p)==jac(b,p)==-1
        da,db,C,sa,sb,ra,rb=audit(Q(t),q,(p-1)//2)
        assert (da,db,C,sa,sb)==(1,1,q,(-1)**e,(-1)**e)
        print('power fixture',q,'extracted',C,'sign',sa)

if __name__=='__main__':
    fixture_replay()
    from sympy import isprime
    from collections import Counter
    start=monotonic();P=(Q(1),Q(1));R=None;ts={}
    for n in range(1,13):R=add(R,P);ts[n]=1-R[0]
    for n in range(2,13):
        t=ts[n];N,F=input_at(t)
        # No supplied factors to the algorithm. Integer computed from orbit.
        M=min(999983,(N-1)//2)
        d1,d2,C,sa,sb,ra,rb=audit(t,N,M)
        cert='full sweep' if M>=(N-1)//2 else 'not certified'
        if C<(2*M+3)**2 and sa==sb:cert='one-large-prime criterion'
        sign=None
        if cert!='not certified':sign=sa
        if C==1:cert='empty residual';sign=1
        elif C<2**64 and isprime(C):
            cert='prime residual (deterministic <2^64)'
            sign= -1 if ra==rb==-1 else 1
        print(n,'digits',len(str(N)),'M',M,'square supports',d1,d2,'residual',C,'one-side signs',sa,sb,'residual chars',ra,rb,'status',cert,'certified sign',sign,flush=True)
    print('seconds',monotonic()-start)
