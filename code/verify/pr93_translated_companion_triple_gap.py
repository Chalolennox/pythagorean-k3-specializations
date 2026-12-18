"""Verify finite inputs of the translated-branch triple-gap theorem.
Run beside pr93_direct_nodal_companion.py; standard library only.
The perturbation scan is a reproducibility check, not the proof of
local congruence stability (see the accompanying research note).
"""
from fractions import Fraction as Q
from math import gcd, lcm, prod, isqrt
from pr93_direct_nodal_companion import (
    add, vp, unit, m1, minimize_short, invariants, kodaira, sign_wild
)

P = (Q(1), Q(1))
T = (Q(0), Q(0))
p0 = 767397887
r = 47965488
ell = 12930364
M = 864


def local(t, p):
    A = (1-t*t)/(1+t*t)
    B = 2*t/(1+t*t)
    x = 144-6*B/A
    d = x**3+4*A*x-8*B
    q = (p if vp(d,p)%2 else 1)*unit(d,p,8 if p==2 else 3)
    E = [minimize_short(4*A*z*z,-8*B*z**3,p) for z in (1,q)]
    w = [sign_wild(e,p) for e in E]
    h = m1(unit(d,2,4)) if p==2 else (-1 if vp(d,3)%2 else 1)
    profiles = [(kodaira(e,p), *(vp(a,p) for a in invariants(e)[-3:]))
                for e in E]
    return prod(w)*h, q, w, profiles


def add_mod(R, S):
    if R is None: return S
    if S is None: return R
    x,y=R; X,Y=S
    if x==X:
        if (y+Y)%p0==0: return None
        m=(3*x*x-4*x+2)*pow(2*y,-1,p0)%p0
    else:
        m=(Y-y)*pow(X-x,-1,p0)%p0
    z=(m*m+2-x-X)%p0
    return z,(m*(x-z)-y)%p0


def mul_mod(n):
    R=None; S=(1,1)
    while n:
        if n&1: R=add_mod(R,S)
        S=add_mod(S,S)
        n//=2
    return R


def verify():
    # Exact orbit anchors and formal depths.
    R=None; points=[]
    for n in range(1,5):
        R=add(R,P); points.append(R)
    assert vp(-points[1][0]/points[1][1],2)==1
    assert vp(-points[2][0]/points[2][1],3)==1
    ts=[]; checks=0
    for i,R in enumerate(points[1:],2):
        S=add(R,T)
        assert vp(S[0],2)>=1 and vp(S[1],2)>=1
        assert all(vp(a,3)>=0 for a in S)
        ts.append(1-S[0])
    assert ts==[Q(-7),Q(31,49),Q(161,961)]
    for i,t in enumerate(ts,2):
        for p,K,expected in [(2,7,1),(3,3,(-1 if i==3 else 1))]:
            C,q,w,profiles=local(t,p)
            assert C==expected
            print(i,p,C,q,w,profiles)
            for k in range(-50,51):
                for v in (1,5,7):
                    assert local(t+Q(k*p**K,v),p)[0]==C
                    checks+=1
    # Exact order and exceptional residue inputs inherited from the full
    # transfer note, independently checked here for the translated branch.
    assert all(p0%d for d in range(2,isqrt(p0)+1))
    assert r==16*3*23**2*1889
    assert all(1889%d for d in range(2,44))
    assert mul_mod(r) is None
    assert all(mul_mod(r//q) is not None for q in (2,3,23,1889))
    assert mul_mod(r//2)==(0,0)
    assert mul_mod(ell)==(47990125,225811493)
    exceptions={(ell-r//2)%r,(-ell-r//2)%r}
    g=gcd(M,r)
    assert g==48 and {e%g for e in exceptions}=={4,44}
    compatible=[(j,e) for j in range(3) for e in exceptions if (e-(2+j))%g==0]
    assert len(compatible)==1 and compatible[0][0]==2
    L=lcm(M,r); assert L==863378784
    print("M",M,"lcm",L,"exception-compatible pairs",compatible)
    # Real interval: if x in [1/1000,1/25], bound |y| between
    # 43/1000 and 283/1000, and both neighbor x values outside
    # the two negative-d x intervals (0,0.042), (2,2.042).
    lo=Q(1,1000); hi=Q(1,25); ylo=Q(43,1000); yhi=Q(283,1000)
    assert lo*(2-2*hi)>ylo*ylo and 2*hi<yhi*yhi
    small_lower=(1-yhi)**2+1-hi
    small_upper=(1-ylo)**2/(1-hi)**2+1-lo
    large_lower=(1+ylo)**2+1-hi
    assert small_lower>Q(42,1000) and small_upper<2
    assert large_lower>Q(2042,1000)
    assert hi<Q(42,1000)
    print("real bounds",small_lower,small_upper,large_lower)
    print("local perturbation checks", checks, "PASS")
    # Elementary integral lower bound for mu: substitute x=s^2.
    # Numerator > (7/5)*(1/5-4/125); denominator < 11/2.
    assert Q(7,5)*(Q(1,5)-Q(4,125))/Q(11,2)>Q(1,24)
    assert Q(1,24)*(Q(1,M)-Q(1,L))>Q(1,21000)
    print("density certificate: mu*(1/%d - 1/%d) > 1/21000"%(M,L))
    print("PASS (finite certificate; proof in accompanying note)")


if __name__=='__main__':
    verify()
