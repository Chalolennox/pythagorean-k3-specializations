# python3 -B code/verify/projective_sphere_doubling_resultant.py
# Python 3.10+, SymPy, assertions enabled. Observed runtime about 0.5 s.
"""Exact resultant certificate: no common forbidden support at Q and 2Q."""
import sympy as s
from math import prod
x=s.symbols("x")
h=x**6-6*x**5-15*x**4+100*x**3-189*x**2+162*x-54
Y=x**3-2*x**2+2*x
N=(x*x-2)**2
D=4*Y
H=s.expand(sum(c*N**i*D**(6-i) for (i,),c in s.Poly(h,x).terms()))
ps=[19,229,797,7351,12113,363773,609613,9624457993,1386618529213]
assert all(s.isprime(p) for p in ps)
assert abs(int(s.resultant(h,H,x)))==2**36*prod(ps)
assert s.degree(H)==24
bad=[p for p in ps if p%3==2]
assert bad==[797,12113,363773]
def chi(a,p):
    z=pow(int(a)%p,(p-1)//2,p)
    return -1 if z==p-1 else z
for p in bad:
    g=s.gcd(s.Poly(h,x,modulus=p),s.Poly(H,x,modulus=p))
    assert g.degree()==1
    a,b=map(int,g.all_coeffs())
    z=(-b*pow(a,-1,p))%p
    assert int(D.subs(x,z))%p!=0
    z2=int(N.subs(x,z))*pow(int(D.subs(x,z))%p,-1,p)%p
    t,t2=(1-z)%p,(1-z2)%p
    cs=(chi(Y.subs(x,z),p),chi(2*t*(1-t*t),p),chi(2*t2*(1-t2*t2),p))
    assert cs!=(1,1,1)
    print(p,z,z2,cs)
print("PASS: no inert prime simultaneously eligible at Q and 2Q")
