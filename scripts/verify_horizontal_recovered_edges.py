from fractions import Fraction as Q
from math import gcd,isqrt
from itertools import combinations,product
import sympy as s
P=(Q(1),Q(1))
def add(P,R):
    if P is None:return R
    if R is None:return P
    x,y=P;a,b=R
    if x==a and y==-b:return None
    m=(y-b)/(x-a) if x!=a else (3*x*x-4*x+2)/(2*y)
    z=m*m+2-x-a
    return z,m*(x-z)-y
T=[None,P]
for i in range(2,31):T.append(add(T[-1],P))
t=[None]+[1-x for x,y in T[1:]]
u=[0]+[a.numerator for a in t[1:]]
v=[1]+[a.denominator for a in t[1:]]
B=[0]+[isqrt(b) for b in v[1:]]
assert all(B[i]**2==v[i] for i in range(1,len(t)))
F=[1]+[a**6-30*a**4*b*b-24*a*a*b**4-b**6 for a,b in zip(u[1:],v[1:])]
assert all(F[i]%8==(-1)**i%8 for i in range(1,len(t)))
def jac(a,n):return int(s.jacobi_symbol(a,n))
def J(i,j):
    c=t[j]/t[i]*(t[j]-t[i])
    N=abs(F[i]*F[j])
    return jac(c.numerator,N)*jac(c.denominator,N)
def pred(i,j):
    k=j-i;N=abs(F[i]*F[j]);L=u[j]*v[i]-u[i]*v[j]
    return jac(-1,N)**(u[i]*u[j]*L<0)* (jac(-1,abs(L)) if k%2 else 1)*jac(B[i-1]*B[j+1],abs(F[k+1]))*jac(B[i+1]*B[j-1],abs(F[k-1]))
def raw(i,j):
    L=u[j]*v[i]-u[i]*v[j]
    return gcd(abs(F[i]*F[j]),u[i]*v[i]*u[j]*v[j]*L)

S=[(23,10),(4241,1029),(307,163),(7743563,3872025)]
count=[[0]*3 for k in (1,2)]
rec=[]
for k in (1,2):
    for i in range(2,len(t)-k-1):
        j=i+k;N=abs(F[i]*F[j])
        L=u[j]*v[i]-u[i]*v[j]
        c=(t[j]-t[i])/(t[i]*t[j])
        jstar=jac(c.numerator,N)*jac(c.denominator,N)
        orig=J(i,j)
        mask=[True,True,True]
        for p,r in S:
            if k==1:
                bad=i%r in (1,r-2) if p in (23,4241) else False
                mask=[x and not bad for x in mask]
            else:
                bad=i%r in (1,r-3)
                if p in (23,4241):
                    mask[0]&=i%r not in (0,r-2)
                    mask[1]&=i%r!=r-2
                else: mask=[x and not bad for x in mask]
        assert (raw(i,j)==1)==mask[0]
        assert (orig!=0)==mask[1]
        assert (jstar!=0)==mask[2]
        assert (gcd(N,u[i]*u[j]*L)==1)==mask[2]
        if orig:assert orig==jstar
        if jstar:assert pred(i,j)==jstar
        if jstar and not (raw(i,j)==1):
            rec.append((i,j,raw(i,j),orig,jstar))
        for mode in range(3):count[k-1][mode]+=mask[mode]
print('exact successful counts [raw, original nonzero, normalized nonzero]', count)
print('recovered sample edges (i,j,raw gcd,original,normalized)',rec)
ngen=0
for k in range(1,12):
    for i in range(2,len(t)-k-1):
        j=i+k;N=abs(F[i]*F[j])
        L=u[j]*v[i]-u[i]*v[j]
        if gcd(N,u[i]*u[j]*L)==1:
            c=(t[j]-t[i])/(t[i]*t[j])
            assert pred(i,j)==jac(c.numerator,N)*jac(c.denominator,N)
            ngen+=1
print('general weaker coprimality formula checks',ngen)
