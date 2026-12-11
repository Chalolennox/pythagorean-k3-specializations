"""Exact rational finite-quotient checks for positive regrouping and cutoff error."""
from fractions import Fraction as F
from math import gcd
from sympy import divisors,mobius,totient
n=0;checks=0
for a in range(1,7):
 for b in range(a,25,a):
  ds=list(map(int,divisors(b)))
  for x in range(a):
   for y in range(b):
    A=gcd(a,gcd(x,y)); K=gcd(a*b,gcd(a*y,b*x)); B=K//A
    w={e:gcd(e,a)*e if x%gcd(e,a)==0 and y%e==0 else 0 for e in ds}
    c={r:sum(int(mobius(r//e))*w[e] for e in ds if r%e==0) for r in ds}
    k={e:sum(int(mobius(e//d))*gcd(d,A)*gcd(d,B) for d in ds if e%d==0) for e in ds}
    for e in ds:
     if w[e]:
      assert B%e==0 and w[e]==e*gcd(e,A)
      assert k[e]*e>=w[e]*int(totient(e))
    for z in [1,2]:
     pos={e:F(w[e],e**z)*sum((F(int(mobius(k0)),k0**z) for k0 in ds if (b//e)%k0==0),F(0)) for e in ds}
     assert min(pos.values())>=0
     full=sum(F(c[r],r**z) for r in ds)
     assert sum(pos.values())==full
     for Z in ds:
      small=sum(F(c[r],r**z) for r in ds if r<=Z)
      tail=sum(pos[e] for e in ds if e>Z)
      assert abs(full-small-tail)<=F(len(ds),Z**z)*sum(w[e] for e in ds if e<=Z)
      checks+=1
    n+=1
print(n,checks,'PASS')
