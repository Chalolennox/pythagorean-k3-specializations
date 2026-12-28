#!/usr/bin/env python3
"""Certify full candidate m-division translations and independent eligibility
for powers of two m over k(J[m],2^-1 P), with finite degree-one witnesses.
Requires Python 3 and SymPy. No large integer factorization.
Mathematical inputs: F.57(g) transitivity of the 12 candidates, standard
halving formula on a curve with full rational 2-torsion, Nakayama for finite
2-primary translation groups. See accompanying proof in conversation.
"""
from sympy import primerange, sqrt_mod, ZZ
from sympy.polys.galoistools import gf_gcd, gf_pow_mod, gf_sub, gf_factor
from math import isqrt
from itertools import product

P=(1,1)
def chi(a,p):
    a%=p; v=pow(a,(p-1)//2,p)
    return -1 if v==p-1 else v

def add(A,B,p):
    if A is None:return B
    if B is None:return A
    x,y=A;u,v=B
    if x==u:
        if (y+v)%p==0:return None
        s=(3*x*x-4*x+2)*pow(2*y,-1,p)%p
    else:s=(v-y)*pow(u-x,-1,p)%p
    w=(s*s+2-x-u)%p
    return w,(s*(x-w)-y)%p

def mul(A,n,p):
    B=None
    while n:
        if n&1:B=add(A,B,p)
        A=add(A,A,p);n>>=1
    return B

def halves(Q,es,p):
    if Q is None:return {None,*((e,0) for e in es)}
    x,y=Q;choices=[sqrt_mod((x-e)%p,p,all_roots=True) for e in es]
    if any(not c for c in choices):return set()
    out=set()
    for r,s,t in product(*choices):
        if (r*s*t+y)%p:continue
        S=(r*s+s*t+t*r)%p
        V=((x+S)%p,(-y-(r+s+t)*S)%p)
        assert mul(V,2,p)==Q,(p,Q,V)
        out.add(V)
    assert len(out)==4,(p,Q,out)
    return out

def split_level(m,p,i):
    es=(0,(1+i)%p,(1-i)%p)
    # If a rational torsion basis lifts at every stage, all m-torsion is rational.
    basis=[(es[0],0),(es[1],0)]; Q=P
    k=2
    while k<m:
        new=[]
        for R in basis:
            H=halves(R,es,p)
            if not H:return False
            new.append(min(H))
        basis=new;k*=2
    for R in basis:assert mul(R,m,p) is None and mul(R,m//2,p) is not None
    assert mul(basis[0],m//2,p)!=mul(basis[1],m//2,p)
    H=halves(P,es,p)
    if not H:return False
    assert all(mul(R,2,p)==P for R in H)
    return True

def roots(p):
    D=[a%p for a in (1,0,-30,0,-24,0,-1)]
    h=gf_gcd(D,gf_sub(gf_pow_mod([1,0],p,D,p,ZZ),[1,0],p,ZZ),p,ZZ)
    if len(h)<=1:return []
    ans=[]
    for f,_ in gf_factor(h,p,ZZ)[1]:
        assert len(f)==2
        t=(-int(f[1])*pow(int(f[0]),-1,p))%p
        x=(1-t)%p
        for y in sqrt_mod(x*(x*x-2*x+2)%p,p,all_roots=True):
            assert (t**6-30*t**4-24*t*t-1)%p==0
            if y and (6*t**5-120*t**3-48*t)%p:ans.append((x,int(y)))
    return ans

def certificate(m,bound):
    span={0};rows=[];split=0
    for p0 in primerange(5,bound+1):
        p=int(p0)
        if p%max(4,m)!=1 or p==23:continue
        ii=sqrt_mod(-1,p)
        if not split_level(m,p,int(ii)):continue
        split+=1
        for x,y in roots(p):
            t=1-x;g=2*t*(1-t*t)%p
            for i in (int(ii),p-int(ii)):
                vals=(x,(x-1-i)%p,g); cs=tuple(chi(v,p) for v in vals)
                if 0 in cs:continue
                b=sum((c==-1)<<j for j,c in enumerate(cs))
                if b not in span:
                    rows.append((p,i,x,y,vals,cs,b));span|={v^b for v in span}
                    if len(span)==8:break
            if len(span)==8:break
        if len(span)==8:break
    print('m=',m,'split primes tested=',split,'rank=',(len(span).bit_length()-1),flush=True)
    for row in rows:print(*row,flush=True)
    if len(span)==8: print('PASS all seven square products excluded; full m-division and character independent.',flush=True)
    else:print('INCOMPLETE: no assertion of containment or independence.',flush=True)
    return len(span)==8

if __name__=='__main__':
    import argparse
    a=argparse.ArgumentParser(description=__doc__);a.add_argument('--bound',type=int,default=200000);a.add_argument('--levels',type=int,nargs='+',default=[2,4,8]);args=a.parse_args()
    for m in args.levels:
        assert m>=2 and m&(m-1)==0
        certificate(m,args.bound)
