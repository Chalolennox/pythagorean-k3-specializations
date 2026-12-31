"""All-residue Ward induction check and exact n<=81 replay."""
from fractions import Fraction as F
from math import isqrt

def W(n):
    return n if n%4 else -5*n

for m in range(128):
    assert (W(m+2)*W(m)**3-W(m-1)*W(m+1)**3-W(2*m+1))%64==0
    assert (W(m)*(W(m+2)*W(m-1)**2-W(m-2)*W(m+1)**2)-2*W(2*m))%128==0
print("Ward recurrence candidate verified on all 128 residues")
w=[0,1,2,3,-20]
for n in range(5,84):
    m=n//2
    w.append(w[m+2]*w[m]**3-w[m-1]*w[m+1]**3 if n%2 else w[m]*(w[m+2]*w[m-1]**2-w[m-2]*w[m+1]**2)//2)
assert all((v-W(n))%64==0 for n,v in enumerate(w))
P=F(1),F(1); A=P
for n in range(1,82):
    if n%2:
        t=1-A[0]
        h=isqrt(t.numerator**2+t.denominator**2)
        assert h*h==t.numerator**2+t.denominator**2
        assert t.denominator==w[n]**2 and t.numerator==w[n-1]*w[n+1]
        assert h%128==(n*n+(n*n-1)**2//2)%128
    x,y=A;u,v=P
    l=(3*x*x-4*x+2)/(2*y) if A==P else (v-y)/(u-x)
    z=l*l+2-x-u;A=z,l*(x-z)-y
print("Exact EDS and rational replay through n=81 PASS")
