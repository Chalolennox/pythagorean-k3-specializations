"""Exact algebraic replay for notes/full_circle_zero_twist_balance.md.
Python 3 + SymPy, not independent root-number engine evaluation.
"""
from fractions import Fraction as Q
from math import gcd
import sympy as s
from collections import Counter
t=s.symbols('t');a=1-t*t;b=1+t*t;A=a/b;B=2*t/b
D=t**6-30*t**4-24*t*t-1
x=-6*B/A;d=64*t*D/(b*a**3)
assert s.cancel(x**3+4*A*x-8*B-d)==0
assert s.cancel(2*t*a*d-128*t*t*D/(b*a*a))==0
assert s.cancel(d.subs(t,-t)+d)==0
assert all(s.cancel(f.subs(t,-t)-f)==0 for f in [4*A*d*d,-8*B*d**3,d*x,d*d])
assert s.discriminant(D,t)==2**6*3**18*23**2
assert s.Poly(D,t).is_irreducible

def loc(q,p):
    q=Q(q);a,b=q.numerator,q.denominator;e=0
    assert a
    while a%p==0:a//=p;e+=1
    while b%p==0:b//=p;e-=1
    return e,Q(a,b)
def mod(q,m):return q.numerator*pow(q.denominator,-1,m)%m
def leg(q,p):
    z=pow(mod(q,p),(p-1)//2,p);assert z in (1,p-1);return 1 if z==1 else -1
def chi4(q):return 1 if mod(q,4)==1 else -1
cnt=Counter()
for v in range(1,65):
    for u in range(-64,65):
        if gcd(u,v)!=1 or u==0 or abs(u)==v:continue
        T=Q(u,v);aa=1-T*T;bb=1+T*T;AA=aa/bb;BB=2*T/bb;xx=-6*BB/AA;dd=xx**3+4*AA*xx-8*BB
        F=u**6-30*u**4*v*v-24*u*u*v**4-v**6;h=u*u+v*v;c=h//gcd(h,2)
        assert dd==64*T*F/(v**6*bb*aa**3)
        assert chi4(loc(-dd,2)[1])==-chi4(loc(dd,2)[1])
        assert loc(-dd,3)[0]==loc(dd,3)[0]
        chat=Q(h,v*v) if v%2 else Q(h,u*u)
        if u%2 and v%2:chat/=2
        assert mod(chat,8)==c%8
        hyp=1
        for p,e in s.factorint(h).items():
            if p>=5:
                assert p%4==1 and F%p and loc(dd,p)[0]==-e
                hyp*=int(s.legendre_symbol(2,p))**e
                cnt['hypotenuse prime incidences']+=1
        assert hyp==int(s.jacobi_symbol(2,c))
        for p,e in s.factorint(abs(F)).items():
            if p<5:continue
            assert gcd(p,u*v*h*(v*v-u*u))==1
            ed,du=loc(dd,p);assert ed==e
            if e%2==0:
                assert -leg(2*T*aa,p)*leg(du,p)==-leg(Q(2*h*(F//p**e)),p)
                cnt['even discriminant prime incidences']+=1
            else:cnt['odd discriminant prime incidences']+=1
        cnt['parameters']+=1
print('symbolic checks PASS')
for k in sorted(cnt):print(k,cnt[k])
T=Q(3,4);AA=(1-T*T)/(1+T*T);BB=2*T/(1+T*T);xx=-6*BB/AA;dd=xx**3+4*AA*xx-8*BB
q=1225; a4=4*AA*dd**2*q**4; a6=-8*BB*dd**3*q**6;P=(dd*xx*q*q,dd**2*q**3)
assert a4.denominator==a6.denominator==1 and all(z.denominator==1 for z in P)
assert P[1]**2==P[0]**3+a4*P[0]+a6
def add(P,R):
    x,y=P;u,v=R;m=(3*x*x+a4)/(2*y) if P==R else (v-y)/(u-x);z=m*m-x-u;return z,m*(x-z)-y
P3=add(add(P,P),P);assert P3[0].denominator==2583982741436788903201
print('nontorsion seed: denominator x(3P) =',P3[0].denominator)
