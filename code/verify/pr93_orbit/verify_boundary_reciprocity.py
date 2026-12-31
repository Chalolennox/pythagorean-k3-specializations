"""Two linear representatives for the sextic Jacobi symbol on nP.
AI-assisted with ChatGPT (GPT-6). Python 3.10+, SymPy. No large factorizations.
"""
from math import gcd, isqrt
from sympy import jacobi_symbol as jac
from orbit_sample import F, points
from verify_ruler_isogeny import J, P, mul
from verify_nine_flow import outputs

if not __debug__:
    raise RuntimeError('Assertions required')


def odd(a):
    assert a
    return a//(a & -a)


def check():
    assert [mul(i,P,J,3) for i in (1,2,3)] == [(1,1),(1,2),None]
    assert [mul(i,P,J,7) for i in range(1,7)] == [
        (1,1),(2,2),(0,0),(2,5),(1,6),None]
    assert [mul(i,P,J,11) for i in range(1,6)] == [
        (1,1),(3,9),(3,2),(1,10),None]
    assert 1-30*4-24*16-64 == -7*9**2 and 1-30-24-1 == -54
    candidates = {(a,b) for a in range(-2,3) for b in range(-2,3) if gcd(a,b)==1}
    assert len(candidates)==16
    print('n, eligibility symbol, first and second linear symbols, reversed symbol')
    for n,(x,y) in enumerate(points(36),1):
        t = 1-x
        u,v = t.numerator,t.denominator
        U,V = v-2*u,-v-u
        f = F(t)
        N,L = abs(f),odd(U*V)
        A = 2*u*v*(v*v-u*u)
        assert all(isqrt(m)**2==m for m in (v,v-u))
        assert f%8 == (-1)**n%8 and (-V)%8==(1 if n%2 else 7)
        assert gcd(N,6*abs(A*U*V))==1 and gcd(U*V,11)==1
        epsilon = (-1)**(int(n%2==0)+int(n%3==0))
        assert jac(A,N)==jac(U,N)==jac(V,N)==jac(U,7)==epsilon
        assert jac(-V,3)==(-1)**int(n%3==0)
        if n>1:
            assert jac(-u,N)==1
        assert jac(f,abs(odd(U))) == (1 if U>0 else -1)*epsilon
        assert jac(f,abs(V)) == (-1 if V>0 else 1)*jac(-V,3)
        g,c,R,w,comp = outputs(n,(x-1)/(x+1))
        assert jac(f,abs(L))==c and g*c==w and w*R==comp
        assert jac(U*V,N)==1 and w==(1 if f*U*V>0 else -1)
        if n<=6:
            candidates = {(a,b) for a,b in candidates if jac(a*v+b*u,N)==epsilon}
            print(n,epsilon,jac(U,N),jac(V,N),c)
        if n==5:
            assert N%2851==N%12281==0
            assert all(all(p%j for j in range(2,isqrt(p)+1)) for p in (2851,12281))
            assert [[jac(z,p) for z in (A,U,V)] for p in (2851,12281)] == [
                [-1,1,-1],[1,-1,-1]]
    assert candidates == {(1,-2),(-1,-1)}
    print('Primitive signed coefficient pairs through height 2 surviving 1..6:',sorted(candidates))
    print('Both directions checked at 1..36. Local differences at 5P verified. PASS')


if __name__=='__main__':
    check()
