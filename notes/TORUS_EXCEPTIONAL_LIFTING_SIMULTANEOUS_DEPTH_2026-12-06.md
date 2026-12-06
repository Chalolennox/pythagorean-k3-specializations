# Exceptional lifting: exact depth law and exhaustive scan through 100000 (2026-12-06)

AI-authored deduction and executed finite scan, independent review pending. Continues TORUS_REGULAR_SQUARE_DIVISOR_TAIL. Original nP branch. No proof of full torus parity variation or Problem H.

## Exact depth law

For p>=5, p!=23, put r=ord(P mod p), s=v_p(formal parameter([r]P)), finite since P nontorsion. For a sextic hit h mod r, the affine t-coordinate and D have unit derivatives on the hit disk (the ordinate is nonzero, D separable). Thus the map k -> D(t_(h+kr)) is a p-adic analytic bijection from Z_p onto D(t_h)+p^s Z_p, with differences having valuation s+v_p(k-k'). This follows from the formal logarithm, whose multiplication coordinate for [r]P has exact valuation s, and the etale coordinate at the target. If e0=v_p(D(t_h))<s then the valuation is identically e0. If e0>=s there is a unique k_* in Z_p and the exact valuation is s+v_p(k-k_*). In the latter case, conditional on the hit disk, the probability of positive even valuation is p/(p+1) if s even, 1/(p+1) if s odd, by the geometric distribution of v_p(k-k_*). In the former case it is 1 or 0 according to parity of e0. The torus character is constant on the hit disk. Thus even some nonregular primes have a regular-size density bound (if s odd and no fixed even e0<s), whereas a potentially dangerous disk has fixed positive even valuation below s or s even and e0>=s. This latter terminology concerns density, not the exact contribution at a given index. In particular an exceptional p (s>=2) with no sextic hit modulo p, or with e0=1 on all negative-character hit disks, cannot contribute to the even-valuation correction.

For a simultaneous square hit and exceptional lifting, let A be the unique p-adic lift of the sextic target with ordinate agreeing with hP, using Hensel at the simple root. Then A=hP mod p² and [r]A=O mod p² since [r]P=O there. If p does not divide r, the converse holds for any accessible target with [r]A=O mod p²: both A and hP lift the same reduction and are r-torsion mod p²; their difference lies in the formal kernel of order p, on which [r] is invertible. Thus the exceptional square-hit condition (away from p|r) is equivalent to simultaneous depth-two divisibility for the rational marked point and the fixed algebraic target. If p|r only necessity is claimed. This is a stricter condition than the exceptional lifting of P alone; no finiteness of simultaneous exceptions is proved.

## Executed scan

For all 9589 primes 5<=p<=100000 excluding 23, use the integral change X=9z-6,Y=27v giving Y²=X³+54X+540, P=(3,27). Find r by baby-step giant-step up to Hasse bound and strip prime divisors of an annihilator; exact modular Jacobian multiplication modulo p² detects formal depth at least two. Exactly two exceptional primes: p=29,r=12; p=797,r=136. Full finite orbit walk at each finds zero sextic hits. Independent exact Fraction doubling/addition on original J verifies v_p(denominator x(rP))=4 and v_p(denominator y(rP))=6 for each, i.e. s=2 exactly. Hence no exceptional prime in the scanned range contributes, regardless of n. No claim outside this finite range.

The executed scan is reproduced below (Python 3 + SymPy). The final assert verifies the observed outcome at the default bound, not an assumption in the search.

~~~python
from math import isqrt
from sympy import primerange,factorint
import sys
B=int(sys.argv[1]) if len(sys.argv)>1 else 100000
P=(3,27)
def add(Q,R,p):
    if Q is None:return R
    if R is None:return Q
    x,y=Q;u,v=R
    if x==u and (y+v)%p==0:return None
    m=((3*x*x+54)*pow(2*y,-1,p) if x==u else (v-y)*pow(u-x,-1,p))%p
    z=(m*m-x-u)%p
    return z,(m*(x-z)-y)%p
def mul(n,Q,p):
    R=None
    while n:
        if n&1:R=add(R,Q,p)
        Q=add(Q,Q,p);n//=2
    return R
def order(p):
    m=isqrt(p+1+2*isqrt(p)+2)+1
    Q=None;d={}
    for j in range(m):
        if Q in d:return j
        d[Q]=j;Q=add(Q,P,p)
    R=Q
    for i in range(1,m+2):
        if R in d:
            r=i*m-d[R]
            for l in factorint(r):
                while r%l==0 and mul(r//l,P,p) is None:r//=l
            assert mul(r,P,p) is None
            return r
        R=add(R,Q,p)
    raise AssertionError(p)
def jd(Q,M):
    X,Y,Z=Q;a=X*X%M;b=Y*Y%M;c=b*b%M
    d=2*((X+b)**2-a-c)%M;e=(3*a+54*Z**4)%M;f=e*e%M
    return (f-2*d)%M,(e*(3*d-f)-8*c)%M,2*Y*Z%M
def ja(Q,R,M):
    X,Y,Z=Q;u,v,w=R
    if Z%M==0:return R
    if w%M==0:return Q
    z2=Z*Z%M;w2=w*w%M;U=X*w2%M;V=u*z2%M
    S=Y*w*w2%M;T=v*Z*z2%M
    h=(V-U)%M;rr=(T-S)%M
    if h==0:
        if rr==0:return jd(Q,M)
        return 1,1,0
    hh=h*h%M;hhh=h*hh%M;k=U*hh%M;xx=(rr*rr-hhh-2*k)%M
    return xx,(rr*(k-xx)-S*hhh)%M,h*Z*w%M
def jm(n,p):
    M=p*p;Q=(1,1,0)
    # all nonzero scalar prefixes before final r are strictly below exact order r;
    # hence they are affine mod p. Only the last operation can land in the kernel.
    for digit in bin(n)[2:]:
        Q=jd(Q,M)
        if digit=='1':Q=ja(Q,(3,27,1),M)
    assert Q[2]%p==0 and Q[0]%p!=0,(p,n,Q)
    return Q
count=0;ex=[]
for p in primerange(5,B+1):
    if p==23:continue
    r=order(p);Q=jm(r,p);count+=1
    if Q[2]%(p*p)==0:
        ex.append((p,r));hits=[];R=None
        for h in range(1,r):
            R=add(R,P,p);x=R[0];t=(3-x)*pow(9,-1,p)%p
            if (t**6-30*t**4-24*t*t-1)%p==0:
                hits.append((h,t,pow(-2*t%p,(p-1)//2,p)))
        print('EXCEPTION',p,r,'hits',hits,flush=True)
print('TOTAL',count,'EXCEPTIONS',ex)
~~~

Actual output:
~~~
EXCEPTION 29 12 hits []
EXCEPTION 797 136 hits []
TOTAL 9589 EXCEPTIONS [(29, 12), (797, 136)]
~~~

The remaining exceptional-prime estimate needs control of simultaneous depth-two hits (or the finer dangerous disks), not all primes with degenerate P lifting. No uniform estimate of their occurrence at larger primes is known from this computation. Regular-size exceptional disks can use the previous summable density estimate with a modified constant (at most 12/(r(p+1))); the remaining dangerous disks have only the trivial 12/r bound. Even a finite set of dangerous primes would not prevent the earlier 599 translation argument at sufficiently large primary depth, provided it is included in the Haar product; the very-large-prime tail would remain. Main and PR83 unchanged.
