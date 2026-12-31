# Local sextic information loss at p=83 and a global entropy criterion

Continues translated_simultaneous_correction_gap2_witness.md and
translated_companion_correction_gap_rank_and_deleted_prime.md.
Same progression \(Q_k=[864k+3]P+T\).
AI-assisted with ChatGPT. This is an information-theoretic restatement and exact local calculation,
not a proof of absolute signs or a claim of positive entropy rate.

At an inert prime let \(S_p\) be the indicator of a positive odd
valuation of F, \(A_p\) the eligible distinct-prime hit indicator,
and \(B_p=A_p\oplus S_p\) the correction bit. Define information loss
\(H(S_p\mid B_p)\) by ordinary Shannon entropy of the limiting
single-index empirical distribution, base 2.

## Exact p=83 calculation

The complete reduction cycle has length 13, with four F hits:

| k mod 13 | t mod 83 | eligibility | D'(t) mod 83 | homogeneous F mod 83^2 at k | next return F mod 83^2 |
| ---: | ---: | --- | ---: | ---: | ---: |
| 0 | 65 | no | 78 | 6225 | 415 |
| 1 | 18 | yes | 5 | 3901 | 2407 |
| 11 | 18 | yes | 5 | 4067 | 3154 |
| 12 | 65 | no | 78 | 2241 | 4731 |

**Correction, 28 December 2026. Proof given, independent human review pending.**
The last two columns are raw ladder outputs. Their scale changes on return.
For $k=h+13j$, divide the homogeneous value by the sixth power of its
denominator unit **before** taking differences. For example the first
two denominators for $h=0$ are 49 and 69 modulo 83. The affine values
$D(t_k)/83$ are 40 and 50 modulo 83. Here $D(t)=t^6-30t^4-24t^2-1$.

| h | Constant A | Slope B | $j=-A/B\bmod83$ |
|---:|---:|---:|---:|
|0|40|10|79|
|1|35|29|36|
|11|33|54|4|
|12|25|73|44|

To see linearity, take the parameter $z=-x/y$ at O. Exact rational
addition gives $z(39P)=7\cdot83\bmod83^2$. A step in j adds
$[288](39P)$, of formal depth one. Write $864h+3=39q+r$,
$0<r<39$. At $(x,y)=rP$ the translated parameter is $t=1-2/x$.
The invariant differential $dx/(2y)$ has leading term $dz$ at O,
so the first-order change of t is $(4y/x^2)dz$. Hence
$$
 t_{h+13j}\equiv 1-2/x+(4y/x^2)(q+288j)z(39P)\pmod{83^2}.
$$
Taylor expansion gives $D(t_{h+13j})/83=A+Bj\bmod83$.
The [replay](../code/verify/pr93_translated_gap2_replay.py) also checks
every digit by a separate projective calculation. All four slopes
are units. At each subsequent depth the step multiplied by 83 lifts
one level deeper, with the same nonzero leading coefficient after
division by the corresponding power of 83. Thus exactly one of the
83 next digits increases the valuation at each stage.
In each of the four hit classes the exact positive
valuation geometric law gives odd parity with probability 83/84
and positive even parity with probability 1/84. Outside those
classes (9/13 of samples), both bits are zero.
Consequently the joint table of \(S_p,B_p\) is

| | B_p=0 | B_p=1 |
| --- | ---: | ---: |
| S_p=0 | 379/546 | 1/546 |
| S_p=1 | 83/546 | 83/546 |

With \(h_2(x)=-x\log_2x-(1-x)\log_2(1-x)\),
\[
H(S_{83})=h_2(83/273)\simeq0.8861606633,
\]
\[
H(S_{83}\mid B_{83})
=\frac{11}{13}h_2(83/462)+\frac{2}{13}h_2(83/84)
\simeq0.5891422978.
\]
The retained mutual information is .2970183656 bits,
and the fraction of marginal entropy lost is .6648256035.
The optimal single-bit prediction error is
\((83+1)/546=2/13\). These results refer to the single bit
with no index/residue supplied. With the residue mod 13 known,
eligibility is known and the XOR is reversible:
\(H(S_{83}\mid B_{83},k\bmod13)=0\).
In particular no claim of positive dynamical entropy or
irrecoverability from the clock history is made.

## Global finite-prime observer obstruction

Let \(G\) denote the real sextic sign bit at a sampled index,
with \(G=1\) for \(g_F=+1\). Its marginal negative logarithm
entropy is \(h_2(1-2c)\simeq0.7295956\) bits.
For any finite set of primes and any finite collection of lags,
let \(Y\) be the vector of their correction bits.
Each finite-depth approximation to Y is periodic in the progression
index. Real rotation is equidistributed on each residue class,
so G is independent of each such approximation. At the fixed
primes, high valuation digits have vanishing limiting duty,
giving independence of the exact finite vector:
\[
H(G\mid Y)=H(G)=h_2(1-2c).
\]
No finite local observer of this kind can predict G with a
smaller error than \(1-2c\simeq.2038673\).
The full *correction sign* \(C_O\), on the other hand, would
satisfy \(H(G\mid C_O)=0\) under eventual W=-1. This is the
entropy form of the non-approximability criterion. If C_O
were approximable arbitrarily well in upper-density disagreement
by finite local products, the full real bit would become
predictable from a finite local observer, contradicting the
fixed positive error. Equivalently, under eventual negativity
every such predictor has error at least 1-2c in predicting C_O.

This reformulates the uncontrolled infinite-prime compensation:
the entire missing real information would have to arise from
the infinite tail, despite no finite local observation containing
any real-phase information. Finite-coordinate equidistribution
does not justify moving the infinite prime product through the
orbit limit; weak limits can lose the finite-at-each-index parity.
The two entropy statements therefore do not complete a proof.
No independence assumption between the actual full prime products
is used. Independent review pending.
