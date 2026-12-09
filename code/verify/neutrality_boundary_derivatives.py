"""Run: python neutrality_boundary_derivatives.py quotient_tail.csv
Input the certified quotient rows produced by neutrality_quotient_tail.cpp.
Local weights are integers; log derivatives and damping values rounded.
"""
import csv,math,sys,collections
from math import gcd,log,fsum
from functools import lru_cache
@lru_cache(None)
def factors(n):
    out=[];p=2
    while p*p<=n:
        if n%p==0:
            a=0
            while n%p==0:n//=p;a+=1
            out.append((p,a))
        p+=1 if p==2 else 2
    if n>1:out.append((n,1))
    return tuple(out)
def weight(q,m,b):
    p,N,d,I,x,y,e0,e1,cyclic,e,f,a,j0,i0,j1,i1=q
    m=gcd(m,I);order=(e0,e1)[b]
    if cyclic:return m if (I//m)%order==0 else 0
    j,i=(j0,i0) if b==0 else (j1,i1)
    h=gcd(e*f,e*m,f*m,a*m,m*m)
    return h if gcd(h,e*i,-a*i-f*j,m*i,m*j)==h else 0
rows=[tuple(map(int,row)) for row in csv.reader(open(sys.argv[1])) if row[0]!='p']
Bs=[1000,10000,100000,1000000,2000000,3000000]
zs=[-.5,-.25,-.1,0,.1,.25,.5]
res=collections.defaultdict(lambda: {'neg':[], 'pos':[], 'fail':collections.Counter(), 'vals':[[] for _ in zs]})
for q in rows:
    p,N,d,I,x,y,e0,e1,*_=q
    m=2 if y else 1
    B=next(v for v in Bs if p<=v)
    for b in [0,1]:
        loc=[];bad=0;goodprod=1;badder=1.;goodlog=0.
        for ell,a in factors(I):
            W=[weight(q,ell**j,b) for j in range(a+1)]
            c=[1]+[W[j]-W[j-1] for j in range(1,a+1)]
            v=W[-1];der=-log(ell)*fsum(j*c[j] for j in range(1,a+1))
            assert (v==0)==((e0,e1)[b]%ell==0)
            if v:
                assert v==ell**a and min(c)>=0
                goodprod*=v;goodlog+=der/v
            else:
                bad+=1;h=max(j for j,w in enumerate(W) if w)
                assert all(W[j]>0 for j in range(h+1)) and all(W[j]==0 for j in range(h+1,a+1))
                assert math.isclose(der,log(ell)*sum(W[:h+1]),rel_tol=1e-10)
                badder*=der
            loc.append((ell,c))
        assert (bad==0)==((e0,e1)[b]==1)
        r=res[B,b];r['fail'][bad]+=m
        der=goodprod*goodlog if bad==0 else goodprod*badder if bad==1 else 0.
        if der<0:r['neg'].append(-m*der/N)
        elif der>0:r['pos'].append(m*der/N)
        for j,z in enumerate(zs):
            val=math.prod(fsum(ca*ell**(-a*z) for a,ca in enumerate(c)) for ell,c in loc)
            if z==0:assert val==weight(q,I,b)
            r['vals'][j].append(m*val/N)
for b in [0,1]:
    P=N=0.;counts=collections.Counter();v=[0.]*len(zs)
    print('BRANCH',b)
    for B in Bs:
        r=res[B,b];P+=fsum(r['pos']);N+=fsum(r['neg']);counts.update(r['fail']);v=[a+fsum(vals) for a,vals in zip(v,r['vals'])]
        print(B,'pos',P,'neg',N,'net',P-N,'failure_counts',dict(sorted(counts.items())),'C(z)',[round(a-.5*log(log(B)),12) for a in v])
print('z',zs,'rows',len(rows),'all certificates PASS')
ths=[0,.125,.25,.5,.75]
for lo,hi in [(1000,10000),(10000,100000),(100000,1000000),(1000000,2000000),(2000000,3000000),(1000000,3000000)]:
    R=[q for q in rows if lo<q[0]<=hi]; M=log(log(hi)/log(lo))
    print(lo,hi,'ambient normalization',M)
    for b in (0,1):
        vals=[fsum((2 if q[5] else 1)*(q[3]//q[6+b])*q[3]**th/q[1] for q in R)/M for th in ths]
        high=fsum((2 if q[5] else 1)*(q[3]//q[6+b])*q[3]**.25/q[1] for q in R if q[3]>512)/M
        print(b,vals,'theta .25 from I>512',high)
