"""Standalone exact finite replay, not a test of analytic estimates."""
from fractions import Fraction
from itertools import product
from math import gcd, prod

def B(d, ns, u):
    gs = [gcd(d,n) for n in ns]
    return prod(gs) if all(x % g == 0 for x,g in zip(u,gs)) else 0

def local(q,k,ns,u):
    m=q**k
    A=B(m,ns,u)-B(m//q,ns,u)
    C=B(m,ns,(0,)*len(ns))-B(m//q,ns,(0,)*len(ns))
    D=A+Fraction(2*C,q-1)
    assert abs(A)<=D
    return A,C,D

def check(ns, factors):
    count=0
    total=Fraction(0)
    for u in product(*(range(n) for n in ns)):
        vals=[local(q,k,ns,u) for q,k in factors]
        A=prod(v[0] for v in vals)
        D=prod(v[2] for v in vals)
        expansion=Fraction(0)
        for mask in product((0,1),repeat=len(vals)):
            expansion+=prod(Fraction(2*v[1],q-1) if bit else v[0]
                            for bit,v,(q,k) in zip(mask,vals,factors))
        assert D==expansion and abs(A)<=D
        # Independent inclusion-exclusion from B_d.
        m=prod(q**k for q,k in factors)
        mobius=sum((-1)**sum(mask)*B(m//prod(q for bit,(q,k) in zip(mask,factors) if bit),ns,u)
                   for mask in product((0,1),repeat=len(factors)))
        assert A==mobius
        total+=D
        count+=1
    expected=prod(Fraction(2*(B(q**k,ns,(0,)*len(ns))-B(q**(k-1),ns,(0,)*len(ns))),q-1)
                  for q,k in factors)
    assert total/count==expected
    print("Q =",ns,"factors =",factors,"elements =",count,"mean majorant =",total/count,flush=True)
    return count

if __name__=="__main__":
    print("DIRECT L1 MAJORANT: EXACT FINITE REPLAY",flush=True)
    count=0
    for q in (3,5,7):
        for b in range(4):
            for a in range(b+1):
                for k in range(1,5):
                    count+=check((q**a,q**b),[(q,k)])
    for ns in ((1,15),(3,45),(15,45),(9,75),(21,105),(15,105)):
        for factors in ([(3,1),(5,1)],[(3,2),(5,1)],[(3,1),(5,2)],[(3,1),(5,1),(7,1)]):
            count+=check(ns,factors)
    print("Total element/level checks:",count,flush=True)
    print("PASS",flush=True)
