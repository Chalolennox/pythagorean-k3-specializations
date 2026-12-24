"""Direct local root numbers of the nodal companion, through 9 on both orbits.

Run: python code/verify/pr93_direct_nodal_companion.py data/factorizations.json

Standard library only. This finite-sample implementation uses exact rational
Weierstrass changes, Tate reduction and the restricted local root-number
tables at 2 and 3, checked against the independently published PARI tables:
https://pari.math.u-bordeaux.fr/lcov-report/basemath/elliptic.c.gcov.html
(ellrootno_2, ellrootno_3, ellrootno_p). Not a general-purpose root-number
engine. Every unsupported wild reduction case raises an exception. Archived
factor primalities are assumed, but factor support and products are checked.
No transfer relation is used to calculate either curve's root number.
"""
from fractions import Fraction as Q
from itertools import product
from math import gcd, isqrt, prod
import json, sys
INF=1000000
def vp(x,p):
    x=Q(x)
    if not x: return INF
    def count(n):
        k=0
        while n%p==0: n//=p; k+=1
        return k
    return count(x.numerator)-count(x.denominator)
def pp(p,k): return Q(p)**k
def mod(x,m):
    x=Q(x)
    return x.numerator*pow(x.denominator,-1,m)%m
def unit(x,p,m):
    return mod(Q(x)/pp(p,vp(x,p)),m) if x else 0
def invariants(E):
    a1,a2,a3,a4,a6=E
    b2=a1*a1+4*a2; b4=a1*a3+2*a4; b6=a3*a3+4*a6
    b8=a1*a1*a6+4*a2*a6-a1*a3*a4+a2*a3*a3-a4*a4
    c4=b2*b2-24*b4; c6=-b2**3+36*b2*b4-216*b6
    D=-b2*b2*b8-8*b4**3-27*b6*b6+9*b2*b4*b6
    assert c4**3-c6*c6==1728*D
    return b2,b4,b6,b8,c4,c6,D
def change(E,u=1,r=0,s=0,t=0):
    a1,a2,a3,a4,a6=E
    return tuple(Q(x)/u**i for x,i in zip(
        (a1+2*s,a2-s*a1+3*r-s*s,a3+r*a1+2*t,
         a4-s*a3+2*r*a2-(t+r*s)*a1+3*r*r-2*s*t,
         a6+r*a4+r*r*a2+r**3-t*a3-r*t*a1-t*t),
        (1,2,3,4,6)))
