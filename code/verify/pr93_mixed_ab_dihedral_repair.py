import sympy as s
from math import gcd
x=s.symbols('x');D=x**6-30*x**4-24*x*x-1;B=x*(-x**3+30*x+2);g=x**3-30*x*x-24*x-1
assert s.resultant(D,B,x)==3**9*23
assert s.rem(B*B.subs(x,-x)*(3*x**4-60*x*x-24)**2-69*3**8*x**4,D,x)==0
assert s.expand(g.subs(x,3*x-2)/27)==x**3-12*x*x+12*x-3
assert D.subs(x,409)%529==0 and B.subs(x,409)//23%23==7
assert B.subs(x,5)%23==20
for p,a,u,b,v,z in [(23,1,3,0,20,-1),(23,1,3,1,7,1),(3,1,23,0,1,1),(3,1,23,9,2,-1)]:
    assert (-1)**(a*b*((p-1)//2))*s.legendre_symbol(u,p)**b*s.legendre_symbol(v,p)**a==z
assert s.legendre_symbol(-4,23)==s.legendre_symbol(2,3)==-1
print('Norm identity and local Hilbert-symbol inputs PASS')
# Rational coefficient replay at small integers; omit bad numerator primes.
N=4000; bn= -40*(-(-40)**3+30*(-40)*9**2+2*9**3); zn=7
for A,B0 in [(69,bn),(69,zn),(bn,zn)]:
    bad=138*abs(A*B0)
    f=[0]+[int(gcd(n,bad)==1) for n in range(1,N+1)]
    a=[0]+[int(s.jacobi_symbol(A,n)) if f[n] else 0 for n in range(1,N+1)]
    b=[0]+[int(s.jacobi_symbol(B0,n)) if f[n] else 0 for n in range(1,N+1)]
    ab=[a[n]*b[n] for n in range(N+1)]
    mu=[0]+[int(s.mobius(n)) for n in range(1,N+1)]
    def conv(v,w):
        out=[0]*(N+1)
        for i in range(1,N+1):
            if v[i]:
                for j in range(1,N//i+1):
                    if w[j]:out[i*j]=(out[i*j]+v[i]*w[j])%8
        return out
    R=conv(conv(conv(f,ab),[mu[n]*a[n] for n in range(N+1)]),[mu[n]*b[n] for n in range(N+1)])
    H=f[:]; k=1
    while 2**k<=N:
        term=[0]*(N+1)
        for n in range(1,N+1):
            j=n**k
            if j>N:break
            term[j]=R[n]
        H=conv(H,term);k*=2
    ct=0
    for n in range(1,N+1):
        if not f[n]:continue
        M=sum(e for p,e in s.factorint(n).items() if a[p]==b[p]==-1)%2
        assert H[n]==1+4*M,(A,B0,n,H[n],M)
        ct+=1
    print('pair',A,B0,'coefficient checks',ct,'PASS')
