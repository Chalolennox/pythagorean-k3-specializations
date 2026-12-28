#!/usr/bin/env python3
"""Stdlib check of W_n = (-1)^{#distinct eligible primes} = eps_n * lambda(N_n) * (-1)^{c_n}  (original branch nP)
against data/factorizations.json (status complete) and genus_independent_magma_complete.csv (n<=9).
chi_p = (2 t (1-t^2) / p), t=u/v mod p ; p=23 is exceptional (ineligible), as in the owner's notes.
eps_n=+1 for n=0,1,5 mod 6 else -1.   c_n = #{eligible p, v_p(N_n) even}.
"""
import json,csv
from fractions import Fraction
d=json.load(open('data/factorizations.json'))['entries']
rows=[e for e in d if e['orbit']=='nP' and e['status']=='complete']
W={}
for r in csv.DictReader(open('notes/data/genus_independent_magma_complete.csv')):
    if int(r['branch'])==1:W[int(r['n'])]=int(r['W_algebra'])
def addq(P,Q):
    if P is None:return Q
    if Q is None:return P
    x1,y1=P;x2,y2=Q
    if x1==x2:
        if y1+y2==0:return None
        s=(3*x1*x1-4*x1+2)/(2*y1)
    else:s=(y2-y1)/(x2-x1)
    x3=s*s+2-x1-x2;return (x3,s*(x1-x3)-y1)
pts={};R=None;Pq=(Fraction(1),Fraction(1))
nmax=max(r['n'] for r in rows)
for k in range(1,nmax+1):
    R=addq(R,Pq);pts[k]=R
def leg(a,p):
    a%=p
    if a==0:return 0
    return 1 if pow(a,(p-1)//2,p)==1 else -1
print("n  eps  lambda(N) c_n  #elig  (-1)^elig  eps*lam*(-1)^c  W_csv")
bad=0
for e in sorted(rows,key=lambda z:z['n']):
    n=e['n'];N=int(e['N'])
    # verify factorization
    ps=[int(p) for p in e['primes']]
    m=N;vals={}
    for p in ps:
        v=0
        while m%p==0:m//=p;v+=1
        vals[p]=v
    assert m==1
    t=1-pts[n][0];u,v=t.numerator,t.denominator
    elig=[];
    for p in ps:
        if p==23:continue
        assert v%p!=0
        tt=u*pow(v,-1,p)%p
        if leg(2*tt*(1-tt*tt),p)==1:elig.append(p)
    lam=(-1)**sum(vals.values())
    c=sum(1 for p in elig if vals[p]%2==0)
    eps=1 if n%6 in (0,1,5) else -1
    w1=(-1)**len(elig);w2=eps*lam*(-1)**c
    ok=(w1==w2) and (n not in W or W[n]==w1)
    if n<2: ok=True
    bad+=not ok
    print(f"{n:2d} {eps:3d} {lam:6d} {c:4d} {len(elig):5d} {w1:8d} {w2:12d}  {W.get(n,'-')}  {'ok' if ok else 'MISMATCH'}")
print("mismatches:",bad)
