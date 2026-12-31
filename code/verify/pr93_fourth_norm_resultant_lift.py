"""Exact resultant lift and finite rational replay."""
from fractions import Fraction as F
import sympy as s
t,w=s.symbols('t w')
N=46647*t**8+11663*t**7-92304*t**6-11634*t**5-54*t**4-11640*t**3+92376*t**2+11665*t-46665
Q=t*t*w*w+(4-2*t)*w+4*t-3
R=s.Poly(s.resultant(Q,N.subs(t,w),w),t)
assert R.degree()==16 and R.is_irreducible and s.gcd(R,R.diff()).degree()==0
assert s.Poly(N,t).is_irreducible
assert s.resultant(Q,w+1,w)==t*t+6*t-7
nc=s.Poly(N,t).all_coeffs();rc=R.all_coeffs()
def ev(c,t):
    z=F(0)
    for a in c:z=z*t+int(a)
    return z
P=(F(1),F(1))
def add(Q):
    if Q is None:return P
    x,y=Q
    if x==1 and y==-1:return None
    m=(3*x*x-4*x+2)/(2*y) if Q==P else (y-1)/(x-1)
    z=m*m+1-x
    return z,m*(1-z)-1
T=[];q=None
for n in range(1,11):
    q=add(q);T.append(1-q[0])
for n in range(2,10):
    a,b,c=T[n-2:n+1]
    assert (1+a)*(1+c)==(b-1)*(b+7)/b**2
    assert ev(nc,a)*ev(nc,c)*b**16==ev(rc,b)
    f=(1+a)*ev(nc,a)*(1+c)*ev(nc,c)
    g=(b+7)*ev(rc,b)
    def parity(x,p):
        v=0
        for z in (abs(x.numerator),x.denominator):
            while z%p==0:z//=p;v^=1
        return v
    assert all(parity(f,p)==parity(g,p) for p in s.primerange(3,1000) if p%4==3)
print('8 exact rational replays and 696 local parity comparisons PASS')
print('R irreducible',R.is_irreducible, 'N irreducible',s.Poly(N,t).is_irreducible)
print('R coefficients',rc)
print('R real roots',s.polys.polytools.intervals(R,eps=s.Rational(1,10**5)))
