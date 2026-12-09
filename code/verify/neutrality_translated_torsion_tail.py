"""Exact finite-field translated torsion certificate and optional conditional exposure.
Usage: python neutrality_translated_torsion_tail.py [neutral_active_100k.json]
Requires SymPy. The optional JSON is the previously computed BSGS list
[[prime, order, residues], ...]; no new completeness claim for that list.
"""
import math
import json
import sys
from fractions import Fraction
import sympy as s

p = 2621
assert s.isprime(p)
x = s.symbols('x')
h = x**6 - 6*x**5 - 15*x**4 + 100*x**3 - 189*x**2 + 162*x - 54
for q, degrees in [(5, [3,3]), (29,[2,4])]:
    factors = s.factor_list(h, modulus=q)[1]
    assert all(e == 1 for f,e in factors)
    assert sorted(s.degree(f) for f,e in factors) == degrees
    print('factor', q, factors)
# Incompatible proper factor degrees prove irreducibility over Q.
def add(P,Q):
    if P is None: return Q
    if Q is None: return P
    x,y=P; z,w=Q
    if x==z and (y+w)%p==0: return None
    m=((3*x*x-4*x+2)*pow(2*y,-1,p) if x==z
       else (w-y)*pow(z-x,-1,p))%p
    u=(m*m+2-x-z)%p
    return u,(m*(x-u)-y)%p
def neg(P): return None if P is None else (P[0],-P[1]%p)
def mul(n,P):
    R=None
    while n:
        if n&1: R=add(R,P)
        P=add(P,P);n//=2
    return R
allpts=[None]
pts=[]
for a in range(p):
    ys=s.sqrt_mod(a*(a*a-2*a+2)%p,p,all_roots=True)
    allpts.extend((a,int(b)) for b in ys)
    if (((((a-6)*a-15)*a+100)*a-189)*a+162)*a%p==54:
        assert len(ys)==2
        pts.append((a,int(ys[0])))
N=len(allpts)
assert N==2680 and len(pts)==6
def order(Q):
    d=N
    assert mul(d,Q) is None
    for l in s.factorint(N):
        while d%l==0 and mul(d//l,Q) is None: d//=l
    return d
print('group order',N,'P order',order((1,1)))
print('roots and orders',[(Q,order(Q)) for Q in pts])
bad=[]
for Q0 in allpts:
    common=set.intersection(*[
        {order(add(Q,neg(Q0))),order(add(neg(Q),neg(Q0)))}
        for Q in pts])
    if common:bad.append((Q0,sorted(common)))
assert not bad
print('rational centers tested',len(allpts),'possible common orders',len(bad))

if len(sys.argv)>1:
    T=json.load(open(sys.argv[1]))
    for B in [83,149,197,307,1000,10000]:
        M=math.lcm(*(d for p,d,rs in T if p<=B))
        for n0 in [0,9]:
            assert all(n0%d not in rs for p,d,rs in T if p<=B)
            mu=Fraction(0);raw=Fraction(0);es=[]
            for p,d,rs in T:
                if p<=B:continue
                g=math.gcd(M,d);e=d//g
                c=sum((r-n0)%g==0 for r in rs)
                raw+=Fraction(len(rs),d*p*p)
                if c:es.append(e);mu+=Fraction(c,e*p*p)
            print(B,n0,len(es),min(es),float(mu),float(raw))
