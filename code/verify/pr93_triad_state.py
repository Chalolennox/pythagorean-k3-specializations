"""Exact conjugated triad identity and shared-block replay; no prime factoring.
Derived with ChatGPT; independent human review pending.
"""
from math import gcd,prod
from itertools import combinations
A=[0,1,-1];B=[0,1,2]
N=60
for n in range(2,N):
    q=A[n]**2-2*B[n]**2; p=B[n]**2-A[n]**2
    assert q%A[n-1]==p%B[n-1]==0
    A.append(q//A[n-1]);B.append(p//B[n-1])
def D(t):return t**6-30*t**4-24*t*t-1
def F(u,v):return u**6-30*u**4*v*v-24*u*u*v**4-v**6
def d(t):return -6*t*(1-t*t)
def residue(u,v,C):return u*pow(v,-1,C)%C
def triad(a,b,C):
    assert gcd(C,138)==1 and D(a)%C==D(b)%C==0
    assert gcd(a*a-b*b,C)==1
    c=pow(a*b,-1,C)
    assert D(c)%C==0 and a*b*c%C==1
    assert gcd((a*a-c*c)*(b*b-c*c),C)==1
    assert d(a)*d(b)*d(c)%C==108**2%C
    return c
def root(x,p):return next(i for i in range(1,p) if (i*i-x)%p==0)
rows=[]
for n in range(2,N+1):
    for branch,u,v in [('P',B[n]**2-A[n]**2,B[n]**2),('T',A[n]**2-2*B[n]**2,A[n]**2)]:
        C=abs(F(u,v))
        for p in (2,3,23):
            while C%p==0:C//=p
        rows.append((n,branch,u,v,C))
count=same=opp=other=0;blocks=set()
for (n,b,u,v,C),(m,a,x,y,E) in combinations(rows,2):
    g=gcd(C,E)
    if g==1:continue
    count+=1
    h=gcd(g,u*y-x*v);k=gcd(g,u*y+x*v)
    assert gcd(h,g//h)==gcd(k,g//k)==gcd(h,k)==1
    ell=g//(h*k)
    same+=h>1;opp+=k>1;other+=ell>1
    blocks.update(q for q in (h,k,ell) if q>1)
    if h>1:assert (d(residue(u,v,h))-d(residue(x,y,h)))%h==0
    if k>1:assert (d(residue(u,v,k))+d(residue(x,y,k)))%k==0
    if ell>1:triad(residue(u,v,ell),residue(x,y,ell),ell)
print('rows,shared,same,opposite,other,distinct blocks',len(rows),count,same,opp,other,len(blocks))
for p,a,b in [(83,65,33),(307,132,268),(823,816,459)]:
    c=triad(a,b,p);s1=root(d(a),p)
    w=108*pow(s1*d(b),-1,p)%p
    assert (w*w*d(b)-d(c))%p==0
    print('p,roots,radicands,seed,ratio root',p,(a,b,c),[d(t)%p for t in (a,b,c)],s1,w)
    if pow(d(b)%p,(p-1)//2,p)==1:
        s2=root(d(b),p);s3=108*pow(s1*s2,-1,p)%p
        assert (s3*s3-d(c))%p==0
        print('direct',s1,s2,s3)
# Constructed CRT test with mixed local square status for the second seed.
ps=(83,307,823);M=prod(ps)
def crt(xs):return sum(x*(M//p)*pow(M//p,-1,p) for x,p in zip(xs,ps))%M
r1=crt((65,132,816));r2=crt((33,268,459));s1=crt(tuple(root(d(a),p) for a,p in zip((65,132,816),ps)))
r3=triad(r1,r2,M);w=108*pow(s1*d(r2),-1,M)%M
assert (s1*s1-d(r1))%M==0 and (w*w*d(r2)-d(r3))%M==0
print('composite',M,'roots',r1,r2,r3,'seed',s1,'ratio root',w,'PASS')
# Newton lifting of D-roots and square roots.
def lift_d(a,p):return (a-D(a)*pow(6*a**5-120*a**3-48*a,-1,p*p))%(p*p)
for p,a,b in [(83,65,33),(307,132,268),(823,816,459)]:
    a=lift_d(a,p);b=lift_d(b,p);mod=p*p;c=triad(a,b,mod)
    s=root(d(a),p);s=(s-(s*s-d(a))*pow(2*s,-1,mod))%mod
    w=108*pow(s*d(b),-1,mod)%mod
    assert (s*s-d(a))%mod==0 and (w*w*d(b)-d(c))%mod==0
print('prime-power lift PASS')
