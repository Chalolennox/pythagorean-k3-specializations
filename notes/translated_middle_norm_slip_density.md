# Translated middle progression: norm-driven disagreement and isolated agreements

2026-12-18. Builds on translated_companion_triple_gap_dichotomy.md and triple_norm_intersection_invariant.md. AI-derived, independent review pending. New exact relative-sign statistics only; no absolute sign infinitude.

## 1. Exact population and mean

Take m=864k+3, Q_m=mP+T, t_m=1-z(Q_m), W_m original and V_m nodal companion, R_m=W_m V_m. The local clock from the triple theorem gives C2=+1 and C3=-1 at every such middle index; the exceptional prime 767397887 can occur on the translated orbit only at indices 4 or 44 mod48, whereas m=3 mod48. Thus all inherited eligible supports agree at the same index throughout this population, and exactly R_m=-sign(d_m). This extends the small triple-agreement interval to its whole fixed middle residue class, not to other residue classes. No t=+/-1 occurs on it (these require m=0 or +/-1).

Let alpha,beta be the two real roots of N(t) (the octic of full_circle_nodal_transfer.md), with -1.043<alpha<-1.041 and .958<beta<.960. Then d<0 precisely when z lies in (0,1-beta) or (2,1-alpha). Let
```
f(s)=2/sqrt(s^4-2s²+2)
M=integral_0^infty f(s) ds
u(z)=integral_0^sqrt(z) f(s) ds / M
a=u(1-beta)+u(1-alpha)-u(2).
```
By the real irrational-rotation property, conditional agreement frequency on the progression is exactly a, disagreement frequency 1-a, and mean R is 2a-1. Numerical quadrature (not a certified decimal enclosure):
```
alpha=-1.04193211457701484323
beta=0.95864694974492206150
M=4.03646165391166743031
a=0.07685480232922639100
1-a=0.92314519767077360900
mean R=-0.84629039534154721801
```
The corresponding densities among ALL indices contributed by this one progression are a/864 and (1-a)/864, not a and 1-a. The earlier small z region (0.001,0.04) is wholly contained in the agreement set.

## 2. Exact absence of successive agreements on this progression

Use normalized real circle coordinate with T at 0; the two sheets at coordinate z correspond to +/-u(z)/2 modulo 1. Because P+T has z=2, a normalized angle of P is theta=u(2)/2=(1-u(1))/2, up to orientation. The agreement set is the union A of the circle intervals
```
[-u(1-beta)/2,+u(1-beta)/2]
[theta,u(1-alpha)/2]
[-u(1-alpha)/2,-theta]
```
(with endpoints irrelevant for density). Its measure is a. The shift between successive middle samples is delta={864 theta}, up to sign.

A rational trapezoid certificate bounds theta and delta:
```
0.2956798629667 < theta < 0.2956798837466
0.4674016032482 < delta < 0.4674195569820
```
(rounded outwards from exact rational bounds; see below). In particular M>4. Since f(s)<=2 globally, 1-beta<.042 and sqrt(.042)<.21 imply u(1-beta)/2<.0525. Also sqrt(1-alpha)-sqrt(2)<.016 implies (u(1-alpha)-u(2))/2<.004. Hence A is contained in the three intervals (modulo 1)
```
[-.0525,.0525], [.2956,.2998], [.7002,.7044].
```
The translates by delta lie in [.4148,.5200], [.7629,.7673], [.1675,.1719] respectively (modulo 1, using the coarser bounds .4673<delta<.4675). None intersects A. The conclusion holds for the opposite orientation as well. Thus A and A+delta are disjoint, and **R_m=+1 implies R_(m+864)=R_(m-864)=-1**, whenever the neighboring index is defined. This is an exact region-specific gap law, not a statement about consecutive ordinary orbit indices or absolute companion signs.

The joint frequencies of consecutive progression samples are therefore
```
++    0
+-    a
-+    a
--    1-2a
```
so the relative agreement state changes with exact frequency 2a~0.15370960465845; the relative-sign lag-864 autocorrelation on the progression is 1-4a~0.69258079068309. No mixing or independence assumption is used.

## 3. Consequences for absolute averages (and the limitation)

Pointwise W+V=0 on opposition samples, and |W+V|=2 on agreement samples. Therefore
```
limsup_K |1/K sum_(k<K)(W_(864k+3)+V_(864k+3))| <= 2a.
```
Also |W-V|=2 on opposition samples and zero on agreements. Under eventual W=-1, the companion has limit mean 1-2a~0.84629039534155 and positive-sign frequency 1-a~92.31452% on this progression, with every negative companion sample isolated within the progression. This translates eventual negativity to a concrete large mean on the companion; proving a lower liminf positive frequency of original W, or simply liminf of the companion mean strictly below 1-2a, would contradict the hypothesis. No such absolute mean bound is established here. Common inherited eligibility cancels in R but is still present in W and V separately. A relative state change only forces one or both individual sequences to differ in parity of changes, not a particular absolute sign to change.

## 4. Exact shift certificate

Use M=I+J with I=integral_0^1 2/sqrt(s^4-2s²+2), J=integral_0^1 2/sqrt(1-2s²+2s^4) (substitution s->1/s in tail). theta=J/(2(I+J)). For polynomials A and B under the radicals, A>=1,B>=1/2, |A'|,|B'|<=4, |A''|<=8, |B''|<=20 on [0,1]. The second derivative of 2/sqrt(q) is (3/2)(q')²/q^(5/2)-q''/q^(3/2), giving absolute bounds 32,200 respectively. The composite trapezoid error with N panels is at most these bounds divided by 12N². Integer square roots bound every ordinate to 10^-12. Reproduction in pure Python:
```python
from math import isqrt
from fractions import Fraction as F
N=10000; K=10**12
def bounds(kind,M):
    s=0
    for i in range(N+1):
        p=(i**4-2*i*i*N*N+2*N**4 if kind==0
           else N**4-2*i*i*N*N+2*i**4)
        v=isqrt(4*N**4*K*K//p)
        s+=(1 if i in (0,N) else 2)*v
    a=F(s,2*N*K); err=F(M,12*N*N)
    return a-err,a+F(1,K)+err
i=bounds(0,32); j=bounds(1,200)
m=(i[0]+j[0],i[1]+j[1])
theta=(j[0]/(2*(i[1]+j[0])), j[1]/(2*(i[0]+j[1])))
shift=tuple(x*864-255 for x in theta)
assert m[0]>4
assert F(2956,10000)<theta[0]<theta[1]<F(2958,10000)
assert F(4673,10000)<shift[0]<shift[1]<F(4675,10000)
```
Executed successfully. Approximate bounds returned I=[1.6494606846074962,1.6494607379418293], J=[2.387000772636502,2.3870011059708354], delta=[.46740160324829794,.4674195569818673]. The exact rational assertions certify disjointness; the more precise frequencies above are ordinary high-precision numerical quadrature of explicit exact measures. No independent CAS or reviewer yet.
