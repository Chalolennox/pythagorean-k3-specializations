#!/usr/bin/env python3
"""Written by Claude (a language model), independent of the PR author's scripts. No human has checked it.
PR #92 (head f6327a44). Stdlib only, exact integer arithmetic, runtime ~1 s.
Checks (599-adic facts used in notes/PRESCRIBED_VALUATIONS_RESIDUAL_PARITY_2026-12-05.md, section 1-2):
 on J: y^2=x^3-2x^2+2x, P=(1,1), t_n=1-x(nP), D(t)=t^6-30t^4-24t^2-1:
 (a) order of P mod 599 is 306; chi_599=(2t(1-t^2)/599)=-1 at n=9 and D(t_9)=0 mod 599;
 (b) D(t_n) mod 599^2 for n=9,315,40707,77207481 (expected 9*599, 90*599, 0, 0); D'(t)=157 mod 599;
 (c) v_599(D(t_n)) = 1,1,2 for n=9,315,40707 to 80 599-adic digits of working precision.
NOT reached: n=77207481 and the higher claimed lifts (e=3..7): the ladder passes through points reducing to O mod 599, which my affine arithmetic cannot handle.
Does NOT check: the formal-group proof, the cutoff scan to 10^6, the Jacobi law, the root-number formula, or any claim about Problem H.
Method: p-adic elliptic-curve arithmetic mod p^K (K=80) with valuation-tracked division, so no rational heights are needed."""
p=599;K=80;M=p**K;prec=K
def v(a):
    a%=M
    if a==0:return K
    e=0
    while a%p==0:a//=p;e+=1
    return e
def div(a,b):
    global prec
    a%=p**prec;b%=p**prec
    s=0
    while b%p**(s+1)==0:s+=1
    assert s<prec-2 and a%p**s==0,(s,)
    prec-=s;m=p**prec
    return (a//p**s)*pow(b//p**s,-1,m)%m
loss=0
def add(A,B):
    global loss
    if A is None:return B
    if B is None:return A
    x1,y1=A;x2,y2=B
    if (x1-x2)%p**prec==0:
        if (y1+y2)%p**prec==0:return None
        n=3*x1*x1-4*x1+2;d=2*y1
    else:n=y2-y1;d=x2-x1
    a=div(n,d);m=p**prec;x3=(a*a+2-x1-x2)%m;return x3,(a*(x1-x3)-y1)%m
def mul(n,P=(1,1)):
    R=None
    for b in bin(n)[2:]:
        R=add(R,R)
        if b=='1':R=add(R,P)
    return R
D=lambda t:(t**6-30*t**4-24*t*t-1)
# order of P mod p
Pp=(1,1);R=Pp;k=1
def addp(A,B):
    if A is None:return B
    if B is None:return A
    x1,y1=A;x2,y2=B
    if x1==x2:
        if (y1+y2)%p==0:return None
        a=(3*x1*x1-4*x1+2)*pow(2*y1,-1,p)%p
    else:a=(y2-y1)*pow(x2-x1,-1,p)%p
    x3=(a*a+2-x1-x2)%p;return x3,(a*(x1-x3)-y1)%p
while R is not None:R=addp(R,Pp);k+=1
print("order of P mod 599:",k);assert k==306
global_loss=0
for n in (9,315,40707):
    prec=K;Q=mul(n);t=(1-Q[0])%p**prec;tp=prec
    d=D(t)%p**tp;e=0
    while e<tp and d%p**(e+1)==0:e+=1
    print("n=%d  v599(D(t_n))=%s  (trusted 599-adic digits: %d of %d)"%(n,e if e<tp else ">=%d"%tp,tp,K));assert e<tp-1
    if n==9:
        m=p**2;t=t%m
        assert pow(2*t*(1-t*t)%p,(p-1)//2,p)==p-1;print("  chi_599(n=9) = -1 ; t mod 599^2 =",t%p**2)
    if True:
        m2=p*p;print("  mod p^2: t=%d D=%d  D/p=%s  D'(t) mod p=%d"%(t%m2,D(t%m2)%m2,(D(t%m2)%m2)//p if D(t%m2)%m2%p==0 else None,(6*t**5-120*t**3-48*t)%p))
