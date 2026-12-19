"""Exact period-L approximation and lag flip of the intermediate eligible tail.
Uses the complete modular scan in pr93_translated_middle_cutoff_mean.py.
No claim about the all-prime tail or independent review.
"""
from pr93_translated_middle_cutoff_mean import scan
from fractions import Fraction
from math import gcd,lcm
from itertools import combinations
rows=[(p,d,*h) for p,r,d,*h in scan(10000) if p>1000]
assert len(rows)==28
L=58087565190655
A=lcm(*(gcd(d,L) for p,d,*h in rows))
rs=[(p,d,gcd(d,L),d//gcd(d,L),h) for p,d,*h in rows]
group=[];left=set(range(len(rs)))
while left:
    S={left.pop()}
    while True:
        X={j for j in left if any(gcd(rs[i][3],rs[j][3])>1 for i in S)}
        if not X: break
        S|=X;left-=X
    group.append(sorted(S))
assert max(map(len,group))<=2
def factor(a,ids):
    p,d,g,u,h=rs[ids[0]]
    ha=[x for x in h if x%g==a%g]
    if len(ids)==1:return Fraction(u-2*len(ha),u)
    q,e,f,v,t=rs[ids[1]]
    hb=[x for x in t if x%f==a%f]
    matches=sum((x-y)%gcd(d,e)==0 for x in ha for y in hb)
    return 1-2*Fraction(len(ha),u)-2*Fraction(len(hb),v)+4*Fraction(matches,lcm(u,v))
from math import prod
# Cache each component by its dependence on a.
fs=[]
for ids in group:
    M=lcm(*(rs[i][2] for i in ids))
    fs.append((M,[factor(a,ids) for a in range(M)]))
val=[prod(f[a%M] for M,f in fs) for a in range(A)]
absval=[abs(x) for x in val]
mi=min(absval);ma=max(absval)
mean=sum(val)/A;am=sum(absval)/A
print('A',A,'groups',[[rs[i][0] for i in x] for x in group])
print('conditional min,max abs',float(mi),float(ma),'best, worst minority',float((1-mi)/2),float((1-ma)/2),'classes',absval.index(mi),absval.index(ma))
print('exact max class minority', (1-mi)/2,'min class minority',(1-ma)/2)
print('average optimal L-predictor error',(1-am)/2,float((1-am)/2))
print('all mean',mean,float(mean))
# lag L*j exact CRT by replacing hit sets with symmetric difference, mean unchanged by the L-residue baseline.
# direct unconditional means across original period are available from repo mean().

assert A==35035
assert (1-am)/2==Fraction(35260589324298097128146758785402072346433544783345072761161,603005534117956659525168709002807075751234772556944851488197)
assert absval.index(mi)==52 and absval.index(ma)==0
# Unconditional private clocks force period factors on every L-coset.
from math import prod
private=[(p,d) for p,d,g,u,h in rs if g==1 and gcd(d,len(h))==1
         and all(q==p or gcd(d,v)==1 for q,e,f,v,t in rs)]
P=prod(d for p,d in private)
assert len(private)==14
assert P==7004681679371859757891744931557535317134127
print('period factors',private,'product',P)
def calc(q):
    D=[]
    for p,d,g,u,h in rs:
        hs=set(h); hs^={(x-q*L)%d for x in h}
        D.append((p,d,g,u,sorted(hs)))
    old=rs[:];rs[:]=D
    ff=[]
    for ids in group:
        M=lcm(*(rs[i][2] for i in ids))
        ff.append((M,[factor(a,ids) for a in range(M)]))
    rs[:]=old
    vals=[prod(f[a%M] for M,f in ff) for a in range(A)]
    d=(1-sum(vals)/A)/2
    return d,(1-max(vals))/2,(1-min(vals))/2,(1-vals[52])/2

d,mi,ma,a=calc(1)
assert d==Fraction(36967826337141003465466716494770283119454413524716930043682,334336358814227998996914051364937625511139167902446441250779)
print('L-lag flip density',d,float(d),'class52',float(a), 'min/max',float(mi),float(ma))
print('PASS')
