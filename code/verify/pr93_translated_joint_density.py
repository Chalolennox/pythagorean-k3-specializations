"""Replay translated orbit joint-density certificates.
Python 3 + SymPy + mpmath. Local root-number tables are inputs, not independently tested here.
"""
from fractions import Fraction as Q
import sympy as s
import mpmath as mp
from pr93_original_orbit_density import p, r, ell, M, mul

def affine(R):
    X,Y,Z=R
    if Z%p==0:
        return None
    return ((X*pow(Z,-2,p)+2*pow(3,-1,p))%p,Y*pow(Z,-3,p)%p)

assert affine(mul(r//2))==(0,0)
old={ell,r-ell}
new={(ell-r//2)%r,(-ell-r//2)%r}
assert new=={36913108,11052380} and not old&new
assert all(n%2==0 and n%3!=0 for n in old|new)
assert r%3==0 and r%9!=0
for n in new:
    z,y=affine(mul(n))
    assert z==766953808 and y!=0
    assert (2*pow(z,-1,p))%p==47990125
print("exceptional cosets: PASS")

def plus(P,R):
    x,y=P;u,v=R
    m=(v-y)/(u-x) if x!=u else (3*x*x-4*x+2)/(2*y)
    w=m*m+2-x-u
    return w,m*(x-w)-y
P=(Q(1),Q(1))
P2=plus(P,P);P3=plus(P2,P);P4=plus(P3,P)
assert P2==(Q(1,4),Q(-5,8))
assert P3==(Q(49,9),Q(-287,27))
assert P4==(Q(961,400),Q(21359,8000))
print("formal depths at 2 and 3: PASS")

z=s.symbols('z')
H=(1-z)**6-30*(1-z)**4-24*(1-z)**2-1
G=(z-2)**6-30*(z-2)**4*z**2-24*(z-2)**2*z**4-z**6
assert abs(s.resultant(H,G,z))==2**17*7*103*519521**2
print("disjoint moving multiplicative fibers: PASS")

t=s.symbols('t')
N=46647*t**8+11663*t**7-92304*t**6-11634*t**5-54*t**4-11640*t**3+92376*t**2+11665*t-46665
roots=s.polys.polytools.intervals(N,eps=s.Rational(1,10**35))
assert len(roots)==2
(al,ar),_ = roots[0]
(bl,br),_ = roots[1]
assert -s.Rational(1043,1000)<al<ar<-s.Rational(1041,1000)
assert s.Rational(958,1000)<bl<br<s.Rational(960,1000)
assert 1-bl<2/(1-al) and 1-ar<2/(1-bl) # disjoint negative arcs
mp.mp.dps=40
alpha=mp.mpf(str(s.N((al+ar)/2,40)))
beta=mp.mpf(str(s.N((bl+br)/2,40)))
f=lambda u:2/mp.sqrt(u**4-2*u*u+2)
g=(mp.quad(f,[mp.sqrt(2),mp.sqrt(1-alpha)])+mp.quad(f,[0,mp.sqrt(1-beta)]))/mp.quad(f,[0,1,mp.inf])
delta=mp.mpf(2)/r*(1-mp.mpf(1)/(2*(p+1)))
a=2*delta*(1-2*g);b=-delta*(1-2*g);c=2*delta*(1-4*g)
print("numerical g =",g)
print("opposite marginals",(1-a)/2,(1-b)/2)
for x in [1,-1]:
    for y in [1,-1]:
        print(x,y,(1+x*a+y*b+x*y*c)/4)
