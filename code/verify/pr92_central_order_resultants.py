"""Exact translated target and central order 2 certificate (SymPy)."""
import sympy as s
x,z=s.symbols("x z")
h=z**6-6*z**5-15*z**4+100*z**3-189*z**2+162*z-54
G=s.resultant(h,(x-1)**2*z*z+(-2*x*x+2*x-4)*z+x*x-4*x+4,z)
print("G =",G)
assert G==x**12+180*x**11+8370*x**10+15780*x**9-62469*x**8-142128*x**7+429402*x**6-489924*x**5+264141*x**4-208700*x**3+114048*x**2-29160*x+2916
f=x*(x*x-2*x+2)
# x-polynomials for nonzero 2-, 3-, and exact 4-torsion.
P3=3*x**4-8*x**3+12*x*x-4
P4=2*x**6-8*x**5+20*x**4-40*x*x+32*x-16
R2=s.resultant(G,f,x); R3=s.resultant(G,P3,x); R4=s.resultant(G,P4,x)
assert abs(R2)==2**12*3**6*18637**2
assert R3==-299665759115732874309475692544
assert R4==-18582959615201687883282017670344920159748096
print("R2 factors",s.factorint(abs(R2)),"R3",R3,"R4",R4)
def add(A,B,p):
    if A is None:return B
    if B is None:return A
    x,y=A;z,w=B
    if x==z:
        if (y+w)%p==0:return None
        a=(3*x*x-4*x+2)*pow(2*y,-1,p)%p
    else:a=(w-y)*pow(z-x,-1,p)%p
    X=(a*a+2-x-z)%p
    return X,(a*(x-X)-y)%p
def mul(n,p):
    A=(1,1);Q=None
    while n:
        if n&1:Q=add(Q,A,p)
        A=add(A,A,p);n//=2
    return Q
p=18637
N=1+sum(1 if (v:=i*(i*i-2*i+2)%p)==0 else 2 if pow(v,(p-1)//2,p)==1 else 0 for i in range(p))
r=N
for q in s.factorint(N):
    while r%q==0 and mul(r//q,p) is None:r//=q
assert (N,r)==(18736,9368)
assert mul(r,p) is None and all(mul(r//q,p) is not None for q in s.factorint(r))
assert mul(r//2,p)==(3767,0)
print("p,N,r,half",p,N,r,mul(r//2,p))
for n in [r//2-1,r//2+1]:
    Q=mul(n,p);t=(1-Q[0])%p;D=(t**6-30*t**4-24*t*t-1)%p
    assert t==3768 and D==40
    print(n,Q,t,D)
print("PASS")
