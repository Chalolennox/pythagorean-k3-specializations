"""Bounded exact integer solver for the selected translated sextic system.
K bounds |X|/48, not the orbit index. Enumerate all a,q with
X=48*a*a*l, q^2=9*a*a+8*l, l=5*a*a mod24.
"""
from math import gcd,isqrt
from time import perf_counter
from sys import argv
from sympy import factorint, jacobi_symbol
from fractions import Fraction
from functools import lru_cache
import csv
import argparse

def ceil_sqrt(n):
    z=isqrt(n)
    return z+(z*z<n)

def solve(K):
    start=perf_counter()
    roots={a: tuple(q for q in range(192) if (q*q-49*a*a)%192==0) for a in range(192) if gcd(a,6)==1}
    checked=0; primitive=0; solutions=[]
    for a in range(1,isqrt(K//5)+1):
        if gcd(a,6)!=1:continue
        A=a*a; L=K//A
        qlo=ceil_sqrt(max(1,9*A-8*L)); qhi=isqrt(9*A+8*L)
        for res in roots[a%192]:
            for q in range(qlo+(res-qlo)%192,qhi+1,192):
                checked+=1
                ell=(q*q-9*A)//8
                assert (q*q-9*A)%8==0 and (ell-5*A)%24==0
                assert ell and abs(A*ell)<=K
                u=8*ell-9*A; v=q*q
                if gcd(u,v)!=1:continue
                primitive+=1
                h2=64*ell*ell+81*A*A;h=isqrt(h2)
                if h*h!=h2:continue
                X=48*A*ell;Y=u*v*h
                assert 6*X==v*v-u*u and Y==u*v*h
                assert u*u+v*v==2*h*h and v-u==2*(3*a)**2
                assert (49*u-31*v)%3456==0 and gcd(v,6)==1
                N0=-(Y*Y+4*X**3)
                assert N0%8==7 and gcd(N0,6)==1 and gcd(X,Y)==1
                assert 54*N0==u**6-30*u**4*v*v-24*u*u*v**4-v**6
                fac=factorint(abs(N0))
                assert all(p>3 for p in fac)
                d=1 if N0>0 else -1;b=1;R=1
                for p,e in fac.items():
                    b*=p**(e//2)
                    if e%2:d*=p
                    else:R*=p
                assert d*b*b==N0
                T=1 if R%4==1 else -1
                W=(-1)**len(fac)*int(jacobi_symbol(u*(u+v),R))
                solutions.append((a,ell,q,h,u,v,X,Y,int(d),int(b),int(R),T,W))
    return checked,primitive,solutions,perf_counter()-start


def norm_solver():
    """Fixed-(X,d) norm equation only; no translated-coordinate constraints."""
    from sympy.solvers.diophantine.diophantine import diop_DN
    for X,d in [(-48,442367),(-48,191),(-240,456671),(-240,55295999),(48,-193)]:
        reps=sorted(set((abs(int(Y)),abs(int(b))) for Y,b in diop_DN(-d,-4*X**3)))
        accepted=[]
        for Y,b in reps:
            if not (b and gcd(X,Y)==gcd(b,6)==1 and Y%9 in (1,8)):continue
            assert Y*Y+4*X**3+d*b*b==0
            R=1
            for p in factorint(b):
                if d%p:R*=p
            accepted.append((Y,b,R,1 if R%4==1 else -1))
        print('relaxed norm solver X,d',X,d,'absolute reps',len(reps),'filtered',accepted)
    unit=diop_DN(193,1)
    assert unit==[(6224323426849,448036604040)]
    print('Pell unit for d=-193:',unit)

@lru_cache(None)
def w(n):
    if n<=4:return [0,1,2,3,-20][n]
    k=n//2
    if n%2:return w(k+2)*w(k)**3-w(k-1)*w(k+1)**3
    return w(k)*(w(k+2)*w(k-1)**2-w(k-2)*w(k+1)**2)//2

def digits(a):
    from math import log10
    a=abs(a)
    if not a:return 1
    k=int((a.bit_length()-1)*log10(2))+1
    while a>=10**k:k+=1
    while a<10**(k-1):k-=1
    return k

def orbit_size(n):
    B=w(n)**2;A=B-w(n-1)*w(n+1)
    u,v=A-2*B,A
    g=gcd(u,v);u,v=u//g,v//g
    if v<0:u,v=-u,-v
    assert (49*u-31*v)%3456==0
    q=isqrt(v);r=isqrt((v-u)//2);h=isqrt((u*u+v*v)//2)
    assert q*q==v and 2*r*r==v-u and 2*h*h==u*u+v*v
    X=(v*v-u*u)//6;Y=u*v*h
    assert 6*X==v*v-u*u and gcd(X,Y)==1
    print('actual orbit n=',n,'digits(v,X,Y)=',digits(v),digits(X),digits(Y),'sign(X)=',1 if X>0 else -1)

def xy(n,m):
    def dbl(P):
        x,z=P;return (x*x-2*z*z)**2%m,4*x*z*(x*x-2*x*z+2*z*z)%m
    def diff(P,Q):
        x,z=P;y,w=Q;return (x*y-2*z*w)**2%m,(x*w-y*z)**2%m
    P,Q=(1,0),(1,1)
    for c in bin(n)[2:]:
        C=diff(P,Q);P,Q=(dbl(P),C) if c=='0' else (C,dbl(Q))
    return P

def truncated_from_csv(path):
    """CSV must be complete all-translated inert scan through 1m (not selected-step scan)."""
    from collections import defaultdict
    rows=defaultdict(list)
    with open(path) as file:
        for z in csv.DictReader(file):
            p,r,k=map(int,(z['p'],z['r'],z['k_mod_r']))
            rows[p].append((r,k))
    assert len(rows)==4824 and sum(map(len,rows.values()))==13266
    for n in [3,867,1731,2595,3459]:
        active=[]
        for p,rs in rows.items():
            if not any(n%r==k for r,k in rs):continue
            for e in range(1,20):
                m=p**(e+1);x,z=xy(n,m);t=(1-2*z*pow(x,-1,m))%m
                D=t**6-30*t**4-24*t*t-1
                assert D%p==0
                if D%m:break
            else:raise Exception('depth cap')
            active.append((p,e))
        print('actual n',n,'inert hits through 1m',active,'truncated T',(-1)**sum(e%2==0 for p,e in active))

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('K',nargs='*',type=int)
    parser.add_argument('--norm',action='store_true')
    parser.add_argument('--orbit',action='store_true')
    parser.add_argument('--cutoff-csv')
    args=parser.parse_args()
    for K in args.K or ([] if args.norm or args.orbit or args.cutoff_csv else [10**3,10**6,10**9,10**12,10**14]):
        checked,primitive,sol,seconds=solve(K)
        print('K=',K,'q candidates=',checked,'primitive=',primitive,'solutions=',len(sol),'seconds=',round(seconds,3),flush=True)
        for item in sol:print('a,ell,q,h,u,v,X,Y,d,b,R,T,W=',item,flush=True)
    if args.norm:norm_solver()
    if args.orbit:
        for n in [3,867]:orbit_size(n)
    if args.cutoff_csv:truncated_from_csv(args.cutoff_csv)
