# Million-index companion truncated-sign dataset and cutoff holdout model

2026-12-16. Owner requests a factorization-free dataset using the exact fourth sign. Actually compiled and executed C++ finite-field scans at 100000 and 200000 and Python/NumPy million-index replay in container. Source scan archived in code/verify/pr93_companion_cutoff_scan.cpp, summary in notes/data/pr93_companion_cutoff_summary.csv. The complete compressed per-index CSV (1,000,000 rows, 28 columns) and source/reproduction bundle were provided in chat rather than uploading a 4.8 MB compressed binary via the UTF-8-only connector. No main or PR83 change. Independent review pending.

Original branch J, P=(1,1), t=1-x(nP). For p>=5 other than23, select D(t)=0 and chi_p(2t(1-t²))=+1. Split the counts using chi_p(69), then chi_p(t(-t³+30t+2)) as in the inherited norm triple. For each prime enumerate t in F_p (using even D), then walk the full cyclic orbit when there is an eligible root. Store (p,r,n mod r,component). Exact 200000 scan: 1191 active primes, 2760 hit classes, 5809 complete cyclic walks. The separate 100000 run yields 642 active primes,1474 hit classes and agrees row-for-row with the restriction of the 200000 run. The 10000 scan count agrees with archived 74 active primes. The exclusion of23 uses the archived original branch local theorem.

For each n=1..1000000 record each inherited prime count at cutoffs 1000,10000,50000,100000,200000, original truncated sign W_X=(-1)^(sum counts), fourth sign R=(-1)^(n+1)G, companion truncated sign V_X=R W_X. All indices are below first exceptional class representative12930364. G=sgn d is computed with the certified theta interval from section94 and real arcs from section95.1. Use midpoint integer theta numerator 295679873525343671087845236259204207 over 10^36, so at n the angle error <=n/10^36; endpoints are certified intervals. No ambiguous comparisons in all million indices. Minimum midpoint distance from any certified endpoint bound was 3.3611951334e-9. Exactly 76857 negative G values; 500001 negative fourth signs. Independent exact rational addition n=1..12, direct homogeneous sextic congruences at EVERY prime <=200000 and both splitting characters reproduced all 36 component counts; direct rational sign of d also agreed. This is not factorization of large orbit values.

Counts at cutoffs in summary CSV; last cutoff has 497353 positive companion signs, odd 325391/500000 (65.0782%), even171962/500000 (34.3924%), joint positive339290/1000000. Ten successive blocks of 100000 have companion fractions .49566,.49707,.49829,.49689,.49722,.49735,.49809,.49994,.49638,.49664. Overall Pearson correlation of W_200000 and R = -.0056794743; within odd/even it is -.0004437825 and -.0009166080 respectively. Real-sign independence conditional on parity predicts .497521712136 from the observed original conditional means, actual .497353, difference -.000168712136. Balance over both parities is partly structural since R is near balanced and finite periodic W is equidistributed with G, not independent evidence of true full root-number balance.

Exploratory model: fit log(mean W_X) = a+b log log X separately for odd and even indices using ONLY the first three cutoffs. All observed means are positive. Odd coefficients a=1.2065216414,b=-.8834731889; even a=1.0226549514,b=-.7990849629. Combine the fitted means with exact real-sign frequencies conditional on parity, assuming no real-sign association. Predictions for held-out cutoff100000 .4981557494 versus actual .498026; cutoff200000 .4978564681 versus actual .497353. Errors .012975 and .050347 percentage points. Formal model tends to .5 as X increases, NOT a verified extrapolation to full global signs. New shells 50000..100000 and100000..200000 flip 2.7673% and2.7553% of sampled signs. Full omitted product could still flip all positive truncated signs; no uniform tail estimate or full-label validation. In particular matching held-out prime cutoffs does not demonstrate prediction of untruncated root numbers. If the actual tail had upper discrepancy below the positive fraction on a growing prefix, it would give a positive density conclusion, but no such estimate is established.

Replay core (after scan, using Python NumPy and the archived endpoints; the chat reproduction bundle also contains exact first-12 checks, all block summaries and CSV writer):

```python
import numpy as np
from fractions import Fraction as F
N=1000000; S=10**36
theta=295679873525343671087845236259204207
scale=lambda s:int(F(s)*S)
a=tuple(map(scale,['.03587063493298','.03587063493362']))
b=tuple(map(scale,['.20176336024287','.20176336024333']))
c=tuple(map(scale,['.20432012647449','.20432012647489']))
arcs=[(b,c),((S//2-a[1],S//2-a[0]),(S//2+a[0],S//2+a[1])),((S-c[1],S-c[0]),(S-b[1],S-b[0]))]
G=np.ones(N,dtype=np.int8)
for n in range(1,N+1):
    q=n*theta%S
    for (l0,l1),(r0,r1) in arcs:
        if q+n<l0 or q-n>r1:continue
        assert q-n>l1 and q+n<r0
        G[n-1]=-1;break
odd=np.arange(1,N+1)%2==1
R=G*np.where(odd,1,-1)
rows=np.loadtxt('prime_clocks_200k.csv',skiprows=1,delimiter=',',dtype=np.int64)
counts=np.zeros((N,3),dtype=np.uint16);start=0;means=[]
cuts=[1000,10000,50000,100000,200000]
for cut in cuts:
    end=np.searchsorted(rows[:,0],cut,side='right')
    for p,r,j,k in rows[start:end]:counts[j-1::r,k-1]+=1
    start=end
    W=1-2*(counts.sum(axis=1)%2).astype(np.int8);V=W*R
    means.append([W[odd].mean(),W[~odd].mean()])
    print(cut,np.sum(W==1),np.sum(V==1),np.sum((W==1)&(V==1)))
x=np.log(np.log(cuts));means=np.array(means);fit=[]
for y in means.T:
    slope,intercept=np.polyfit(x[:3],np.log(y[:3]),1)
    fit.append(np.exp(intercept+slope*x))
print(.5+.25*(fit[0]*R[odd].mean()+fit[1]*R[~odd].mean()))
```

Build: g++ -O3 -std=c++17 code/verify/pr93_companion_cutoff_scan.cpp -o scan; ./scan 200000 > prime_clocks_200k.csv. No full CI, no unconditional absolute companion positivity on the fixed orbit. The practical model prediction is roughly 50% positive, conditional on absence of a systematically compensating far tail.