def minimize_short(a4,a6,p):
    k=min(vp(a4,p)//4,vp(a6,p)//6)
    E=change((0,0,0,a4,a6),pp(p,k))
    assert all(vp(a,p)>=0 for a in E)
    if p>=5: return E
    while vp(invariants(E)[-1],p)>=12:
        for r,s,t in product(range(p*p),range(p),range(p**3)):
            C=change(E,p,r,s,t)
            if all(vp(a,p)>=0 for a in C):
                E=C
                break
        else: break
    return E
def kodaira(E,p):
    b2,b4,b6,b8,c4,c6,D=invariants(E); vd=vp(D,p)
    if vd==0: return 1
    if vp(b2,p)==0: return 4+vd
    a1,a2,a3,a4,a6=E
    if p==2:
        r=mod(a4,2); s=mod(a2,2); t=mod(a6,2)
        if r: t=(s+t)%2; s=(s+1)%2
    else:
        r=-mod(b6,3); s=mod(a1,3); t=mod(a3+r*s,3)
    E=change(E,r=r,s=s,t=t)
    assert all(vp(a,p)>=1 for a in E)
    a1,a2,a3,a4,a6=E
    b2,b4,b6,b8,*_=invariants(E)
    if vp(a6,p)<2: return 2
    if vp(b8,p)<3: return 3
    if vp(b6,p)<3: return 4
    if vp(a6,p)<3:
        E=change(E,t=2 if p==2 else mod(a3,9))
    a1,a2,a3,a4,a6=E
    assert vp(a3,p)>=2 and vp(a4,p)>=2 and vp(a6,p)>=3
    c2,c1,c0=[mod(a/pp(p,i),p) for a,i in [(a2,1),(a4,2),(a6,3)]]
    repeated=[r for r in range(p) if (r**3+c2*r*r+c1*r+c0)%p==0 and (3*r*r+2*c2*r+c1)%p==0]
    if not repeated: return -1
    assert len(repeated)==1
    r=repeated[0]
    E=change(E,r=r*p)
    a1,a2,a3,a4,a6=E
    assert vp(a3,p)>=2 and vp(a4,p)>=3 and vp(a6,p)>=4
    triple=(3*r+c2)%p==0
    def double_quad(a,b,c):
        return [r for r in range(p) if (a*r*r+b*r+c)%p==0 and (2*a*r+b)%p==0]
    if triple:
        b=mod(a3/pp(p,2),p); c=-mod(a6/pp(p,4),p)
        rr=double_quad(1,b,c)
        if not rr: return -4
        E=change(E,t=rr[0]*p*p)
        return -3 if vp(E[3],p)<4 else -2
    # I_n*: alternate between y and x translations.
    k=2; j=4; n=1
    while n<=vd:
        a1,a2,a3,a4,a6=E
        rr=double_quad(1,mod(a3/pp(p,k),p),-mod(a6/pp(p,j),p))
        if not rr: return -4-n
        E=change(E,t=rr[0]*p**k)
        k+=1; j+=1; n+=1
        a1,a2,a3,a4,a6=E
        rr=double_quad(c2,mod(a4/pp(p,k),p),mod(a6/pp(p,j),p))
        if not rr: return -4-n
        E=change(E,r=rr[0]*p**(k-1))
        j+=1; n+=1
    raise ValueError('Tate algorithm did not terminate')
def add(R,S):
    if R is None: return S
    if S is None: return R
    x,y=R; X,Y=S
    if x==X:
        if y==-Y:return None
        m=(3*x*x-4*x+2)/(2*y)
    else:m=(Y-y)/(X-x)
    z=m*m+2-x-X
    return z,m*(x-z)-y
def rows():
    R=None; P=(Q(1),Q(1)); T=(Q(0),Q(0))
    for n in range(1,10):
        R=add(R,P)
        for branch,S in [('nP',R),('nP+T',add(R,T))]:
            t=1-S[0]; u,v=t.numerator,t.denominator
            A=(1-t*t)/(1+t*t); B=2*t/(1+t*t)
            d=None if not A else (144-6*B/A)**3+4*A*(144-6*B/A)-8*B
            yield n,branch,u,v,A,B,d
def inspect():
    for n,branch,u,v,A,B,d in rows():
        for name,tw in [('E',Q(1)),('V',d)]:
            if tw is None: continue
            items=[]
            for p in (2,3):
                E=minimize_short(4*A*tw**2,-8*B*tw**3,p)
                *_,c4,c6,D=invariants(E)
                kod=kodaira(E,p)
                items.append((kod,min(vp(c4,p),12),min(vp(c6,p),12),vp(D,p),unit(c4,p,64 if p==2 else 81),unit(c6,p,64 if p==2 else 81),unit(D,p,64 if p==2 else 81)))
            print(n,branch,name,'b square',isqrt((u*u+v*v)//(1 if branch=='nP' else 2))**2==(u*u+v*v)//(1 if branch=='nP' else 2),*items)
def chi(a,p):
    a=mod(a,p)
    if a==0: return 0
    return 1 if pow(a,(p-1)//2,p)==1 else -1
def m1(a):
    assert a%2
    return 1 if a%4==1 else -1
def sign_wild(E,p):
    *_,c4,c6,D=invariants(E)
    k=kodaira(E,p)
    v4=vp(c4,p) if c4 else 12
    v6=vp(c6,p) if c6 else 12
    vd=vp(D,p)
    m=64 if p==2 else 81
    u,v=unit(c4,p,m),unit(c6,p,m)
    # Restricted local root number table: every other case fails explicitly.
    if k==1: return 1
    if p==2:
        if k==-7 and (vd==12 or v4==6):
            y=(u+v*2**(v6-8))%16
            return 1 if y in ((9,13) if v6==10 else (9,5)) else -1
        if k==-6 and vd==12: return 1 if v6==10 else -1
        if k==-1 and vd==10 and v4>6: return m1(v)
        if k==2 and vd==4 and v4>5: return -1
        if k==4: return -1
    else:
        if k in (3,-3): return 1
        if k==-1: return -1
        if k in (2,-4):
            n2={4:3,5:4}.get(vd%6,2 if v6%3==1 else 1)
            r=v%9
            if k==2:
                return {1:1 if r in (4,7,8) else -1,2:-chi(u,3)*chi(v,3),3:1,4:-chi(v,3)}[n2]
            if k==-4:
                return {1:1 if r in ((4,8) if v4==4 else (1,2)) else -1,2:-chi(v,3),3:1 if r in (2,7) else -1,4:chi(v,3)}[n2]
    raise ValueError(('unimplemented wild case',p,k,v4,v6,vd))
def tame(a4,a6,p):
    E=minimize_short(a4,a6,p)
    *_,c4,c6,D=invariants(E)
    vd=vp(D,p); v4=vp(c4,p)
    if vd==0:return 1
    if v4==0: return -chi(-c6,p)
    if 3*v4<vd:return chi(-1,p)
    e=12//gcd(12,vd)
    return chi(-2 if e==4 else -3 if e%2 else -1,p)
def strip(x,p):
    while x%p==0: x//=p
    return x
def run(path):
    archive={(e['n'],e['orbit']):e for e in json.load(open(path))['entries'] if e['n']<=9}
    original={'nP':[1,-1,-1,-1,-1,1,1,-1,1],'nP+T':[None,1,-1,-1,-1,-1,1,-1,1]}
    out={}
    print("n branch E2 E3 EF Erest E V2 V3 VF Vrest V E*V")
    for n,branch,u,v,A,B,d in rows():
        if d is None:
            print(n,branch,"undefined companion"); continue
        b=u*u+v*v
        r=b if branch=='nP' else b//2
        assert isqrt(r)**2==r and (b==r if branch=='nP' else b==2*r)
        F=u**6-30*u**4*v**2-24*u*u*v**4-v**6
        assert invariants((0,0,0,4*A,-8*B))[-1]==Q(4096*F,b**3)
        N=strip(strip(abs(F),2),3)
        if n==1: assert N==1; primes=[]
        else:
            entry=archive[n,branch]
            assert entry['status']=='complete' and int(entry['N'])==N
            primes=sorted(set(map(int,entry['primes'])))
            for p in primes:
                assert p>=5 and N%p==0 and gcd(b,p)==1
                N=strip(N,p)
            assert N==1
        totals=[]
        for tw in (Q(1),d):
            a4,a6=4*A*tw**2,-8*B*tw**3
            s2,s3=[sign_wild(minimize_short(a4,a6,p),p) for p in (2,3)]
            sf=prod(tame(a4,a6,p) for p in primes)
            # For p|b the square (or twice-square) property means even v_p(b)
            # at all odd p, so minimal discriminant exponent 0 or 6 and
            # p=1 mod 4 imply local sign +1 for both E and V.
            # At other primes outside F, root sign is chi_4(p) iff v_p(tw)
            # is odd. Removing 2,3 and primes of F from |num(tw)|*den(tw)
            # thus evaluates this product exactly without factoring tw.
            q=abs(tw.numerator)*tw.denominator
            for p in [2,3]+primes: q=strip(q,p)
            sr=m1(q)
            W=-s2*s3*sf*sr
            totals.extend([s2,s3,sf,sr,W])
        assert totals[4]==original[branch][n-1], (n,branch,totals)
        print(n,branch,*totals,totals[4]*totals[9])
        out[n,branch]=tuple(totals)
        # After independent calculation only, check the three-prime transfer.
        # Exceptional P is absent in these archives, so its correction is +1.
        assert 767397887 not in primes
        C2=totals[0]*totals[5]*m1(unit(d,2,4))
        C3=totals[1]*totals[6]*(-1 if vp(d,3)%2 else 1)
        assert totals[4]*totals[9]==(1 if d>0 else -1)*C2*C3
    print("PASS: original archived signs reproduced at all 17 defined companions")
    print("First-branch predicted V:",[1,1,-1,1,1,-1,1,1,1])
    print("First-branch direct V:",[out[n,'nP'][9] for n in range(1,10)])
    assert [out[n,'nP'][9] for n in range(1,10)]==[1,1,-1,1,1,-1,1,1,1]
    print("PASS: first-branch transfer cross-check")
    print("PASS: universal three-prime transfer checked on all 17 defined pairs")
    for branch,indices in [('nP',range(1,10)),('nP+T',range(2,10))]:
        signs=[out[n,branch][9] for n in indices]
        print(branch, "V",signs,"positive",sum(s==1 for s in signs),"/",len(signs))
if __name__=='__main__': run(sys.argv[1])
