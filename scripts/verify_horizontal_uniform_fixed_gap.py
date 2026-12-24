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
for i in range(2,25):T.append(add(T[-1],P))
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
X,Z=s.symbols('X Z')
f=lambda x:x**3-2*x**2+2*x
H=lambda x:(1-x)**6-30*(1-x)**4-24*(1-x)**2-1
assert s.Poly(H(X),X).is_irreducible
assert s.resultant(H(X),f(X),X)==-3456
cnt=0
for k in range(1,12):
    count=0
    for i in range(2,24-k):
        j=i+k
        if raw(i,j)==1:
            assert J(i,j)==pred(i,j),(i,j,J(i,j),pred(i,j))
            count+=1
    cnt+=count
    a,b=T[k]
    h=(f(X)+f(a)-(Z+X+a-2)*(X-a)**2)**2-4*f(a)*f(X)
    R=s.resultant(H(Z),h,Z)
    g=s.gcd(H(X),R)
    assert g==1
    print('gap',k,'raw-unit checks',count,'shift-overlap gcd',g)
assert cnt==145
for n,expected in [(2,(1,1,1)),(3,(1,1,-1))]:
    pairs=list(combinations(range(n,n+3),2))
    assert all(raw(i,j)==1 for i,j in pairs)
    assert tuple(J(i,j) for i,j in pairs)==expected
def graph(n,r,maxgap):
    return [(i,j,J(n+i,n+j)) for i,j in combinations(range(r),2)
            if j-i<=maxgap and raw(n+i,n+j)==1]
def bounds(r,E):
    C=[sum(w[i]*w[j]==a for i,j,a in E)
       for w in ((1,)+z for z in product((-1,1),repeat=r-1))]
    return len(E),min(C),len(E)-max(C)
assert raw(10,12)==23 and J(10,12)==-1
assert raw(11,12)==23 and J(11,12)==0
for n,r,maxgap,expected in [
    (10,8,7,(26,7,6)),
    (4,12,2,(17,2,2)),
    (4,12,3,(24,6,3)),
    (4,12,4,(31,8,6)),
    (4,12,11,(59,19,17)),
]:
    E=graph(n,r,maxgap)
    assert bounds(r,E)==expected
    print('block', n, r, 'max gap',maxgap, 'bounds',expected)
E={(i,j):a for i,j,a in graph(4,12,11)}
rows='; '.join(''.join({-1:'-',0:'0',1:'+'}[E.get((i,j),0)]
                       for j in range(i+1,12)) for i in range(11))
assert rows=='--++-++---+; --++-++--+; ++--++-+-; +-+++-++; 0000-++; --0-+-; -0+--; 0--+; ++-; +-; -'
print(rows)
print('PASS: finite arithmetic certificate; recurrence proof is in the note.')
