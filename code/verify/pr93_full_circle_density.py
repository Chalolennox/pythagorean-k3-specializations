"""Algebraic input checks for notes/full_circle_nodal_transfer_density.md.
Run with Python 3 + SymPy. Not an independent local-root-number engine.
"""
from fractions import Fraction as Q
from math import gcd
from collections import Counter
import sympy as s

def loc(a,p):
    n,d=a.numerator,a.denominator
    e=0
    while n%p==0:
        n//=p
        e+=1
    while d%p==0:
        d//=p
        e-=1
    return e,Q(n,d)

def mod(a,m):
    return a.numerator*pow(a.denominator,-1,m)%m

def chi4(a):
    return 1 if mod(a,4)==1 else -1

S2={(0,1),(1,0),(4,9),(8,1),(9,4),(12,9),(15,0),(15,8)}

def test(t):
    A=(1-t*t)/(1+t*t)
    B=2*t/(1+t*t)
    x=144-6*B/A
    d=x**3+4*A*x-8*B
    e,h=loc(d,2)
    if t.numerator%2 and t.denominator%2:
        k,a=loc(A,2)
        assert e==3*(1-k)
        assert mod(h,8)==mod(-3*B/a,8)
        w=-1 if (mod(A,16),mod(B,16)) in S2 else 1
        assert w==-chi4(B)
        if e%2:
            # Reduced (C_delta,C6,C4)=(4,5,>=6); w2(V)=-1.
            assert k>=2
            C=w*(-1)*chi4(h)
            assert C==chi4(a)
        else:
            C=1
    else:
        j=mod(t if t.numerator%2==0 else 1/t,8)
        C=([1,1,-1,-1] if t.numerator%2==0 else [-1,1,-1,1])[j//2]
    if t.numerator%3==0 or t.denominator%3==0:
        R=1
    else:
        k,a=loc(A,3)
        e,h=loc(d,3)
        if k>=2:
            assert e==3*(1-k)
            R=-1 if e%2 else 1
        elif mod(a,3)==1:
            assert e==0 and mod(h,3)==mod(2*B,3)
            R=1 if mod(B,3)==2 else -1
        else:
            assert mod(A,9)==6 and mod(B,9) in (1,8)
            if e%2:
                assert mod(256*B*h**3,9) in (4,5)
            R=1
    return C,R

cnt=Counter()
for v in range(1,129):
    for u in range(-128,129):
        if gcd(u,v)!=1 or abs(u)==v:
            continue
        cnt[test(Q(u,v))]+=1
assert cnt=={(1,1):8773,(-1,1):7059,(1,-1):2359,(-1,-1):1894}
print(sum(cnt.values()),cnt)

p=767397887
delta=(1-Q(1,2*(p+1)))/(p+1)
t=s.symbols('t')
N=46647*t**8+11663*t**7-92304*t**6-11634*t**5-54*t**4-11640*t**3+92376*t**2+11665*t-46665
roots=s.polys.polytools.intervals(N,eps=Q(1,10**18))
assert len(roots)==2 and all(m==1 for _,m in roots)
print("Certified real-root isolations:",roots)
(alpha_l,alpha_r),_=roots[0]
(beta_l,beta_r),_=roots[1]
assert alpha_r<-1 and 0<beta_l<beta_r<1
# gamma decreases in both arguments, density increases with gamma.
def density(a,b):
    gamma=(2+1/a-b)/4
    return (1-s.Rational(7,108)*(1-2*gamma)*(1-2*delta))/2
lower=density(alpha_r,beta_r)
upper=density(alpha_l,beta_l)
assert lower<upper and upper-lower<s.Rational(1,10**18)
print("Certified density interval:",s.N(lower,22),s.N(upper,22))
