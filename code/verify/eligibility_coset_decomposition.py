#!/usr/bin/env python3
"""Exact radical-sign enumeration of F.5/F.57(b') group.
Assumes established degree 24576 and three radical relations. No floating point.
Normalize the three products T_i/s(a_i) to the same sign by choosing radicals.
A_i signs on sqrt(1 +/- a_i); C_i on sqrt(1+a_i^2); G_i on sqrt(gamma(a_i)).
Only relaxed square-coordinate candidates, NOT actual orbit accessibility.
"""
from itertools import permutations,product
from collections import Counter,defaultdict
from fractions import Fraction
from math import prod
SIG=(-1,1)

def main():
    fibres=0; size=0; strata=defaultdict(Counter); modes=Counter();hist=Counter();support=Counter()
    for perm in permutations(range(3)):
      for eps in product(SIG,repeat=3):
        if prod(eps)!=1:continue
        for A in product(SIG,repeat=6):
          for C in product(SIG,repeat=3):
            eta=[A[i]*A[i+3]*C[i]*eps[i] for i in range(3)]
            if len(set(eta))!=1:continue
            eta=eta[0]
            # all A,C product = eta; R3 fixes product of G signs
            gprod=eta*(-1)**(sum(e==-1 for e in eps)//2)
            for zeta in SIG:
              # zeta=(-1/p), eta=(-3/p)
              residue={(1,1):1,(1,-1):5,(-1,1):7,(-1,-1):11}[(zeta,eta)]
              plus=[int(perm[i]==i and eps[i]==1 and A[i]==C[i]==1) for i in range(3)]
              minus=[int(perm[i]==i and eps[i]==1 and A[i+3]==C[i]==1) for i in range(3)]
              w=[2*(plus[i]+zeta*minus[i]) for i in range(3)]
              n=2*(sum(plus)+sum(minus)); k=sum(v!=0 for v in w)
              gs=[g for g in product(SIG,repeat=3) if prod(g)==gprod]
              signed=[sum(v*s for v,s in zip(w,g)) for g in gs]
              assert len(gs)==4 and sum(signed)==0
              assert sum(s*s for s in signed)==4*sum(v*v for v in w)
              assert sum(s*s*s for s in signed)==24*gprod*prod(w)
              if k<3:assert sorted(signed)==sorted(-s for s in signed)
              fibres+=1;size+=4; hist[k]+=1
              d=strata[residue];d['fibres']+=1;d['active_fibres']+=bool(n);d['candidate_points']+=4*n
              d['pointwise_zero_fibres']+=k==0 and n>0
              d['pointwise_zero_mass']+=4*n*(k==0)
              d['balanced_elements']+=sum(s==0 for s in signed if n)
              d['balanced_mass']+=n*sum(s==0 for s in signed)
              d['active_elements']+=4*bool(n)
              d['signed_sum']+=sum(signed)
              d['eligible_points']+=sum((n+s)//2 for s in signed)
              d['ineligible_points']+=sum((n-s)//2 for s in signed)
              if n:
                modes[(k,tuple(sorted(signed)))]+=1
                support[(residue,k)]+=1
    assert fibres==6144 and size==24576
    print('PASS group elements',size,'base fibres',fibres,'eligibility lifts per fibre',4)
    print('All fibres: exact signed mean 0, variance sum(w_i^2), third moment 6*gprod*prod(w_i)')
    print('nonzero coefficient counts (including inactive):',sorted(hist.items()))
    print('residue, fibres, active fibres, all candidate point mass, pointwise zero active fibres, pointwise zero mass, balanced active elements, balanced mass, eligible, ineligible')
    keys=['fibres','active_fibres','candidate_points','pointwise_zero_fibres','pointwise_zero_mass','balanced_elements','balanced_mass','eligible_points','ineligible_points']
    total=Counter()
    for c,d in sorted(strata.items()):
        print(c,*[d[k] for k in keys]);assert d['signed_sum']==0;total.update(d)
    print('total',*[total[k] for k in keys]); print('mean points per element',Fraction(total['candidate_points'],size),'eligible',Fraction(total['eligible_points'],size),'ineligible',Fraction(total['ineligible_points'],size))
    print('active fibre patterns: k, four signed sums, count')
    for k,v in sorted(modes.items()):print(*k,v)
    print('active fibres by residue and k:',sorted(support.items()))
    print('PASS exact finite radical quotient; no actual accessibility or prime-average claim')
if __name__=='__main__':main()
