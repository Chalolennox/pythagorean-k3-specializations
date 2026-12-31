"""Mixed lag-one overlaps. Requires SymPy and cypari2."""
from verify_period9_global import pari, driver, branch, primes
import sympy as s
from itertools import combinations

def D(a,b=1):
    return a**6-30*a**4*b**2-24*a*a*b**4-b**6

x,y=s.symbols('x y')
g=s.resultant(D(-x*x-2*x-4*y,(x-2)**2), y*y-(x**3-2*x*x+2*x), y)
R=s.resultant(D(1-x),g,x)
ps={23:1,71:2,113:2,20743:1,11120077:2,56591669:2}
assert R==2**42*3**36*s.prod(p**e for p,e in ps.items())
assert all(s.isprime(p) for p in ps)

def half(a,p):
    # Compute aP modulo p^2, with unit denominator checks at each step.
    if a==1:
        return 1,1
    X,Y=half(a//2,p)
    M=p*p
    u=(3*X*X-4*X+2)*pow(2*Y,-1,M)%M
    z=(u*u+2-2*X)%M
    w=(u*(X-z)-Y)%M
    if a%2==0:
        return z,w
    u=(w-1)*pow(z-1,-1,M)%M
    X=(u*u+1-z)%M
    return X,(u*(1-X)-1)%M

cases={23:(10,2,18,17,-1),20743:(10414,7810,4067,15320,1)}
for p in ps:
    E=pari.ellinit([0,-2,0,2,0],p)
    matches=[]
    for t in pari.polrootsmod('x^6-30*x^4-24*x^2-1',p):
        X=1-t
        f=X**3-2*X**2+2*X
        if X.lift().kronecker(p)!=1 or f.lift().kronecker(p)<0:
            continue
        for Y in (f.sqrt(),-f.sqrt()):
            V=E.elladd([X,Y],[2,-2])
            if len(V)>1 and D(1-V[0])==0:
                matches.append((int(t),int(Y)))
    print(p,matches)
    if p not in cases:
        assert not matches
        continue
    m,n,t,h,chi=cases[p]
    Q=E.ellmul([1,1],n)
    assert matches==[(t,int(Q[1]))] and int(Q[0])==1-t+p
    assert int(E.ellorder([1,1]))==m
    assert E.elladd(Q,[2,-2])==E.ellmul(Q,-1)
    assert half(m//2,p)==(0,p*h)
    assert (2*n+1)%(m//2)==0 and ((2*n+1)//(m//2)) in (1,3)
    assert (6*t**5-120*t**3-48*t)%p and int(Q[1])
    lifts=[]
    for offset in (0,1):
        vals=[]
        for j in (0,1):
            z=half(n+offset+j*m,p)[0]
            t1=1-(2*pow(z,-1,p*p) if offset else z)
            assert D(t1)%p==0
            vals.append(D(t1)//p%p)
        lifts.append((-vals[0]*pow(vals[1]-vals[0],-1,p))%p)
    print('depth-two lifts',lifts)
    assert lifts[0]!=lifts[1]
    assert s.legendre_symbol(2*t*(1-t*t),p)==chi and p%4==3

rows=[]
for n in range(2,10):
    z=driver.ellmul([1,1],n)[0]
    X=z-2+2/z
    c=2*(X.numerator()-X.denominator())
    for tag,t in zip(('0','T'),(1-z,1-2/z)):
        rows.append(((n,tag),primes(int(branch(t)[3])),c))
pairs=0
for (a,A,c),(b,B,d) in combinations(rows,2):
    for p in A&B:
        pairs+=1
        print(a,b,p,c.kronecker(p),d.kronecker(p))
assert pairs==7 and sum(len(r[1]) for r in rows)==50
assert len(set().union(*(r[1] for r in rows)))==46
