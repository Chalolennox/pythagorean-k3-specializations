"""AI-authored (ChatGPT), 2026-12-04; no human review.
Stdlib-only reconstruction of the executed JS diagnostics on Claude's archived
accessible-class data. Run from repository root. Python version not yet replayed;
the JS constituent calculations were executed. Runtime of Python version unmeasured.
No new prime scan, and no claim outside the data's prime cutoff.
"""
import gzip
import ast
from collections import Counter
from math import gcd,isqrt
from pathlib import Path

path=Path("notes/data/pr92_accessible_classes_1e6.txt.gz")
rows=[]
with gzip.open(path,"rt") as f:
    for line in f:
        tag,r,p,A=line.split(maxsplit=3)
        assert tag=="R"
        r,p=int(r),int(p)
        A=set(ast.literal_eval(A))
        B={(a+u)%r for a in A for u in (-1,1)}
        assert len(B)==2*len(A) and 0 not in B
        rows.append((r,p,sorted(B)))
assert len(rows)==5123
rows.sort()
def shortest(m,r):
    # Gauss reduction on basis (r,0), (m,1). Sign of b is immaterial.
    a,b,c,d=r,0,m,1
    while True:
        n=a*a+b*b
        k=(2*(a*c+b*d)+n)//(2*n)
        c,d=c-k*a,d-k*b
        if c*c+d*d>=n:return n
        a,b,c,d=c,d,a,b
def prime(n):
    return n>=2 and all(n%k for k in range(2,isqrt(n)+1))
expected=[(100,21,31,47,28,0,0,47),(1000,316,489,194,109,0,2,192),
          (10000,3203,5893,903,538,0,0,903),(100000,32132,65559,2308,1330,0,2,2306)]
for X,*want in expected:
    first=[0]*(X+1);fp=[0]*(X+1);C=Counter();alltail=set();small=set();mid=set();large=set();pd=set()
    for r,p,B in rows:
        for a in B:
            for m in range(a if a>=2 else a+r,X+1,r):
                if first[m]==0:first[m],fp[m]=r,p
                if r>X:
                    d=r//gcd(m,r);C["pairs"]+=1;pd.add((p,d));alltail.add(m)
                    (small if d**3<=X else mid if d*d<=X else large).add(m)
    f=Counter();L=Counter();rat=[]
    for m in range(2,X+1):
        r,p=first[m],fp[m]
        if not r:f["survive"]+=1;continue
        if r<=X:f["earlier"]+=1;continue
        f["tail"]+=1
        g=gcd(m,r);d=r//g
        f["small" if d**3<=X else "mid" if d*d<=X else "large"]+=1
        if g!=1:continue
        f["g1"]+=1
        L["prime_r" if prime(r) else "composite_r"]+=1
        L["r_le_2X"]+=r<=2*X;L["r_le_10X"]+=r<=10*X;L["r_gt_X2"]+=r>X*X
        L["p_le_10X"]+=p<=10*X;L["m_sq_lt_r"]+=m*m<r
        h=shortest(m,r)
        L["short_lt_r_01"]+=10*h<r;L["short_lt_r_001"]+=100*h<r
        L["short_le_Xhalf"]+=h*h<=X;L["short_le_Xthird"]+=h**3<=X
        rat.append(h/r)
    got=[f[k] for k in ("survive","earlier","tail","g1","small","mid","large")]
    assert got==want,(X,got,want)
    print("FIRST",X,got,"ALL",len(alltail),len(small),len(mid),len(large),C["pairs"],len(pd))
    print("LATTICE",X,dict(L),"upper_median",sorted(rat)[len(rat)//2])
print("PASS")
