"""Exact finite enumeration for the odd index-event formula."""
from itertools import product
from fractions import Fraction

def check(q):
    counts = [0, 0, 0]
    for a,b,c,d in product(range(q), repeat=4):
        if (a*d-b*c)%q == 0:
            continue
        if (a,b,c,d)==(1,0,0,1):
            counts[2]+=1
        elif ((a-1)*(d-1)-b*c)%q==0:
            counts[1]+=1
        else:
            counts[0]+=1
    size=q*(q-1)**2*(q+1)
    assert sum(counts)==size
    assert counts[1]==q**3-2*q-1 and counts[2]==1
    # Each rank-one matrix has q translations in its image;
    # identity has q^2 failing translations.
    failures=counts[1]*q+counts[2]*q*q
    probability=Fraction(failures,size*q*q)
    assert probability==Fraction(q**3-q-1,q*q*(q-1)**2*(q+1))
    print(f"q={q}: GL2={size}, cokernel counts={counts}, probability={probability}",flush=True)

if __name__=="__main__":
    for q in (3,5,7,11,13,17,19,23,29,31):
        check(q)
    print("ODD INDEX EVENT COUNT: PASS")
