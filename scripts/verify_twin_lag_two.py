"""Recheck mixed cutoff and lag-two certificates with SymPy and cypari2."""
from cypari2 import Pari
from math import gcd,prod
import sympy as sp
gp=Pari()

def D(a,b=1):
    return a**6-30*a**4*b**2-24*a**2*b**4-b**6

def roots(p):
    for t in gp.polrootsmod('x^6-30*x^4-24*x^2-1',p):
        x=1-t
        f=x**3-2*x*x+2*x
        if f.lift().kronecker(p)==-1:
            continue
        yield t,x,f.sqrt()

def lag():
    x,y=sp.symbols('x y')
    num=48*x*x-100*x-80*y-28
    den=64*x*x-32*x+4
    R=sp.resultant(D(1-x),sp.resultant(D(num,den),y*y-x**3+2*x*x-2*x,y),x)
    factors={2:186,3:27,23:12,47:2,947:2,4241:12,18637:1,36997:2,2325076196570957:2}
    assert R==prod(p**e for p,e in factors.items()) and all(sp.isprime(p) for p in factors)
    matched=[]
    for p in factors:
        if p<5:continue
        E=gp.ellinit([0,-2,0,2,0],p)
        shift=E.ellmul([1,1],2)
        for t,X,Y in roots(p):
            for z in [Y,-Y]:
                V=E.elladd([X,z],shift)
                if len(V)==1:continue
                u=1-V[0]
                if D(u)!=0:continue
                assert X.lift().kronecker(p)==-1
                chi=[int((2*v*(1-v*v)).lift().kronecker(p)) for v in (t,u)]
                matched.append((p,int(t),int(u),chi))
                if p==18637:
                    assert E.ellorder([1,1])==9368 and chi==[1,1]
                    assert E.elladd(E.ellmul([1,1],4683),[0,0])==[X,z]
                else:
                    assert p in (47,36997)
                    assert gp(2).kronecker(p)==1 or (p%4==1 and chi[0]!=chi[1])
    assert sorted(p for p,*_ in matched)==[47,47,18637,36997,36997]
    print(matched)

def affine(n,p):
    if n==1:return 1,1
    x,y=affine(n//2,p)
    M=p*p
    h=(3*x*x-4*x+2)*pow(2*y,-1,M)%M
    a=(h*h+2-2*x)%M
    b=(h*(x-a)-y)%M
    if n%2==0:return a,b
    h=(b-1)*pow(a-1,-1,M)%M
    u=(h*h+1-a)%M
    return u,(h*(1-u)-1)%M

def twins():
    pairs=[(1913939,956847,764642,-1),(1913941,956732,306184,1)]
    assert gcd(pairs[0][1],pairs[1][1])==1
    assert max(sp.factorint(pairs[0][1]*pairs[1][1]))<528877
    for p,m,t0,chi in pairs:
        assert sp.isprime(p) and p%4==(3 if chi==-1 else 1)
        E=gp.ellinit([0,-2,0,2,0],p)
        assert gp(2).kronecker(p)==-1
        assert E.ellcard()==2*m and E.ellorder([1,1])==m
        assert affine(m-1,p)!=(1,p*p-1)
        t,X,Y=next(row for row in roots(p) if int(row[0])==t0)
        assert (2*t*(1-t*t)).lift().kronecker(p)==chi
        assert 6*t**5-120*t**3-48*t!=0 and Y!=0
        assert X.lift().kronecker(p)==1
        assert len(E.ellmul([X,Y],m))==1
        for activate,Q in [(True,[X,Y]),(False,[0])]:
            hits=[]
            for j in range(-127,128):
                V=E.elladd(Q,E.ellmul([1,1],j))
                for i in (0,1):
                    W=V if i==0 else E.elladd(V,[0,0])
                    if len(W)>1 and D(1-W[0])==0:
                        hits.append((i,j))
            assert hits==([(0,0)] if activate else [])
            print(p,m,activate,hits)

if __name__=='__main__':
    lag()
    twins()
