"""CRT encoding test on actual reductions of J; no Hecke L-value computation."""
from sympy import primerange, legendre_symbol
from sympy.ntheory.modular import crt
from fractions import Fraction

def add(A,B,p):
    if A is None:return B
    if B is None:return A
    x,y=A;u,v=B
    if x==u and (y+v)%p==0:return None
    m=((3*x*x-4*x+2)*pow(2*y,-1,p) if x==u else (v-y)*pow(u-x,-1,p))%p
    a=(m*m+2-x-u)%p
    return a,(m*(x-a)-y)%p
ps=list(map(int,primerange(5,3001)));mods=[24]+ps
for l in (7,11,13):
    patterns=[[],[],[]];rows=[]
    for p in ps:
        sq={x*x%p for x in range(1,p)}
        N=1+sum(1 if (z:=x*(x*x-2*x+2)%p)==0 else 2 if z in sq else 0 for x in range(p))
        A=None;d=0
        while True:
            A=add(A,(1,1),p);d+=1
            if A is None:break
        assert N%d==0
        # Omit possible full torsion cases and exceptional primes from this test.
        if p in (5,23,l) or ((p-1)%l==0 and N%(l*l)==0):h=H=0
        else:
            h=int(N%l==0 and legendre_symbol(5,p)==-1)
            H=int(h and (N//d)%l==0)
        for i,v in enumerate((1,1-2*H,1-2*h)):patterns[i].append(v)
        rows.append((p,H,h))
    residues=[]
    for pat in patterns:
        a,M=crt(mods,[17]+[next(x for x in range(1,p) if legendre_symbol(x,p)==v) for p,v in zip(ps,pat)])
        a=int(a);M=int(M)
        assert a%24==17
        assert all(legendre_symbol(a,p)==v for p,v in zip(ps,pat))
        residues.append(a)
    for p,H,h in rows:
        a,b,c=[int(legendre_symbol(x,p)) for x in residues]
        assert Fraction(a-b,2)-Fraction(a-c,2*l)==H-Fraction(h,l)
    print(l,'H',sum(H for p,H,h in rows),'h',sum(h for p,H,h in rows),'CRT modulus digits',len(str(M)),'PASS')
