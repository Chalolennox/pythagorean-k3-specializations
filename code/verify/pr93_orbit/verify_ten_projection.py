"""Exact CRT descent onto the known 10P plane. No factorization of Q required."""
from fractions import Fraction as F
from math import gcd,isqrt

def jacobi(a,n):
    assert n>0 and n%2
    a%=n
    s=1
    while a:
        while a%2==0:
            a//=2
            if n%8 in (3,5):s=-s
        a,n=n,a
        if a%4==n%4==3:s=-s
        a%=n
    return s if n==1 else 0

x=y=F(1)
for n in range(2,11):
    m=F(1,2) if n==2 else (y-1)/(x-1)
    x=m*m+1-x
    y=m*(1-x)-1
t=1-x
assert t==F(-5801645105015653917,178248417060236644)
u,v=t.as_integer_ratio()
N=u**6-30*u**4*v**2-24*u**2*v**4-v**6
D=2*u*v*(v**2-u**2)
assert N>0 and N%4==1 and gcd(D,N)==1
p,q=547,12323894684537
M=p*q
Q=2149588324331168952381234383582830746151739813353825687411724950397481307158392891625584263399
assert N==p*q*2557*Q and gcd(M*2557,Q)==1
assert all(all(z%j for j in range(2,isqrt(z)+1)) for z in (p,q,2557))
assert pow(2,Q-1,Q)!=1
assert Q%4==3 and jacobi(D,Q)==1 and jacobi(-D,Q)==-1
H=N//M
assert gcd(H,M)==1
k=pow(H,-1,M)
assert k==6575906209616403
E=H*k
assert E%M==1 and E%H==0 and (E*E-E)%N==0
r,s=211,2910058282648
assert (r*r-D)%p==(s*s-D)%q==0
A=1762316939888791
B=6399011399557351
assert A%p==r and A%q==0 and B%p==0 and B%q==s
Z={(a,b):E*((a*A+b*B)%M)%N for a in (-1,0,1) for b in (-1,0,1)}
assert len(set(Z.values()))==9
for (a,b),z in Z.items():
    assert (z**3-D*z)%N==0 and E*z%N==z
    w=Z[-b,a]
    assert Z[-a,-b]==(-z)%N
print("PASS: full nine-root CRT summand, idempotent, and cofactor characters")
