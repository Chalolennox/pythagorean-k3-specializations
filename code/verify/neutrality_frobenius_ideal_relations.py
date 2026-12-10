"""Exact Frobenius-order arithmetic at ordinary reductions p<5000.
Requires SymPy. Does not compute actual endomorphism rings or class numbers.
"""
from sympy import primerange, factorint, Matrix
from sympy.matrices.normalforms import hermite_normal_form

def mul(u,v,a,p):
    x,y=u; z,w=v
    return (x*z-p*y*w,x*w+y*z+a*y*w)
def norm(u,a,p):
    x,y=u;return x*x+a*x*y+p*y*y
def lattice_prod(A,B,a,p):
    cols=[mul(tuple(A[:,i]),tuple(B[:,j]),a,p) for i in range(2) for j in range(2)]
    return hermite_normal_form(Matrix(2,4,lambda i,j:cols[j][i]))
def add(P,Q,p):
    if P is None:return Q
    if Q is None:return P
    x,y=P;z,w=Q
    if x==z and (y+w)%p==0:return None
    m=((w-y)*pow(z-x,-1,p) if x!=z else (3*x*x-4*x+2)*pow(2*y,-1,p))%p
    t=(m*m+2-x-z)%p
    return (t,(m*(x-t)-y)%p)
def times(n,P,p):
    Q=None
    while n:
        if n&1:Q=add(Q,P,p)
        P=add(P,P,p);n//=2
    return Q
nprime=nideal=nsmall=nrepeat=nrelation=0
for p in primerange(5,5000):
    p=int(p)
    N=p+1+sum(0 if (v:=(x*x*x-2*x*x+2*x)%p)==0 else (1 if pow(v,(p-1)//2,p)==1 else -1) for x in range(p))
    a=p+1-N
    if a==0:continue
    d=N
    for l in factorint(N):
        l=int(l)
        while d%l==0 and times(d//l,(1,1),p) is None:d//=l
    assert times(d,(1,1),p) is None
    nprime+=1
    D=a*a-4*p
    for l,k in factorint(N//d).items():
        l=int(l);k=int(k)
        if l==p or (p-1)%l==0 or d%l==0:continue
        assert D%l==(p-1)**2%l and D%l!=0
        A=Matrix([[l,-1],[0,1]]); B=Matrix([[l,-p],[0,1]])
        assert abs(A.det())==l and abs(B.det())==l
        assert lattice_prod(A,B,a,p)==l*Matrix.eye(2)
        Ak=Matrix.eye(2)
        for j in range(k):Ak=lattice_prod(Ak,A,a,p)
        assert abs(Ak.det())==l**k
        v=Ak.inv()*Matrix([-1,1]);assert all(t.q==1 for t in v)
        assert N%l**k==0
        nideal+=1;nrepeat+=k>=2
        if 4*l**k < -D:
            nsmall+=1
            assert not all(int(x)%l==0 for x in Ak)
        for x,y in [(-2,1),(1,1),(0,2),(2,-1)]:
            assert 4*norm((x,y),a,p)==(2*x+a*y)**2-D*y*y
            nrelation+=1
print('ordinary reductions',nprime,'unmarked ideal factors',nideal,'repeated',nrepeat,'small primitive ideals',nsmall,'norm identities',nrelation,'PASS')
