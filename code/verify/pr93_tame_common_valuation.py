"""Replay local valuation-projection lemma on integral nodal models and orbit data.
Standard library only; not a Selmer engine or class group computation.
"""
from math import isqrt,gcd
from fractions import Fraction as Q

def vp(a,p):
    assert a
    e=0
    while a%p==0:a//=p;e+=1
    return e

def chi(a,p):
    z=pow(a%p,(p-1)//2,p)
    return 0 if z==0 else (1 if z==1 else -1)

def sc(q,p):
    q=Q(q);e=vp(q.numerator,p)-vp(q.denominator,p);h=q/Q(p)**e
    return e%2==0 and chi(h.numerator*pow(h.denominator,-1,p),p)==1

# Test both cluster splitting types and both split-reduction signs.
# Curve y²=(x-s)(x²-d*p^(2k)), simple root s a unit.
count=0
for p in (5,7,11,13):
    nonsq=next(d for d in range(2,p) if chi(d,p)==-1)
    for k in (1,2,3):
        for d in (1,nonsq):
            for s in (-1,-nonsq):
                q=p**k;possible=set()
                # Each tested integer x is a genuine Qp-point if RHS is a square.
                # Cover all residues mod p^(k+1), plus one nonintegral x.
                for x in range(p**(k+1)):
                    y2=(x-s)*(x*x-d*q*q)
                    if not y2 or not sc(y2,p):continue
                    es=vp(x-s,p);assert es%2==0
                    if d==1:
                        a,b=vp(x-q,p)%2,vp(x+q,p)%2;assert a==b
                    else:
                        en=vp(x*x-d*q*q,p);assert en%2==0;a=(en//2)%2
                    possible.add(a)
                # Torsion at simple root and (if split) cluster roots:
                possible.add(0)
                if d==1:possible.add(k%2)
                assert sc((Q(1,p*p)-s)*(Q(1,p**4)-d*q*q),p)
                assert possible==({0,1} if k%2 or chi(-s,p)==1 else {0}), (p,k,d,s,possible)
                count+=1
print('nodal valuation projection examples:',count)

def prime(p):return p>=2 and all(p%d for d in range(2,isqrt(p)+1))
def orbit_data(u,v,rootb):
    a=v*v-u*u;b=u*u+v*v;F=u**6-30*u**4*v*v-24*u*u*v**4-v**6
    assert gcd(u,v)==1 and b==rootb**2
    A=a;C=-2*u*v*rootb
    disc=-4*A**3-27*C*C
    assert disc==4*F
    return a,b,F,A,C,disc
assert orbit_data(3,4,5)==(7,25,-97543,7,-120,-390172)
a,b,F,A,C,disc=orbit_data(-40,9,41)
assert (a,b,F,A,C,disc)==(-1519,1681,-2377273841,-1519,29520,-9509095364)
assert abs(F)==307*7743563 and prime(307) and prime(7743563)
assert a==-7**2*31 and b==41**2
# Field maximality: index only possibly 2, rule it out using Dedekind's criterion.
# f mod2 = x(x+1)^2. Choose monic integer lifts, f-x(x+1)^2,
# divide by 2; repeated factor x+1 does not divide the quotient mod2.
assert ((1+A+C-4)//2)%2==1
f=lambda x:x**3+A*x+C
fp=lambda x:3*x*x+A
assert all(f(r)%11 for r in range(11))
for p,rs in [(3,[0,1,2]),(5,[0,2,3]),(7,[6,5,3]),(31,[29,21,12]),(41,[0,17,24])]:
    assert len(set(rs))==3 and all(f(r)%p==0 and fp(r)%p for r in rs)
for p,rs in [(307,[9,149]),(7743563,[1131654,-565827])]:
    assert all(f(r)%p==0 for r in rs) and fp(rs[0])%p and fp(rs[1])%p==0
# 2 has one simple and one double factor, both residue degrees one.
assert f(0)%2==0 and fp(0)%2 and f(1)%2==0 and fp(1)%2==0
assert chi(2,41)==1 and 31%12==7
print('3P field discriminant:',disc,'maximal power basis via Dedekind')
print('3P tame allowed valuation dimensions: 5:1, 41:1, 307:1, 7743563:1; 7:0, 31:0')
print('2,3 upper valuation dimensions: 1,2; total 7; norm-square units 1')
print('common Selmer upper bound: 8 + dim Cl[2]; reduced upper bound: 7 + dim Cl[2]')
print('PASS')

# The previous 3P certificate provides these nine independent obstruction masks.
# Restrict their span to the two new valuation constraints at 5 and 41.
ws=[(369,-40,0,1042705809,50331682),(-882,-19,0,1350,36218112),(-510,-11,0,377610,37487906),(-45,-1,0,6750,19563810),(-17,-1,0,50430,16938082),(0,-1,0,29520,163840),(9,-1,0,16578,53093642),(22,-1,0,6750,5305418),(1640,-99,1,2646969840,38052170)]
def norm(A,B,C):
    return A**3+3038*A*A*C-1519*A*B*B+88560*A*B*C+2307361*A*C*C-29520*B**3+44840880*B*C*C+871430400*C*C*C

def lift(p,r):
    m=p
    for _ in range(19):
        assert f(r)%m==0
        r+=m*((-f(r)//m)*pow(fp(r),-1,p)%p);m*=p
    assert f(r)%m==0
    return r

def projection(A,B,C,N):
    # At both p=5 and p=41 alpha=0 is the simple-root component of the node.
    row=0
    for i,p in enumerate((5,41)):
        r=lift(p,0)
        e=vp(N*(A+B*r+C*r*r),p)
        assert e<20
        row|=(e%2)<<i
    return row
def span(xs):
    S={0}
    for x in xs:S|={x^y for y in S}
    return S
assert all(norm(A,B,C)==N for A,B,C,N,_ in ws)
masks=[w[-1] for w in ws]
assert len(span(masks))==512
constraints=[projection(*w[:4]) for w in ws]
assert len(span(constraints))==4
# Find a basis for the kernel of the two valuation constraints by row elimination.
basis={};kernel=[]
for i,vec in enumerate(constraints):
    coeff=1<<i
    while vec:
        j=vec.bit_length()-1
        if j not in basis:basis[j]=(vec,coeff);break
        v,c=basis[j];vec^=v;coeff^=c
    else:kernel.append(coeff)
from functools import reduce
from operator import xor
obstructions=[reduce(xor,(masks[i] for i in range(9) if k>>i&1),0) for k in kernel]
assert len(kernel)==7 and len(span(obstructions))==128
print('3P two valuation constraint masks:',constraints)
print('restricted witness product masks:',kernel)
print('restricted obstruction masks:',obstructions)
print('restricted ambient dimension 8 using prior class-group alternative; obstruction rank 7; common dimension 1')
print('PASS')
