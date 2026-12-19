"""Exact variable-gap combined-support envelopes, no factorization.
Optionally replay the fixed-cutoff million-index matching diagnostic.
"""
from fractions import Fraction as F
from math import gcd,lcm
from itertools import product
import sympy as s
x,w,t=s.symbols('x w t')
D=t**6-30*t**4-24*t*t-1
H=46647*t**8+11663*t**7-92304*t**6-11634*t**5-54*t**4-11640*t**3+92376*t*t+11665*t-46665
polys={'D':s.Poly(D.subs(t,1-x),x),'H':s.Poly(H.subs(t,1-x),x),'U':s.Poly(2-x,x)}
for name,f in [('D',D),('H',H)]:
    p=s.Poly(f,t);h=(1-t)*(1+t*t)
    assert p.is_irreducible
    norm=s.resultant(p,s.Poly(h,t))/p.LC()**3
    print(name,'norm=',norm)
    assert not (norm>0 and s.integer_nthroot(int(s.numer(norm)),2)[1] and s.integer_nthroot(int(s.denom(norm)),2)[1])
P=(F(1),F(1));pts=[None,P]
for n in range(2,25):
    a,b=pts[-1]
    m=(3*a*a-4*a+2)/(2*b) if n==2 else (1-b)/(1-a)
    z=m*m+1-a;pts.append((z,m*(a-z)-b))
vals={}
for n in range(1,25):
    a,b=pts[n];u,v=a.numerator,a.denominator
    vals[n]={name:sum(int(c)*u**(f.degree()-i)*v**i for i,c in enumerate(f.all_coeffs())) for name,f in polys.items()}
checks=0
for k in [1,2,3,4,5,8,12]:
    a=pts[k][0];A,B=a.numerator,a.denominator
    q=(B*x-A)**2*w*w-2*((B*x+A)*(A*x+2*B)-4*A*B*x)*w+(A*x-2*B)**2
    env={}
    for j,l in product(polys,repeat=2):
        f,g=polys[j],polys[l]
        r=s.resultant(q,g.as_expr().subs(x,w),w)
        e=int(s.resultant(f.as_expr(),r,x))
        if j==l=='U' and k==2:
            assert e==0;continue
        assert e!=0,(k,j,l)
        env[j,l]=abs(e)
        for n in range(1,25-k):
            z=gcd(vals[n][j],vals[n+k][l])
            while (d:=gcd(z,e))>1:z//=d
            assert z==1,(n,k,j,l,z)
            checks+=1
    print(k,'envelope bits',{''.join(key):e.bit_length() for key,e in env.items()})
assert checks==1175
print('checks',checks)
# Real-arc containment and exact rational displacement enclosures.
# Archived certified bounds on theta and arc endpoints, not new quadrature.
lo=F(295679873525343671087845236259204206,10**36)
hi=F(295679873525343671087845236259204208,10**36)
arcs=[(F('.201'),F('.205')),(F('.464'),F('.536')),(F('.795'),F('.799'))]
for a,b in arcs:
    for c,d in arcs:
        for j in [-1,0,1]:
            assert b<=c+F('.48')+j or a>=d+F('.52')+j
for T,k in [(6,120),(8,3360),(12,55440)]:
    assert k%lcm(*range(1,T+1))==0
    z=(k*lo)//1
    assert F('.48')<k*lo-z<=k*hi-z<F('.52')
print('Real half-return interval and three gap certificates PASS')
if __name__=='__main__':
    import sys
    if len(sys.argv)==4:
        import pandas as pd
        import numpy as np
        d=pd.read_csv(sys.argv[1]);n=d.n.to_numpy();g=d.real_sign_d.to_numpy()
        w=d.original_sign_p_le_999983.to_numpy();v=d.companion_sign_p_le_999983.to_numpy()
        assert len(n)==1000000 and (n==np.arange(1,len(n)+1)).all() and (v==w*d.fourth_sign).all()
        rows=pd.concat([pd.read_csv(sys.argv[2]),pd.read_csv(sys.argv[3])])
        rows=rows[rows.p<=999983];assert len(rows)==11894
        check=np.ones(len(n),dtype=np.int8)
        for p,r,j,c in rows.itertuples(index=False,name=None):check[j-1::r]*=-1
        assert (check==w).all()
        for T,k in [(6,120),(8,3360),(12,55440)]:
            ix=np.flatnonzero((n[:-k]%2==1)&(g[:-k]==-1));j=ix+k
            assert (g[j]==1).all() and not np.intersect1d(ix,j).size
            frozen=rows[rows.r.map(lambda r:k%r==0)]
            assert (rows[rows.r<=T].r.map(lambda r:k%r==0)).all()
            agree=w[ix]==w[j];pos=(v[ix]==1)|(v[j]==1);both=(v[ix]==1)&(v[j]==1)
            assert (v[ix]*v[j]==-w[ix]*w[j]).all()
            print(T,k,len(ix),int(agree.sum()),int((~agree).sum()),int(both.sum()),int((~pos).sum()),frozen.p.nunique())
