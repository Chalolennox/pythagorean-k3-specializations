"""Autonomous rational recurrence; exact rotating one-hot pattern at finite cutoff.
Standalone Python/Sage notebook cell. Requires SymPy for prime enumeration.
No per-step sign selection, no factorization of full sextic values.
"""
from fractions import Fraction as Q
from math import gcd, isqrt
from sympy import primerange, nextprime

BOUND = int(149)
MODULAR_STEPS = int(60)
EXACT_STEPS = int(5)

def leg(a,p):
    x=pow(int(a)%p,(p-1)//2,p)
    assert x in (0,1,p-1)
    return -1 if x==p-1 else x

def channel(t,p):
    t=int(t)%p
    if (t**6-30*t**4-24*t*t-1)%p or leg(2*t*(1-t*t),p)!=1:
        return None
    assert p!=23 and t!=0
    d=leg(69,p)
    if d==-1:return 0
    assert d==1
    e=leg(30-t*t+2*pow(t,-1,p),p)
    assert e in (-1,1)
    return 1 if e==-1 else 2

def crt_pair(a,m,b,p):
    return (a+m*((b-a)*pow(m,-1,p)%p))%(m*p)

# The three witnesses are one from each canonical splitting class.
selected={7:(0,3),149:(1,20),83:(2,18)}
assert BOUND>=149
primes=list(map(int,primerange(5,BOUND+1)))
for p,(j,h) in selected.items():assert channel(h,p)==j
# All phases use t=1 mod144 and at every nondistinguished prime.
# At a selected prime the three states are the eligible root, +1, -1.
res={p:[1,1,1] for p in primes}
for p,(j,h) in selected.items():
    res[p][j]=h;res[p][(j+1)%3]=1;res[p][(j+2)%3]=p-1
M=144
states=[1,1,1]
for p in primes:
    states=[crt_pair(a,M,b,p) for a,b in zip(states,res[p])]
    M*=p
ell=int(nextprime(BOUND))
assert all(ell%d for d in range(2,isqrt(ell)+1))
q=ell; kexp=1
while q<=1000*M:q*=ell;kexp+=1
assert gcd(q,M)==1
# Correction polynomial C(t)/q. Interpolate at selected p; constant 4q elsewhere.
coeff=[4*q%144,0,0];m=144
for p in primes:
    if p not in selected:
        loc=[4*q%p,0,0]
    else:
        loc=[0,0,0]
        for j,x in enumerate(res[p]):
            s=res[p][(j-1)%3];w=res[p][(j+1)%3]
            R=((2*x-4)*pow(x,-2,p)-s)%p
            y=q*(w-R)%p
            other=[z for k,z in enumerate(res[p]) if k!=j]
            a,b=other; scale=y*pow((x-a)*(x-b)%p,-1,p)%p
            for k,z in enumerate([a*b,-a-b,1]):loc[k]=(loc[k]+scale*z)%p
    coeff=[crt_pair(a,m,b,p) for a,b in zip(coeff,loc)];m*=p
assert m==M
c,b,a=[z-M if 2*z>M else z for z in coeff]
if a%ell==0:a+=M
assert a%ell!=0
print('cutoff',BOUND,'modulus digits',len(str(M)),'q digits',len(str(q)))
print('state residues',states)
print('C coefficients (quadratic,linear,constant)',a,b,c)
print('auxiliary prime, exponent, denominator',ell,kexp,q)

def transition_mod(s,t,m):
    return ((2*t-4)*pow(t,-2,m)-s+(a*t*t+b*t+c)*pow(q,-1,m))%m

def hits(t):
    H=[[],[],[]]
    for p in primes:
        if p==23:
            assert (t**6-30*t**4-24*t*t-1)%p!=0
            continue
        j=channel(t,p)
        if j is not None:H[j].append(p)
    return H
for j in range(3):
    assert transition_mod(states[(j-1)%3],states[j],M)==states[(j+1)%3]
    H=hits(states[j]);assert H[j]==[next(p for p,(k,h) in selected.items() if k==j)]
    assert sum(map(len,H))==1
    print('phase',j+1,'eligible primes',H)
s,t=states[:2]
for n in range(2,MODULAR_STEPS+1):
    assert t==states[(n-1)%3]
    assert t%144==1 and t%23==1 and gcd(t,M)==1
    assert sum(map(len,hits(t)))==1
    s,t=t,transition_mod(s,t,M)
print('PASS',MODULAR_STEPS,'modular states (induction proves all steps)')
# Choose two actual rational initial values close to given real targets.
def seed(j,target):
    h=(states[j]*q)%M
    k=round((target*q-h)/M)
    num=h+k*M
    if num%ell==0:num+=M
    return Q(num,q)
def step(s,t):return (2*t-4)/(t*t)-s+Q(a*t*t+b*t+c,q)
def modq(t,m):return t.numerator*pow(t.denominator,-1,m)%m
def vq(n):
    assert n!=0
    e=0
    while n%ell==0:n//=ell;e+=1
    return e
seq=[seed(0,Q(-29,14)),seed(1,Q(11,9))]
for n in range(2,EXACT_STEPS):seq.append(step(seq[-2],seq[-1]))
print('n, real t, active channel, q-adic valuation, numerator/denominator bits')
for n,t in enumerate(seq,1):
    assert modq(t,M)==states[(n-1)%3]
    assert sum(map(len,hits(modq(t,M))))==1
    val=vq(t.numerator)-vq(t.denominator)
    assert val==-kexp*(1 if n<=2 else 2**(n-1)-1)
    A=(1-t*t)/(1+t*t);B=2*t/(1+t*t)
    assert A*A+B*B==1
    print(n,float(t),(n-1)%3+1,val,t.numerator.bit_length(),t.denominator.bit_length())
print('PASS exact rational trajectory; full root numbers NOT evaluated')
