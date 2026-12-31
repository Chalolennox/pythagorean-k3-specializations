"""Check the nested 3-modular matrices and the local witnesses.
Python 3.10+, SymPy, assertions. AI-assisted with ChatGPT.
"""
import sympy as sp
from orbit_local import xcoord
from verify_inverse_block_growth import A8, B8, leg, progression, check

if not __debug__:
    raise RuntimeError("Enable assertions")

H = sp.Matrix([[1,1],[1,-1]])
K = sp.Matrix([[0,-1],[1,0]])


def signed(indices, signs, n):
    assert sorted(indices) == list(range(len(indices))) and len(signs)==len(indices)
    P = sp.eye(n)
    for i,j in enumerate(indices):
        P[i,i] = 0
        P[i,j] = signs[i]
    assert P*P.T == sp.eye(n)
    return P


def stage(m):
    n = 2*m
    if m == 1:
        U,V = sp.diag(1,-1),sp.eye(2)
    else:
        U = signed([0,1,4,7,5,3,6,2], [1,-1,-1,1,1,-1,-1,1],n)
        V = signed([0,2,4,1,6,7,5,3], [1,1,-1,1,1,1,1,-1],n)
    C = U*sp.kronecker_product(sp.ones(m)-2*sp.eye(m),H)*V.T
    J = sp.kronecker_product(sp.eye(m),K)
    A,B = -U*J*U.T,V*J*V.T
    assert A*A == B*B == -sp.eye(n) and C*B == A*C
    assert set(C)=={-1,1} and (C*C.T+sp.eye(n))%3 == sp.zeros(n)
    return C,U,V,A,B


def local_data():
    z = sp.Symbol('z')
    F = z**6-30*z**4-24*z**2-1
    assert sp.discriminant(F,z) == 2**6*3**18*23**2
    assert [abs(sp.resultant(F,g,z)) for g in (z,1-z,1+z,1+z*z)] == [1,54,54,64]
    progression(A8,B8)
    for p,r,h in A8+B8:
        assert p not in (2,3,23,767397887)
        x,v = xcoord(h,p)
        t = (1-x*pow(v,-1,p))%p
        assert leg(1-t,p) == leg(1+t*t,p) == 1
        assert leg(2*t*(1-t*t),p) == (1 if (p,r,h) in A8 else -1)


if __name__ == "__main__":
    local_data()
    old = None
    for m in range(1,17,3):
        C,U,V,A,B = stage(m)
        if m==1:
            assert C == sp.Matrix([[-1,-1],[1,-1]])
        if m==4:
            assert C == sp.Matrix(check(A8,B8))
        if old is not None:
            c,u,v,a,b = old
            n = c.rows
            E = sp.eye(n).col_join(sp.eye(n)[:2,:].col_join(
                sp.eye(n)[:2,:]).col_join(sp.eye(n)[:2,:]))
            L,R = U*E*u.T,V*E*v.T
            assert (C*R-L*c)%3 == sp.zeros(n+6,n)
            assert (C.T*L-R*c.T)%3 == sp.zeros(n+6,n)
            assert A*L == L*a and B*R == R*b
            if m==4:
                assert C.extract([0,1],[0,3]) == c
            else:
                assert C[:n,:n] == c and L[:n,:] == R[:n,:] == sp.eye(n)
        old = C,U,V,A,B
        print("PASS",2*m)
