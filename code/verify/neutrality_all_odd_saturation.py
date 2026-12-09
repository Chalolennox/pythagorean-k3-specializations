"""Finite witnesses for uniform odd-prime saturation and mod-ell surjectivity.
The accompanying proof uses Lemos's theorem for ell>37 and elementary heights.
"""
from math import log, prod
import sympy as s
x,t=s.symbols('x t')
D=t**6-30*t**4-24*t*t-1
Y=(1-t)*(1+t*t); G=2*t*(1-t*t)
assert s.Poly(D,t).is_irreducible
for p,a,signs in [(7,4,(-1,-1)),(19,2,(-1,1))]:
    assert int(D.subs(t,a))%p==0 and int(s.diff(D,t).subs(t,a))%p!=0
    assert tuple(int(s.legendre_symbol(int(f.subs(t,a)),p)) for f in [Y,G])==signs
def count(p):
    return 1+sum(1 if (v:=a*(a*a-2*a+2)%p)==0 else 2 if pow(v,(p-1)//2,p)==1 else 0 for a in range(p))
assert count(3)==6 and count(5)==8
assert (-2)**2-4*3==-8 and (-2)**2-4*5==-16
records=[]
for p,a,f_expected,group_expected in [(7,4,2,48),(103,66,2,10800),(257,146,1,240),(96001,39864,2,9216139968)]:
    assert s.isprime(p)
    assert int(D.subs(t,a))%p==0 and int(s.diff(D,t).subs(t,a))%p!=0
    Y0=int(Y.subs(t,a))%p;G0=int(G.subs(t,a))%p
    assert Y0 and G0
    f=1 if pow(Y0,(p-1)//2,p)==1 and pow(G0,(p-1)//2,p)==1 else 2
    assert f==f_expected
    r=(1-a)%p;N=(r*r-2)**2%p;den=4*r*(r*r-2*r+2)%p
    N4=(N*N-2*den*den)**2%p;D4=4*N*(N*N-2*N*den+2*den*den)*den%p
    assert N4 and D4==0
    n=count(p);trace=p+1-n
    order=n if f==1 else (p+1)**2-trace**2
    assert order==group_expected
    factors=s.factorint(order);assert all(s.isprime(q) for q in factors)
    print('denominator witness',p,'t',a,'f',f,'#J',n,'#J(F_p^f)',order,'factors',factors,flush=True)
    records.append((p,order))
assert all(max(s.factorint(o))<=5 for p,o in records[:3])
for ell,trip in [(103,[0,2,3]),(257,[0,1,3])]:
    assert all(records[i][0]!=ell and records[i][1]%ell for i in trip)
for trip in [[0,1,2],[0,2,3],[0,1,3]]:
    assert prod(records[i][0] for i in trip)>2**12
assert 7**48*20**16<2**(2*121)
print('uniform height contradiction PASS',log(2**10)/3+16/121*(log(7)+log(20)/3),flush=True)
for ell,p,pp in [(11,19,5),(13,5,3),(17,3,7),(19,3,5),(23,11,3),(29,5,3),(31,13,3),(37,5,3)]:
    a=p+1-count(p);b=pp+1-count(pp)
    roots=[z for z in range(ell) if (z*z-a*z+p)%ell==0]
    assert len(roots)==2 and all(roots)
    o=int(s.n_order(roots[0]*pow(roots[1],-1,ell)%ell,ell));assert o>5
    disc=(b*b-4*pp)%ell;assert b%ell and pow(disc,(ell-1)//2,ell)==ell-1
    print('mod image witness',ell,'split',p,a,roots,o,'nonsplit',pp,b,disc,flush=True)
print('ALL UNIFORM ODD-PRIME CERTIFICATES PASS')
