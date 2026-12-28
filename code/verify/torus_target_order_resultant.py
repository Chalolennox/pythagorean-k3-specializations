"""Exact target-order resultant certificate; no rational-prime ceiling."""
import sympy as S
from functools import lru_cache
from math import isqrt

x=S.symbols('x')
D=S.Poly((1-x)**6-30*(1-x)**4-24*(1-x)**2-1,x,domain=S.ZZ)
H=S.Poly(4*x*(x*x-2*x+2),x,domain=S.ZZ)%D
H2=H*H%D

@lru_cache(None)
def f(n):
    if n==0: return S.Poly(0,x,domain=S.ZZ)
    if n in (1,2): return S.Poly(1,x,domain=S.ZZ)
    if n==3: return S.Poly(3*x**4-8*x**3+12*x*x-4,x,domain=S.ZZ)%D
    if n==4: return S.Poly(2*x**6-8*x**5+20*x**4-40*x*x+32*x-16,x,domain=S.ZZ)%D
    m=n//2
    if n%2:
        a=f(m+2)*f(m)**3
        b=f(m-1)*f(m+1)**3
        return ((H2*a-b) if m%2==0 else (a-H2*b))%D
    return (f(m)*(f(m+2)*f(m-1)**2-f(m-2)*f(m+1)**2))%D

def outside_bad(n):
    a=abs(int(D.resultant(f(n))))
    assert a
    for p in (2,3,23):
        while a%p==0:a//=p
    return a

def trial_prime(p):
    p=int(p)
    if p<2:return False
    if p%2==0:return p==2
    return all(p%d for d in range(3,isqrt(p)+1,2))

for n in range(2,7):
    a=outside_bad(n)
    fs=S.factorint(a,limit=100000)
    assert S.prod(p**e for p,e in fs.items())==a
    assert all(e==1 and trial_prime(p) for p,e in fs.items())
    print('CERTIFIED',n,a,fs,flush=True)

# Diagnostic only: incomplete factorization at order 9 is not a global certificate.
for p in (19,229):
    roots=[]
    for a in range(p):
        if D.eval(a)%p:continue
        assert D.diff().eval(a)%p
        b=(a-p*((int(D.eval(a))//p)*pow(int(D.diff().eval(a))%p,-1,p)%p))%(p*p)
        if f(9).eval(a)%p==0:
            y2=a*(a*a-2*a+2)%p
            roots.append((a,b,int(f(9).eval(b)%(p*p)),pow(y2,(p-1)//2,p)))
    print('ORDER_9_DIAGNOSTIC',p,roots)
