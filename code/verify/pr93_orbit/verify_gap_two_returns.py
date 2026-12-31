"""Checks for the gap-two prime-support argument. Python 3 + SymPy.
The finite assertions are unconditional. Eventual W=-1 is a hypothesis
only for the required fresh words, never a claim about computed signs.
"""
from fractions import Fraction as Q
from math import prod, gcd
from itertools import pairwise
from sympy import symbols, resultant, legendre_symbol as L, discriminant, isprime
if not __debug__:
    raise RuntimeError("Enable assertions")
# Exact addition on J with fixed addend P=(1,1).
def step(A):
    if A is None: return Q(1),Q(1)
    x,y=A
    if x==1 and y==-1: return None
    s=Q(1,2) if x==1 else (y-1)/(x-1)
    z=s*s+1-x
    return z,s*(1-z)-1

def F(t):
    return t**6-30*t**4-24*t**2-1

def data(A):
    t=1-A[0]
    u,v=t.numerator,t.denominator
    return u,v,u**6-30*u**4*v*v-24*u*u*v**4-v**6

def prove_prime(p):
    # Pocklington via p-1, including the one large anchor prime.
    if p<2**64:
        assert isprime(p)
        return
    from sympy import factorint
    from math import gcd
    factors=factorint(p-1)
    assert prod(q**a for q,a in factors.items())==p-1
    for q in factors:
        prove_prime(int(q))
        assert any(pow(b,p-1,p)==1 and gcd(pow(b,(p-1)//q,p)-1,p)==1
                   for b in range(2,100))

P=[None]
for i in range(10): P.append(step(P[-1]))
X,Y,z=symbols('X Y z')
assert discriminant(z**3-30*z**2-24*z-1,z)==3**9*23
# Mod 3 and 23: reduction to O, and the period-five word on odd indices.
assert P[3][0].denominator%3==0 and P[10][0].denominator%23==0
assert [int(L(-data(P[i])[2],23)) for i in range(1,10,2)]==[1,-1,1,-1,1]
factors={1:[],3:[307,7743563],5:[2851,12281,2694341003516553346451]}
A={}
for i,ps in factors.items():
    u,v,f=data(P[i])
    assert f==-prod(ps) and len(ps)==len(set(ps))
    for p in ps: prove_prime(p)
    A[i]={p for p in ps if L(2*u*v*(v*v-u*u),p)==1}
    print(i,'eligible',sorted(A[i]),'split',sorted(p for p in ps if L(69,p)==1))
assert A=={1:set(),3:{307},5:{12281}}
offsets=(-3,-1,1,3,5)
word=tuple(1^(len(A[abs(i)])%2) for i in offsets)
assert word==(0,1,1,0,0)
assert set(pairwise(word))=={(0,0),(0,1),(1,0),(1,1)}
print('Required under eventual W=-1:',word)
# A prime dividing both homogeneous sextics at distance h must
# divide this integer resultant. If either point reduces to O,
# monicity already prevents it from dividing the corresponding sextic.
for h in (2,4,6,8):
    a,b=P[h][0].numerator,P[h][0].denominator
    B=(b*X-a)**2*Y**2-2*((b*X+a)*(a*X+2*b)-4*a*b*X)*Y+(a*X-2*b)**2
    R=resultant(F(1-X),resultant(F(1-Y),B,Y),X)
    assert R!=0
    assert abs(int(R)).bit_length() == {2:263, 4:817, 6:1715, 8:2970}[h]
    print('lag',h,'nonzero resultant, residue mod 101:',int(R%101))
from orbit_local import choices, xcoord

for j,(s,r,x,c,q,d,y,z) in enumerate(choices):
    for p,m,a in [(s,r,x),(q,d,y),(q,d,z)]:
        assert xcoord(m,p)[1]==0
        for k in (24,26):
            X,V=xcoord((a+k-2*j)%m,p)
            U=V-X
            assert (U**6-30*U**4*V**2-24*U**2*V**4-V**6)%p
for h in choices[1][-2:]:
    n=(h-2)%10
    assert n in (1,7)
    assert [int(L(-data(P[(n+k)%10])[2],23)) for k in (24,26)]==[1,-1]
print('No designated primes at offsets 24 and 26. Characters +1, -1.')
print('PASS')
