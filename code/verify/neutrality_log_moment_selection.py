"""Run: python neutrality_log_moment_selection.py quotient_tail.csv.
Uses the previously certified quotient data, no new prime scan.
"""
import csv, math, sys
from functools import lru_cache
from collections import defaultdict
from math import gcd, fsum
@lru_cache(None)
def divisors(n):
    return tuple(sorted({d for j in range(1,math.isqrt(n)+1) if n%j==0 for d in (j,n//j)}))
rows=[tuple(map(int,r)) for r in csv.reader(open(sys.argv[1])) if r[0]!='p']
# eta=1/50, gamma=1/25. Exact integer comparisons for all thresholds.
# r^2 E <= X^(1/2-1/50)=X^(12/25), r>=X^(1/25).
for X,Y in [(1000,10000),(10000,100000),(100000,1000000),(1000000,2000000),(2000000,3000000),(1000000,3000000)]:
    # The first three are broader bins, not dyadic; the selection threshold is based on X.
    data=[r for r in rows if X<r[0]<=Y]
    print('interval',X,Y,'normalization',math.log(math.log(Y)/math.log(X)))
    for b in (0,1):
        masses=defaultdict(list); counts=defaultdict(int); maxidx=defaultdict(int)
        for p,N,d,I,x,y,e0,e1,cyclic,e,f,a,j0,i0,j1,i1 in data:
            K=I//(e0,e1)[b]
            if cyclic: E=K
            else:
                j,i=((j0,i0),(j1,i1))[b]
                c=gcd(e,f,a,j,i)
                assert K%c==0 and K%(c*c)==0
                E=K//c
            assert K%E==0 and I%K==0
            wt=(2 if y else 1)*K*math.log(2*I)**2/N
            if (I*I*E)**25 <= X**12:
                category='direct'
            elif any((r:=K*s)**25>=X and (r*r*E)**25<=X**12 for s in divisors(I//K)):
                category='selected'
            elif (E**3)**25 <= X**12 and E**25 >= X:
                category='common_exponent'
            elif K**100 <= X**23 and any(r**25 >= X**3 and r**100 <= X**13 for r in divisors(K)):
                category='common_divisor'
            elif (K*K*E)**25>X**12:
                category='large_common'
            else:
                category='rough_cofactor'
            masses[category].append(wt);counts[category]+=(2 if y else 1);maxidx[category]=max(maxidx[category],I)
        result={k:fsum(v) for k,v in masses.items()};total=fsum(result.values()); norm=math.log(math.log(Y)/math.log(X))
        print(b, 'mass normalized',total/norm,'covered fraction',(result.get('direct',0)+result.get('selected',0)+result.get('common_exponent',0)+result.get('common_divisor',0))/total,'categories',{k:(round(v/norm,8),counts[k],maxidx[k]) for k,v in result.items()})
