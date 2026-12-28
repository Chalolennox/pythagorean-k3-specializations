# python3 -B code/verify/orbit_allocation_density.py notes/data/pr92_orbit_allocation_scan.txt
# Python 3.10+, standard library, assertions enabled. Observed runtime about 4.6 s.
"""Exact seeded Bonferroni upper densities from orbit_allocation_scan.txt."""
from fractions import Fraction as Q
from math import gcd,lcm
from collections import Counter
from functools import lru_cache
import sys
rows=[(p,r,h) for line in open(sys.argv[1]) if line.startswith('clock ') for p,r,*h in [map(int,line.split()[1:])]]
assert len(rows)==371
M=lcm(39,84,92,6)
seed=[x for x in rows if M%x[1]==0];rest=[x for x in rows if M%x[1]!=0]
print('seed',M,seed,flush=True)
for m in (1,2,3,6,12):
 assert M%m==0
 allowed=[c for c in range(0,M,m) if all(c%r not in h for _,r,h in seed)]
 @lru_cache(None)
 def seed_counts(g):return Counter(c%g for c in allowed)
 def mass(h,r):
  g=gcd(r,M);return Q(seed_counts(g)[h%g]*g*m,r*M)
 s=Q(len(allowed)*m,M);mu=sum((mass(a,r) for _,r,h in rest for a in h),Q(0));P=Q(0)
 for i,(_,r,h) in enumerate(rest):
  for _,t,k in rest[:i]:
   g=gcd(r,t);L=lcm(r,t);inv=pow(r//g,-1,t//g)
   for a in h:
    for b in k:
     if (b-a)%g==0:
      c=(a+r*((b-a)//g*inv%(t//g)))%L
      P+=mass(c,L)
 upper=s-mu+P
 ceil=(upper.numerator*10**8+upper.denominator-1)//upper.denominator
 assert ceil == {1:75862196,2:75289086,3:74048419,6:74350364,12:76712146}[m]
 print(m,'seed',float(s),'mu',float(mu),'pair',float(P),'upper',float(upper),'rigorous ceil',f'{ceil/10**8:.8f}',flush=True)
mu=sum((Q(len(h),r) for _,r,h in rows),Q(0))
ss=sum((Q(len(h),r)**2 for _,r,h in rows),Q(0))
P=sum((Q(sum((a-b)%gcd(r,t)==0 for a in h for b in k),lcm(r,t)) for i,(_,r,h) in enumerate(rows) for _,t,k in rows[:i]),Q(0))
cov=P-(mu*mu-ss)/2
print('mean',float(mu),'sum covariance',float(cov),'variance',float(mu-ss+2*cov))
