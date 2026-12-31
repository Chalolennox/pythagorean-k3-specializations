"""Exact anchored addition tests for both sextic square corrections.
Run python code/verify/pr93_anchored_addition.py [cutoff].
Uses ordinary modular differential addition on J; no orbit-height
factorizations or precomputed prime hit list.
"""
from math import isqrt
import sys
from pr93_mordell_bounded_solver import xy

def primes(B):
    s=bytearray(b'\x01')*(B+1)
    s[:2]=b'\0\0'
    for p in range(2,isqrt(B)+1):
        if s[p]:
            s[p*p:B+1:p]=b'\0'*((B-p*p)//p+1)
    return [p for p in range(5,B+1) if s[p]]

def F(k,m,p):
    x,z=xy(864*k+3,m)
    assert x%p or z%p
    if x%p==0:
        # The translated parameter is at infinity mod p.
        # The homogeneous sextic is a unit there.
        return None,None
    t=(1-2*z*pow(x,-1,m))%m
    return t,(t**6-30*t**4-24*t*t-1)%m

def local_certificates():
    for p,r,k,expected,tt,eligible in [
        (23,5,96,7935,18,False),
        (83,13,1142,282449,18,True),
    ]:
        # r is prime, so nonidentity of the step and identity of r steps
        # certify the exact reduction order.
        x,z=xy(864,p)
        assert z%p
        x,z=xy(864*r,p**3)
        assert x%p and z%(p*p)==0 and z%p**3
        t,f=F(k,p**3,p)
        assert t%p==tt and f==expected and f%(p*p)==0 and f%p**3
        derivative=(6*t**5-120*t**3-48*t)%p
        xx=(1-t)%p
        yy2=xx*(xx*xx-2*xx+2)%p
        assert derivative and yy2
        assert (pow(2*t*(1-t*t)%p,(p-1)//2,p)==1)==eligible
        print('local p,r,k,step x:z,t,D mod p^3,Dprime,y^2,eligible',
              p,r,k,(x,z),t,f,derivative,yy2,eligible)
    # First doubling tests at p=83.
    assert F(571,83**2,83)[1]==830
    assert F(1142,83**3,83)[1]==282449
    assert F(774,83**2,83)[1]==4990
    assert F(1548,83**3,83)[1]==427118

def corrections(k,ps):
    inert=[];orig=[];all_even=[]
    for p in ps:
        t,f=F(k,p,p)
        if f!=0:continue
        chi=pow(2*t*(1-t*t)%p,(p-1)//2,p)
        assert chi in (1,p-1)
        e=1
        while F(k,p**(e+1),p)[1]==0:e+=1
        if e%2==0:
            all_even.append((p,e))
            if p%4==3:inert.append((p,e))
            if chi==1:orig.append((p,e))
    return all_even,inert,orig,(-1)**len(inert),(-1)**len(orig)

if __name__=='__main__':
    local_certificates()
    B=int(sys.argv[1]) if len(sys.argv)>1 else 10**6
    ps=primes(B)
    out={}
    for k in [48,96,571,1142,774,1548,93936]:
        out[k]=corrections(k,ps)
        print('k, all even, inert, eligible, T_B, E_B',k,*out[k],flush=True)
    if B==10**6:
        for k in [48,571,774]:
            assert out[k]==([],[],[],1,1)
        assert out[96]==([(23,2)],[(23,2)],[],-1,1)
        assert out[93936]==([(23,2),(83,2)],[(23,2),(83,2)],[(83,2)],1,-1)
        for k in [1142,1548]:
            assert out[k]==([(83,2)],[(83,2)],[(83,2)],-1,-1)
