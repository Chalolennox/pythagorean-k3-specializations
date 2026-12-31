from sympy import Poly,symbols,factor_list,legendre_symbol,isprime,sqrt_mod
from math import prod,isqrt
from fractions import Fraction
import json,sys,warnings
from pathlib import Path
warnings.filterwarnings("ignore",category=DeprecationWarning)
x=symbols("x")
D=x**6-30*x**4-24*x**2-1
data=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[2]/"data/factorizations.json"
entries=json.loads(data.read_text())["entries"]
# Replay both branches exactly.
Q=(Fraction(1),Fraction(1));ts={}
for n in range(1,13):
    xx,y=Q;ts[n,"nP"]=1-xx;ts[n,"nP+T"]=1-2/xx
    l=(3*xx*xx-4*xx+2)/(2*y) if n==1 else (y-1)/(xx-1)
    z=l*l+1-xx;Q=z,l*(xx-z)-y
archive=[]
for e in entries:
    u,v=ts[e["n"],e["orbit"]].as_integer_ratio()
    f=u**6-30*u**4*v*v-24*u*u*v**4-v**6
    for p in set(map(int,e.get("primes",e.get("known_primes",[])))):
        assert f%p==0
        archive.append((p,e["n"],e["orbit"],int(legendre_symbol(2*u*v*(v*v-u*u),p)),int(legendre_symbol(69,p))))
archive.sort(reverse=True)
def chi(a,p):
    a=pow(a%p,(p-1)//2,p)
    assert a in (0,1,p-1)
    return -1 if a==p-1 else a
def roots(p):
    # Exact gcd with X^p-X independently certifies the complete root list.
    f=Poly(D,x,modulus=p)
    a=Poly(x,x,modulus=p);b=Poly(1,x,modulus=p)
    k=p
    while k:
        if k&1:b=(a*b).rem(f)
        a=(a*a).rem(f);k//=2
    g=f.gcd(b-Poly(x,x,modulus=p)).monic()
    out=[]
    for h,e in factor_list(g)[1]:
        assert h.degree()==1 and e==1
        a,b=map(int,h.all_coeffs())
        out.append(-b*pow(a,-1,p)%p)
    assert len(out)==g.degree()
    return sorted(out)
def accessible(t,p,branch):
    j=chi((1-t)*(1+t*t),p)
    return j==1 and chi(1-t,p)==(1 if branch=="nP" else chi(2,p))
def eligible(t,p):return chi(2*t*(1-t*t),p)==1
for i,(p,n,branch,ch,beta) in enumerate(archive[:6]):
    assert isprime(p) # archived primality inherited; BPSW recheck for large p
    R=roots(p)
    counts=[sum(accessible(t,p,b) and eligible(t,p) for t in R) for b in ["nP","nP+T"]]
    print("rank",i+1,"digits",len(str(p)),"anchor",n,branch,"p",p,"beta",beta,"root audit",[(t,chi((1-t)*(1+t*t),p),chi(1-t,p),chi(2*t*(1-t*t),p)) for t in R],"eligible candidates",counts,flush=True)
    if i<5:assert counts==[0,0]
    else:assert counts==[2,2] and ch==1
p0,n0,_,_,_=archive[5]
pseed=max(p for p,n,b,ch,beta in archive if b=="nP" and ch==beta==1)
pel=max(p for p,n,b,ch,beta in archive if b=="nP" and ch==1)
assert (pseed,pel)==(42860533277935211047396357,55102940955616303821050453)
def add(a,b,p):
    if a is None:return b
    if b is None:return a
    x,y=a;z,w=b
    if x==z and (y+w)%p==0:return None
    l=((3*x*x-4*x+2)*pow(2*y,-1,p) if x==z else (w-y)*pow(z-x,-1,p))%p
    v=(l*l+2-x-z)%p;return v,(l*(x-v)-y)%p
def mul(n,p,a=(1,1)):
    b=None
    while n:
        if n&1:b=add(b,a,p)
        a=add(a,a,p);n//=2
    return b
def order_cert(p,N,fac):
    assert isprime(p)
    assert all(isprime(q) for q in fac)
    assert prod(q**e for q,e in fac.items())==N
    assert mul(N,p) is None
    r=N
    for q in fac:
        while r%q==0 and mul(r//q,p) is None:r//=q
    assert 2*isqrt(4*p)<r and abs(N-p-1)<=isqrt(4*p)
    assert mul(r,p) is None
    assert all(mul(r//q,p) is not None for q in fac if r%q==0)
    print("point-count",p,N,"order",r,"prime factors",[q for q in fac if r%q==0],flush=True);return r
p=pseed
r=order_cert(p,42860533277935966376271664,{2:4,11:1,61:1,107:1,769:1,48518230118844103:1})
rr=order_cert(pel,55102940955627903229953816,{2:3,3:2,3083:1,4177:1,165367:1,359381266199:1})
assert r==21430266638967983188135832 and rr==9183823492604650538325636
q=48518230118844103;s=r//q
assert s==441695144 and r%q==0 and s%q!=0
assert roots(q)==[]
B=q-2*(isqrt(q)+1)-2
assert B==48518229678307019
R=roots(p)
assert len(R)==2 and all(accessible(t,p,"nP") and eligible(t,p) for t in R) and chi(69,p)==1
# Single eligible edge in the q-phase over m=5 mod s: use q-multiplication, not DLP.
hits={5:[],6:[]}
for t in R:
    xx=(1-t)%p
    for yy in sqrt_mod(xx*(xx*xx-2*xx+2)%p,p,all_roots=True):
        Q=(xx,int(yy))
        for n in hits:
            if mul(q,p,Q)==mul(q*n,p):hits[n].append(Q)
assert hits=={5:[],6:[mul(6,p)]}
print("unique q-phase target",hits,"q",q,"s",s,"B",B,flush=True)
def hit(p,n,branch="nP"):
    Q=mul(n,p)
    if branch=="nP+T":Q=add(Q,(0,0),p)
    if Q is None:return False
    t=(1-Q[0])%p
    return (t**6-30*t**4-24*t*t-1)%p==0 and eligible(t,p)
assert [hit(p,n) for n in [5,6,5+5*s,6+5*s]]==[False,True,False,False]
# Lower-bound the order of the largest not-globally-excluded prime at 10P+T.
def bound_order(p,m):
    P=(1,1);Q=None;babies={}
    for j in range(m):
        assert Q not in babies;babies[Q]=j
        Q=add(Q,P,p)
    step=Q
    for i in range(1,m+1):
        assert Q not in babies
        Q=add(Q,step,p)
    return m*m
lb=bound_order(p0,100000)
assert lb==10**10
print("largest eligible archived prime (second branch)",p0,"order >",lb,flush=True)
for L in [10,6630]:
    hs=[hit(p0,n,"nP+T") for n in [9,10,9+L,10+L]]
    print("second branch lag",L,"hits",hs,flush=True)
    assert hs==[False,True,False,False]
print("PASS",flush=True)
