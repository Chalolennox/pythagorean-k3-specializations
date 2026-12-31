# Irrational spectral obstruction to octic-companion synchronization

2026-12-18. AI-derived; independent review pending. Uses translated_octic_horizontal_aperiodicity.md, translated_octic_horizontal_root_transfer.md and translated_octic_boundary_large_prime_parity.md. On m=864k+3 write W_k for original, C_k for normalized companion, B_k=C_k C_(k+1), L_k=g_k g_(k+1). Exact identity W_k W_(k+1) B_k=L_k. The real rotation is x_k=x_0+k delta mod1. Let g(x)=-1 on [a,b] union [1-b,1-a], +1 elsewhere, and L(x)=g(x)g(x+delta).

## 1. Beyond eventual periodicity

For any periodic +/-1 predictor A_k, the mismatch density against L_k is F(1-rho)+(1-F)rho >= 1-F, where F=2(1-h-r)~0.663570901 and rho is the negative frequency of A. If the upper mismatch density of B with A is epsilon, the lower mismatch density of B with L is at least 1-F-epsilon. Hence each original sign has lower density at least max(0,(1-F-epsilon)/2). This works if B is aperiodic but approximable in upper density by periodic predictors, and even for one predictor with epsilon<1-F. In particular it suffices to be in the Besicovitch closure of periodic signs; actual eventual periodicity is unnecessary.

For any finite set of local prime clocks, the earlier valuation-depth argument gives such periodic approximation. Approximation of the FULL B by finite-prime data is not established, and cannot be inferred from pointwise stabilization of its finite products.

## 2. Single irrational frequency suffices

Let hat L(j)=integral_0^1 L(x) exp(-2pi i j x) dx. For each integer j!=0, irrational equidistribution gives
    lim (1/K) sum_(k<K) L_k exp(-2pi i j k delta) = exp(2pi i j x_0) hat L(j).
For j=4, using the certified interval ordering of the earlier notes, the negative intervals of L are
    (a,1-b-delta), (b,1-a-delta), (1+a-delta,1-b), (1+b-delta,1-a).
Thus hat L(4)=-2 sum over these four intervals of integral exp(-8pi i x) dx. Approximate value 0.4608801865 - 0.2000548258 i, modulus 0.5024265913. In particular its modulus is rigorously >0.46 (certificate below).

Set M=limsup_K |(1/K) sum_(k<K) B_k exp(-8pi i k delta)|. Since |B_k-L_k|=2 on mismatch and 0 otherwise, the lower mismatch density is at least max(0,(|hat L(4)|-M)/2). Every mismatch is an original sign flip; each index can account for at most two flips. Therefore either original sign has lower density >= max(0,(|hat L(4)|-M)/4). In particular M<0.46 suffices, and M=0 yields a lower bound approximately 0.125606648 (rigorously >0.115) on the selected progression. If W is eventually constant, B=L eventually, so M=|hat L(4)| exactly. A single nonresonance bound, not full periodic approximation, suffices.

Every periodic sequence has zero coefficient at 4delta by the geometric-series identity on residue classes; so does every bounded sequence approximable by periodic sequences in mean absolute error. This applies to finite local clock collections. It gives no automatic upper bound on the full companion: crucially, the twist itself contains the octic, whose infinite-prime parity already produces this kind of real irrational spectral line. Disjoint prime support is not independence. The proposed bound is a sufficient target, not a proof that the target holds.

## 3. Conservative certificate for the Fourier modulus

Earlier bounds give 4<M_integral<4.04, .958<beta<.960, .2956<b<.2998, .4674016032482<delta<.4674195569820. Since .2<sqrt(1-beta)<.205 and 1.414<2/sqrt(s^4-2s²+2)<1.45 on the relevant interval (lower bound also at s=0), a=u(1-beta)/2 satisfies .035<a<.038. Use rational nominal a0=.03587, b0=.29824, delta0=.46741. The nominal negative interval endpoints have same order. Changing (a,b,delta) to nominal values changes L in L1 norm by at most 8(|a-a0|+|b-b0|+|delta-delta0|)<.038237: first bound the symmetric difference of the two g sign sets, then the effect of shifting a set with four boundary points. This also bounds the Fourier coefficient error.

At nominal values the exact Fourier coefficient is evaluated by finite sums of sines and cosines. The rational Taylor calculation below, using pi within 5e-15 of P and reducing angles to [-pi,pi], has total error <1e-12 (Taylor remainders bounded by pi^31/31! and pi^32/32!, respectively, plus the pi enclosure error). It proves Re>0.4607, Im<-0.1999 and modulus>0.502, hence actual modulus>0.4637635>0.46.

```python
from fractions import Fraction as F
from math import factorial
a,b,d=map(F,('0.03587','0.29824','0.46741'))
P=F('3.141592653589795')
def trig(x,cos=False):
    x=(x+F(1,2))%1-F(1,2)
    t=2*P*x
    j=int(not cos)
    return sum((-1)**k*t**(2*k+j)/factorial(2*k+j)
               for k in range(16))
J=[(a,1-b-d),(b,1-a-d),(1+a-d,1-b),(1+b-d,1-a)]
re=-sum(trig(4*r)-trig(4*l) for l,r in J)/(4*P)
im=-sum(trig(4*r,True)-trig(4*l,True) for l,r in J)/(4*P)
assert re>F('.4607')+F(1,10**12)
assert im<F('-.1999')-F(1,10**12)
assert F('.4607')**2+F('.1999')**2>F('.502')**2
err=8*(max(abs(a-F('.035')),abs(a-F('.038')))
       +max(abs(b-F('.2956')),abs(b-F('.2998')))
       +max(abs(d-F('.4674016032482')),abs(d-F('.4674195569820'))))
assert F('.502')-err>F('.46')
```

Numerical nominal re=0.4608818202, im=-0.2000605312, error bound 0.038236455856. Rational calculation checked locally. No absolute companion root number data or independent review supplied. Full B resonance bound remains open.
