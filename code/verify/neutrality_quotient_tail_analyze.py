"""Usage: python neutrality_quotient_tail_analyze.py quotient_tail.csv
Input from neutrality_quotient_tail.cpp; all finite weights are exact integers.
"""
import csv,math,collections,sys
from functools import lru_cache
from math import gcd,lcm,fsum
rows=[tuple(map(int,x)) for x in csv.reader(open(sys.argv[1])) if x[0]!='p']
@lru_cache(None)
def divs(n):
    return tuple(sorted({i for i in range(1,math.isqrt(n)+1) if n%i==0}|{n//i for i in range(1,math.isqrt(n)+1) if n%i==0}))
@lru_cache(None)
def mob(n):
    ans=1
    for q in range(2,math.isqrt(n)+1):
        if n%q==0:
            n//=q;ans=-ans
            if n%q==0:return 0
    return -ans if n>1 else ans

def weight(q,m,branch):
    p,N,d,I,x,y,e0,e1,cyclic,e,f,a,j0,i0,j1,i1=q
    m=gcd(m,I);order=(e0,e1)[branch]
    if cyclic:return m if (I//m)%order==0 else 0
    j,i=(j0,i0) if not branch else (j1,i1)
    h=gcd(e*f,e*m,f*m,a*m,m*m)
    return h if gcd(h,e*i,-a*i-f*j,m*i,m*j)==h else 0

for q in rows:
    assert q[1]==q[2]*q[3]
    for b in [0,1]:
        assert weight(q,q[3],b)==q[3]*(q[6+b]==1)
        assert weight(q,1,b)==1
        assert all(weight(q,m,b)<=q[3]//q[6+b] for m in divs(q[3]))
print('all quotient weights satisfy joint majorant')
for p in sorted({q[0] for q in rows if q[0]<=1000}):
    ps=[q for q in rows if q[0]==p]
    squares=collections.defaultdict(list)
    for y in range(p):squares[y*y%p].append(y)
    G=[None]+[(x,y) for x in range(p) for y in squares[x*(x*x-2*x+2)%p]]
    def add(a,b):
        if a is None:return b
        if b is None:return a
        x,y=a;u,v=b
        if x==u and (y+v)%p==0:return None
        m=((3*x*x-4*x+2)*pow(2*y,-1,p) if x==u else (v-y)*pow(u-x,-1,p))%p
        z=(m*m+2-x-u)%p
        return z,(m*(x-z)-y)%p
    def mul(a,n):
        r=None
        while n:
            if n&1:r=add(r,a)
            a=add(a,a);n>>=1
        return r
    H={mul((1,1),i) for i in range(ps[0][2])}
    assert len(G)==ps[0][1] and len(H)==ps[0][2]
    for m in divs(ps[0][3]):
        D={add(h,a) for h in H for a in {mul(g,m) for g in G}}
        im=len(G)//len(D)
        for q in ps:
            for b in [0,1]:
                Q=(q[4],q[5]);Q=add(Q,(0,0)) if b else Q
                assert weight(q,m,b)==im*(Q in D),(q,m,b)
print('all exact quotient weights independently verified p<=1000')
print('noncyclic quotient primes',len({q[0] for q in rows if not q[8] and gcd(q[9],q[10],q[11])>1}))
for a,b in [(1000000,2000000),(2000000,3000000),(1000000,3000000)]:
    R=[q for q in rows if a<q[0]<=b]; print('interval',a,b)
    print('actual',*[fsum((2 if q[5] else 1)/q[2] for q in R if q[6+j]==1) for j in [0,1]])
    for B in [10,20,40,80,160,320,640]:
        m=lcm(*range(1,B+1));res=[]
        for j in [0,1]:
            diff=[(2 if q[5] else 1)*(q[3]*(q[6+j]==1)-weight(q,m,j))/q[1] for q in R]
            pos=fsum(d for d in diff if d>0);neg=-fsum(d for d in diff if d<0)
            res.extend((pos,neg,pos-neg))
        print(B,*res)
    for Z in [2,4,8,16,32,64,128,256,512]:
        out=[]
        for j in [0,1]:
            a0=[]
            for q in R:
                ds=divs(q[3]);v={e:weight(q,e,j) for e in ds}
                S=sum(sum(mob(d//e)*v[e] for e in divs(d)) for d in ds if d<=Z)
                a0.append((2 if q[5] else 1)*(q[3]*(q[6+j]==1)-S)/q[1])
            out.extend([fsum(a0),fsum(abs(v) for v in a0)])
        print('primitive',Z,*out)
