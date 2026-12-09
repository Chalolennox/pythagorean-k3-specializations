"""Standalone finite certificate; only Python and SymPy needed."""
import math
import sympy as s
PRIMES=[83,197,307,757,1223,1483,1511,2131,2179,2293,2551,2851,3407,3539,4003,4021,4133,4463,4519,4637,4639,4871,4987,5227,5779,6247,6701,6803,6907,7159,7907,9203,9767,10321,10427,10987,11003,11681,12157,12487,12517,12653,12907,13127,13171,13219,13469,13763,13799,15329,15511,15919,16187,16631,16811,16963,17027,17387,17627,18797,20357,20743,20873,21283,21523,22279,22679,22993,23747,24043,24083,24229,24473,24967,25847,25867,26119,26371,26711,27259,27883,27947,29339,30259,31091,32069,32603,32939,33211,33403,34471,34807,35083,37171,38219,38329,38903,38993,39323,39541,39779,39863,40193,40841,40949,41057,41243,42299,42643,42859,43457,44263,44587,44867,44887,45659,45979,46301,46933,47657,47701,48311,48487,48539,48787,49109,49697,50777,50789,51563,52691,52757,52883,52937,52973,53087,53813,54323,54517,54713,55337,55667,56149,56263,57089,58171,58229,58477,60139,61681,61723,61879,61949,62971,63059,63671,64499,65293,66457,68713,68771,69067,69143,69847,70921,71671,72091,72883,73061,73127,73477,73867,74887,75941,77029,77243,77347,78989,79193,79411,79697,82939,84017,84793,84947,85303,85439,86111,87491,87587,88471,88523,88771,89189,89963,90907,90931,92227,93131,93811,94531,95783,95987,96419,96443,97259,97501,99371,99439]
def add(A,B,p):
    if A is None:return B
    if B is None:return A
    x,y=A;u,v=B
    if x==u and (y+v)%p==0:return None
    m=((3*x*x-4*x+2)*pow(2*y,-1,p) if x==u else (v-y)*pow(u-x,-1,p))%p
    z=(m*m+2-x-u)%p
    return z,(m*(x-z)-y)%p

def active(p):
    assert s.isprime(p)
    P=(1,1); Q=P; n=1; rs=[]
    while Q is not None:
        t=(1-Q[0])%p;u=t*t%p
        if ((u-30)*u-24)*u%p==1 and pow(2*t*(1-u)%p,(p-1)//2,p)==1:rs.append(n)
        Q=add(Q,P,p);n+=1
        assert n<=p+2+math.isqrt(4*p)
    assert rs
    return p,n,rs,s.factorint(n)
T=[active(p) for p in PRIMES]
used=set();cert=[];L=1
for p,d,rs,f in sorted(T,key=lambda t:(len(t[3]),-min(t[3]))):
    if used.isdisjoint(f):
        used.update(f);cert.append((p,d,rs[0]));L*=min(f)
assert len(cert)==85 and L>10**269
assert sum(len(f)==1 and s.isprime(d) for p,d,rs,f in T)==56
# CRT creates a block of 85 consecutive nonneutral integers.
a=0;M=1
for j,(p,d,r) in enumerate(cert,1):
    a+=M*((r-j-a)*pow(M,-1,d)%d);M*=d
assert all((a+j-r)%d==0 for j,(p,d,r) in enumerate(cert,1))
print('arbitrary lower bound',len(cert),L,'block modulus digits',len(str(M)))
for seed,target in [(0,436),(9,494)]:
    clauses=[];forced={}
    for p,d,rs,f in T:
        for r in rs:
            opts=[]
            for q,k in f.items():
                for a in range(1,k+1):
                    if (r-seed)%q**a:opts.append((q,a));break
            assert opts
            clauses.append((p,d,r,opts))
            if len(opts)==1:
                q,k=opts[0];forced[q]=max(forced.get(q,0),k)
    L=math.prod(q**k for q,k in forced.items());used=set();extra=0
    remain=[c for c in clauses if not any(forced.get(q,0)>=k for q,k in c[3])]
    for p,d,r,opts in sorted(remain,key=lambda c:(len(c[3]),-min(q**(k-forced.get(q,0)) for q,k in c[3]))):
        if used.isdisjoint(q for q,k in opts):
            used.update(q for q,k in opts);L*=min(q**(k-forced.get(q,0)) for q,k in opts);extra+=1
    print('seed',seed,'forced',len(forced),'extra',extra,'digits',len(str(L)),'log10',math.log10(L))
    assert L>10**target
# Local Koblitz constant witness.
p=307;P=(1,1);Q=add(add(P,P,p),P,p)
assert Q==(176,285) and add((108,2),(108,2),p)==P and add((119,293),(119,293),p)==Q
for X,Y in [Q,(108,2),(119,293)]:assert (Y*Y-X*(X*X-2*X+2))%p==0
assert 118**2%p==109 and 2*132*(1-132**2)%p==109
assert (132**6-30*132**4-24*132**2-1)%p==0
for p,N in [(3,6),(5,8),(307,326)]:
    count=1+sum(1+(0 if (v:=x*(x*x-2*x+2)%p)==0 else 1 if pow(v,(p-1)//2,p)==1 else -1) for x in range(p))
    assert count==N
assert s.n_order(17*pow(144,-1,163)%163,163)==162
assert (17+144+2)%163==0 and (17*144-3)%163==0
assert pow(147,81,163)==162
print('PASS')
