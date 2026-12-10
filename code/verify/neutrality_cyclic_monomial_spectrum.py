"""Exact finite checks of the prime-order cyclic spectral identities.
The pairs (u,v) are enumerated in coker(A-I); each has its exact lift multiplicity.
No arithmetic prime scan or analytic zero estimate is asserted.
"""
from itertools import product
from fractions import Fraction

for ell in (2,3,5,7,11):
    V = list(product(range(ell), repeat=2))
    gl = 0
    # Aggregate matrices by (cokernel dimension, determinant-one flag).
    counts = {}
    for a,b,c,d in product(range(ell),repeat=4):
        det = (a*d-b*c)%ell
        if not det:
            continue
        gl += 1
        j = 2 if (a,b,c,d)==(1,0,0,1) else int(((a-1)*(d-1)-b*c)%ell==0)
        counts[j,det==1] = counts.get((j,det==1),0)+1
    assert gl == (ell**2-1)*(ell**2-ell)
    order=gl*ell**4
    inner=[[0]*ell for _ in range(ell)]
    f_inner=[0]*ell
    f2=c2=0
    signed_sum=0
    for (j,det1),count in counts.items():
        W=list(product(range(ell),repeat=j))
        zero=(0,)*j
        mult=count*ell**(4-2*j)
        for u,v in product(W,repeat=2):
            span={tuple(k*x%ell for x in u) for k in range(ell)}
            dim=j-int(u!=zero)
            w=ell**dim*int(v in span)
            c=w-1
            chis=[ell**j*int(tuple(k*x%ell for x in u)==v)-1 for k in range(ell)]
            assert sum(chis)==ell*c
            # Full positive prime-order majorant (zero off the index-divisibility event).
            H=int(j==1 and u==zero)
            h=int(j==1)
            cp=ell**j*int(u==zero)-1
            gP=0 if j==2 else cp
            assert ell*H==gP+h
            Pstar=c+H+int(j==2)
            assert Pstar==w*int(dim>=1)
            f=0 if j==2 else c
            # Sum of stabilizer irreducible traces with degree weights.
            eta_star=(ell-1 if j==2 else (-1 if det1 else 0))
            factor=(ell-1)*int(det1)+(ell-1)*eta_star
            if j:
                assert factor==ell*(ell-1)*int(j==2)
            signed_sum+=mult*f
            f2+=mult*f*f
            c2+=mult*c*c
            for k in range(ell):
                f_inner[k]+=mult*f*chis[k]
                for r in range(ell):
                    inner[k][r]+=mult*chis[k]*chis[r]
    h0=ell*(ell-1)
    expected=Fraction(h0-1,ell*h0)
    assert signed_sum==0
    assert Fraction(c2,order)==Fraction(1,ell)
    assert Fraction(f2,order)==expected
    assert all(Fraction(x,order)==expected for x in f_inner)
    assert all(inner[k][r]==order*int(k==r) for k in range(ell) for r in range(ell))
    littlewood=2*(ell**2-1)*Fraction(h0-1,h0)
    lower=ell*(ell**2-1)*expected
    assert lower==ell**2-2-Fraction(1,ell)
    print(f'ell={ell:2} variance={expected!s:>8} lower={lower!s:>8} exact_complexity={littlewood} PASS')
print('ALL FIVE CYCLIC SPECTRUM CHECKS PASS')
