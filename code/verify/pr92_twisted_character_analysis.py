#!/usr/bin/env python3
"""Claude (a language model), 2026-12-05; no human review.  Stdlib only.
Reads notes/data/pr92_twisted_nagao_1e5_output.txt (columns p, a_p, chiV, nroots from pr92_twisted_nagao.c).
chiV(p) = character of V = Ind_K^Q chi_delta (delta=(1-t)(1+t^2)) at Frob_p; Chebotarev averages give
<chiV,1>, <chiV,chiV> (=1 iff V irreducible), and <chiV*eps_d, chiV> (=1 iff V is induced from Q(sqrt d)).
Also prints Mestre-Nagao partial sums (calibration on J itself; NOT informative for J (x) V, see note)."""
import sys
from math import log
f=sys.argv[1] if len(sys.argv)>1 else "notes/data/pr92_twisted_nagao_1e5_output.txt"
rows=[tuple(map(int,l.split())) for l in open(f)]
rows=[r for r in rows if r[0] not in (5,7,23)]
n=len(rows)
mean=lambda xs:sum(xs)/len(xs)
print("primes used",n,"  <nroots>=%.3f (1: D irreducible)  <nroots^2>=%.3f"%(mean([r[3] for r in rows]),mean([r[3]**2 for r in rows])))
print("<chiV,1> = %.4f   <chiV,chiV> = %.4f"%(mean([r[2] for r in rows]),mean([r[2]**2 for r in rows])))
def leg(a,p):
    a%=p
    return 0 if a==0 else (1 if pow(a,(p-1)//2,p)==1 else -1)
out=[]
for s in (1,-1):
    for m in (1,2,3,6,23,46,69,138):
        d=s*m
        if d==1:continue
        rr=[r for r in rows if r[0]>3]
        out.append((d,round(mean([leg(d,p)*c*c for p,a,c,k in rr]),3)))
print("<chiV*eps_d, chiV> for all squarefree d with primes in {2,3,23}:",out)
for X in (1e3,1e4,3e4,1e5):
    sJ=sum(-a*log(p)/p for p,a,c,k in rows if p<=X)/log(X)
    sV=sum(-a*c*log(p)/p for p,a,c,k in rows if p<=X)/log(X)
    print("X=%d  S_J=%.3f (rank-1 calibration, expect ~0.5)  S_JV=%.3f"%(X,sJ,sV))
