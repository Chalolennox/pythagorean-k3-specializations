#!/usr/bin/env python3
"""Exact local arithmetic for the bridge D4 embedding obstruction and twist.
Requires SymPy. No orbit archive or factoring of orbit values needed.
The number-field projection and embedding arguments are in the companion note.
"""
from itertools import product
from sympy import symbols, resultant, rem, expand, legendre_symbol, Rational, Poly

t,z=symbols('t z')
D=t**6-30*t**4-24*t**2-1
B=t*(-t**3+30*t+2)
def g(s): return s**3-30*s**2-24*s-1
assert resultant(D,B,t)==3**9*23
assert rem(B*B.subs(t,-t)*(3*t**4-60*t**2-24)**2-69*3**8*t**4,D,t)==0
assert expand(g(3*z-2)/27)==z**3-12*z**2+12*z-3
assert all(int(c)%23==0 for c in Poly(g(t)-(t-2)*(t+9)**2,t).all_coeffs())
assert g(-1)<0<g(Rational(-1,2)) and g(0)<0<g(31)
print('PASS resultant, relative norm identity, cubic real roots and local cubic polynomial')

def L(u,p): return int(legendre_symbol(u%p,p))
def hilbert(p,m,u,n,v):
    assert u%p and v%p
    return (-1)**(m*n*((p-1)//2))*L(u,p)**n*L(v,p)**m
# At the two simple 23-adic roots, beta is respectively 20 and 23*7.
assert int(D.subs(t,5))%23==0 and int(B.subs(t,5))%23==20
assert int(D.diff(t).subs(t,5))%23==14
assert int(D.subs(t,409))%529==0 and int(B.subs(t,409))%529==7*23
assert int(D.diff(t).subs(t,409))%23==9 and L(-9,23)==-1
rows=[('real',1,1,-1)]
for label,n,v in [('23:+5',0,20),('23:-5',1,7)]:
    rows.append((label,hilbert(23,1,3,n,v),hilbert(23,1,3,0,-1),hilbert(23,n,v,0,-1)))
assert rows==[('real',1,1,-1),('23:+5',-1,-1,1),('23:-5',1,-1,-1)]
for row in rows: print('original obstruction row',*row)
for a,b in product(range(2),repeat=2):
    bad=[name for name,c,x,y in rows if c*x**a*y**b==-1]
    assert bad
    print('excluded central extension coefficients',a,b,'at',','.join(bad))
# Twisted pair (-69,-2 beta) at simple 23-adic roots.
for label,n,v in [('23:+5',0,20),('23:-5',1,7)]:
    assert hilbert(23,1,-3,n,-2*v)==1
    print('twist PASS',label)
assert L((-3)*(-14),23)==-1 # independent square classes at -5
# At 3, use local norm to Q3: beta norm plus unit 1, minus v=9 unit 2.
# Multiplication by (-2)^3 leaves both normalized units unchanged mod 3.
assert hilbert(3,1,-23,0,1)==1
assert hilbert(3,1,-23,9,2)==1
print('twist PASS 3:+1 and 3:-1 (local norm inputs)')
# At dyadic and remaining 23 places K/k is nonsplit; relative norm
# has square class 69, so (-69,69)=1 by the universal norm identity.
# Dyadic nonsplitting: g(s)=0 gives s^3 = 1+2*s^2 mod 4;
# a square s in either unramified local cubic factor would give s^3=1 mod 4.
print('PASS exact local checks; dyadic/remaining-23 projection and global proof in note')
