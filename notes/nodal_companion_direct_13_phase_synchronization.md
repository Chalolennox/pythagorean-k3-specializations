# Direct odd-branch companion synchronization obstruction at the 13-primary coordinate

2026-12-16. Continues the inherited norm triple, fourth norm recurrence, and long note sections 75,87,98. The owner asks whether the variable fourth norm forces infinitely many positive companion root signs, and specifically whether permanent compensation by the inherited triple is possible. New exact single-site criterion, distinct from the previous seven-lag original-sign criterion. No actual infinite-tail conditional response bound established. Main and PR83 unchanged.

## 1. Exact reduction on odd indices

Let w_n=W(E_tn), v_n=W(V_tn), G_n=sgn d(t_n). Section75 gives v_n=G_n w_n for odd n with no exceptional correction. Let L_n be the product of the six original negative-hit local signs whose periods are divisible by13 among p<10000 (section98.2). Let T_n=w_n/L_n be the ENTIRE complement, including all other primes. Define Y_n=G_n T_n. Then v_n=L_n Y_n on odd indices. This is an exact identity, not a model of independence.

Independently executed finite-field walks at the six primes. Rows (p,r,negative residues):
83,39,[12,16,23,27]
631,338,[67,271]
1187,611,[40,571]
2549,416,[202,214]
5639,2886,[367,2519]
7867,3913,[636,3277].
Write r=a*b with a a power of13, b coprime to13. Put A=169 and K=50250144=lcm(b). For each odd h modulo K, the 169 primary phases x=n mod169 are uniform. L(h,x) is a fixed sign table; c(h)=average_x L(h,x).

## 2. Executed exact histogram and conditional bounds

Using the six rows, XOR phase masks conditioned on h, and count d(h)=number of negative L phases. Enumerated ALL 25125072 odd cofactor residues, not a sample. Histogram (d,count):
2,431808
15,15931776
28,8759184
41,2304.
Every c(h)=1-2d(h)/169 is positive. Thus the following exact conditional means over odd h hold:
C=E|c|=68244863/88461191=0.7714666988826773...,
V=E(1-c²)=851666384/2135705897=0.3987751240450876...,
(1-C)/2=10108164/88461191=0.11426665055866136....

Take any diverging prefix sequence along which d_o=conditional frequency of v_n=+1 among odd n and all conditional means m(h,x)=mean Y_n on the odd CRT cells converge (finite diagonal subsequence extraction, no assumption that full limits exist). Set mbar(h)=E_x m(h,x), and R=E_{h,x}(m-mbar)^2. Then
2d_o-1 = E L m = E c mbar + E (L-c)(m-mbar)
           >= -C - sqrt(V R).
Consequently
d_o >= max(0,(1-C-sqrt(V R))/2).
In particular R < (1-C)^2/V=25543744862724/195035487663877=0.13096972847703459... on even ONE subsequential limit implies positive upper companion positive-sign density. If all subsequential limits have R bounded strictly below that threshold, it gives positive LOWER density. All-branch lower/upper density is at least half the corresponding odd conditional lower bound.

An independent sharper necessary condition when d_o is small follows by projecting m onto the orthogonal complement of the h-only functions. Since v=L Y, pointwise |Y+L|²=4*1_(v=+1). Jensen on the cells gives E|m+L|²<=4d_o, and the projection is a contraction. The reverse triangle inequality gives
sqrt(R) >= sqrt(V)-2 sqrt(d_o),
equivalently d_o >= (max(0,sqrt(V)-sqrt(R)))²/4.
Under eventual companion negativity (or zero upper odd positive density), m(h,x)=-L(h,x) on EVERY cell, R=V exactly. Thus complete permanent compensation requires a very specific 169-phase profile, not merely some nonzero covariance. More generally any subsequential limit with R<V gives d_o>0 by this second criterion, a strictly weaker sufficient condition for positivity than R<0.1309697. The first criterion is useful for a stronger density estimate at very small R.

If the complement T were a fixed periodic product of factors with 13-free periods, then after extending K by the 13-free part of its period, real equidistribution on every progression makes Y's conditional mean independent of x. The same conclusion R=0 holds if T can be approximated arbitrarily closely in upper odd density by such finite products (conditional expectation is L2-contracting). In that case d_o>=0.11426665..., hence global positive lower density >=0.05713332... from odd indices alone. Neither property is proved for the actual T. Section98.3 excludes ALL omitted p>10000 with 13-divisible exact order <=520; high-order dependence and lack of uniform finite-to-infinite product passage remain. A purely abstract countermodel T=-G L on odd n fits every relative-sign identity and makes the companion always negative. The task is arithmetic exclusion of that compensation, not treating private prime supports as independent.

## 3. Reproducible executed calculation

Python exact finite-field arithmetic and NumPy uint64 bitmask enumeration were actually run. Each mask uses three 64-bit limbs, with no floating point comparisons. The following is a replay of the executed odd histogram core, using the rows above:
```python
import numpy as np
from math import lcm
from collections import Counter
from fractions import Fraction as F
rows=[(39,[12,16,23,27]),(338,[67,271]),(611,[40,571]),
      (416,[202,214]),(2886,[367,2519]),(3913,[636,3277])]
A=169; K=50250144; arr=[]
for r,hs in rows:
    a=1;b=r
    while b%13==0:a*=13;b//=13
    masks=[0]*b
    for j in hs:
        masks[j%b]^=sum(1<<x for x in range(j%a,A,a))
    arr.append((b,np.array([[m>>i & ((1<<64)-1) for i in [0,64,128]]
                          for m in masks],dtype=np.uint64)))
assert lcm(*(b for b,tab in arr))==K
lut=np.array([i.bit_count() for i in range(256)],dtype=np.uint8)
H=Counter()
for start in range(0,K,500000):
    idx=np.arange(start,min(K,start+500000))
    m=np.zeros((len(idx),3),dtype=np.uint64)
    for b,tab in arr:m^=tab[idx%b]
    cnt=lut[m.view(np.uint8)].sum(axis=1).astype(int)
    hist=np.bincount(cnt[idx%2==1],minlength=A+1)
    H.update({i:int(v) for i,v in enumerate(hist) if v})
assert H=={15:15931776,28:8759184,2:431808,41:2304}
den=sum(H.values())
C=F(sum(abs(A-2*j)*v for j,v in H.items()),A*den)
V=1-F(sum((A-2*j)**2*v for j,v in H.items()),A*A*den)
assert C==F(68244863,88461191) and V==F(851666384,2135705897)
print(C,V,(1-C)**2/V)
```
No new absolute sign engine, full CI or independent review. This is a quantified sufficient criterion, not proof of positive companion infinitude on the fixed thin orbit. Section91 already establishes positive lower height density on the unrestricted rational circle; do not conflate those populations.
