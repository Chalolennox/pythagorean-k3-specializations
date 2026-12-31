"""Pure sextic modular tower from the uncorrected original to selected original axes.
Python 3.10+, SymPy, assertions. AI-assisted; no companion poles used.
"""
from math import isqrt
import sympy as sp
from orbit_local import xcoord
from verify_inverse_block_growth import A8, B8, progression, leg
from verify_modular_tower import stage, K

if not __debug__:
    raise RuntimeError("Enable assertions")

A14 = A8 + [(102983,51406,7209),(135467,67457,58710),
    (627787,314233,65251),(3641191,1820510,1649349),
    (1535323,767729,187819),(649643,324341,282114)]
B14 = B8 + [(76147,38135,11359),(4919,2426,1695),
    (1638907,818573,655788),(2003459,1002151,950936),
    (2285443,1143947,206283),(25786843,12889937,6771853)]
A20 = A14 + [(13379851,6689937,1135935),(20519951,5131014,4701081),
    (26551939,13280195,12694924),(96544291,48268471,34665673),
    (364165811,182081075,26251924),(1646227291,823086581,349294566)]
B20 = B14 + [(3535319,589142,191831),(19114003,9558191,825970),
    (64469707,32232041,1307754),(207763799,103878218,84438457),
    (48811643,24409873,7137544),(1967056411,983506829,265446098)]


def signmat(d, neg):
    return sp.diag(*[-1 if i in neg else 1 for i in range(d)])


def verify():
    old = None
    for A,B in [(A8,B8),(A14,B14),(A20,B20)]:
        d = len(A)
        assert len(set(p for p,r,h in A+B)) == 2*d
        a,m = progression(A,B)  # primality, period, and both eligibility tests
        assert a%2 == 1 and m%2 == 0
        C = sp.Matrix([[leg(q,p) for q,_,_ in B] for p,_,_ in A])
        Rev = sp.Matrix([[leg(p,q) for p,_,_ in A] for q,_,_ in B])
        assert Rev == -C.T
        assert (C*Rev)%3 == (Rev*C)%3 == sp.eye(d)
        base,U,V,JX,JY = stage(d//2)
        SA,SB = (signmat(d,{15,16}),signmat(d,{18,19})) if d==20 else (sp.eye(d),sp.eye(d))
        assert C == SA*base*SB
        U,V,JX,JY = SA*U,SB*V,SA*JX*SA,SB*JY*SB
        assert JX*JX == JY*JY == -sp.eye(d)
        assert C*JY == JX*C and Rev*JX == JY*Rev
        if old:
            c,u,v,jx,jy,b,l = old
            assert C[:d-6,:d-6] == c
            assert (a-b)%l == m%l == 0
            E = sp.eye(d-6).col_join(sp.Matrix.vstack(*[sp.eye(d-6)[:2,:]]*3))
            L,R = U*E*u.T,V*E*v.T
            assert L[:d-6,:] == R[:d-6,:] == sp.eye(d-6)
            assert (C*R-L*c)%3 == sp.zeros(d,d-6)
            assert (Rev*L-R*(-c.T))%3 == sp.zeros(d,d-6)
            assert JX*L == L*jx and JY*R == R*jy
        old = C,U,V,JX,JY,a,m
        ps = [p for p,_,_ in A+B]
        S = sp.Matrix([[0 if p==q else leg(q,p) for q in ps] for p in ps])
        assert S.T == -S
        rank = sp.polys.matrices.DomainMatrix.from_Matrix(S).convert_to(sp.GF(3)).rank()
        assert rank%2 == 0 and (3**rank-1)//2 >= len(ps)
        print("PASS",d,"original and reflected axes each; uncorrected skew rank",rank)
        print("progression start",a,"step",m)
    assert d == 20


if __name__ == "__main__":
    verify()
