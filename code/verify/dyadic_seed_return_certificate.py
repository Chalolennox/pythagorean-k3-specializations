# python3 -B code/verify/dyadic_seed_return_certificate.py
# Python 3.10+, SymPy, assertions enabled. Observed runtime about 0.8 s.
"""Check the doubling resultant, recursive Lucas witnesses and the 6P norm identity."""
from math import gcd, prod, isqrt
from fractions import Fraction as Q
import sympy as s
certs={2060749:{2:2,3:3,19081:1},3871781:{2:2,5:1,11:1,17599:1},7743563:{2:1,3871781:1},812989696283:{2:1,29:1,619:1,971:1,23321:1},4877938177699:{2:1,3:1,812989696283:1},7592142411209066382317:{2:2,59:1,113:1,58363:1,4877938177699:1}}
def prove_prime(p):
 if p<=100000:
  assert p>=2 and all(p%d for d in range(2,isqrt(p)+1));return
 fs=certs[p];assert prod(q**e for q,e in fs.items())==p-1
 for q in fs:prove_prime(q)
 assert pow(2,p-1,p)==1 and all(gcd(pow(2,(p-1)//q,p)-1,p)==1 for q in fs)
x=s.symbols('x');h=x**6-6*x**5-15*x**4+100*x**3-189*x**2+162*x-54;Y=x**3-2*x*x+2*x;N=(x*x-2)**2;D=4*Y
t={1:Q(0),2:Q(3,4)}
for n in range(2,6):t[n+1]=(2*t[n]-4)/t[n]**2-t[n-1]
z=1-t[6];W=z.denominator*N-z.numerator*D
ps=[23,83,307,2060749,7743563,7592142411209066382317]
for p in ps:prove_prime(p)
assert abs(int(s.resultant(h,W,x)))==2**18*3**3*prod(ps)
assert abs(int(s.resultant(h,Y,x)))==3456
for p in ps:
 if p%3!=2 or p==23:continue
 g=s.gcd(s.Poly(h,x,modulus=p),s.Poly(W,x,modulus=p));assert g.degree()==1
 a,b=map(int,g.all_coeffs());z0=-b*pow(a,-1,p)%p;tt=(1-z0)%p
 assert pow(2*tt*(1-tt*tt)%p,(p-1)//2,p)==p-1
 print(p,z0,'ineligible')
u,v=t[6].numerator,t[6].denominator;F=u**6-30*u**4*v*v-24*u*u*v**4-v**6
A,B,C,E,k=460,89,71684712571940833268650528,11929478130443493336303,227349095
assert (A*A+3*B*B)*(C*C-2*u*E*E)==2*abs(F)*k*k
assert gcd(A,B,F)==gcd(C,E,F)==gcd(k,F)==1
print('PASS: full return certificate')
