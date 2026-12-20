# Original correction: a BDS collision-complexity obstruction

Uses original_sextic_symmetric_difference_parity_carrier.md.
Same original nP branch, \(C_n=(-1)^{|A_n\triangle I_n|}\), with
\(W_n=(-1)^n g_F(n)C_n\). No assertion of absolute sign infinitude.
Independent review pending.

For binary signs and a max-norm closeness threshold strictly between
0 and 2, the BDS correlation integral is the collision probability
of length-m sign blocks:
\[
B_m=\sum_{w\in\{-1,+1\}^m}p(w)^2.
\]
Here p(w) is the limiting natural block frequency when it exists.
Equivalently, using the empirical block histogram counts N_w from
M overlapping blocks, B_{m,N}=sum_w N_w(N_w-1)/(M(M-1)).
The conventional i.i.d. benchmark is B_m=B_1^m; for fair bits
B_1=1/2. We use the collision functional itself, not a normal
approximation or a hypothesis-test p-value. Standard BDS definition:
https://mathworld.wolfram.com/BDSTest.html .

## Conditional theorem

Under eventual W_n=-1 the full correction is eventually
\(C_n=-(-1)^n g_F(x_n)\), where \(x_n=x_0+n\theta\bmod1\) and
g_F positive precisely on (c,1-c). Each fixed starting parity
has an irrational orbit; length-m blocks are cut at at most 2m
shifted boundaries. Each parity gives at most 2m distinct words,
so their union has at most 4m. Equidistribution gives every limiting
frequency. Cauchy-Schwarz yields
\[
B_m\ge 1/(4m),\qquad B_1=1/2,\qquad
-\log_2 B_m\le\log_2(4m).
\]
The block collision entropy rate is therefore zero. For m>=5
this lower bound is strictly larger than the fair-i.i.d.
benchmark 2^{-m}. It is a polynomial *lower bound*, not an
assertion of an upper decay rate for every irrational rotation.
If the actual full sequence's limiting collision probability for
even one m satisfies \(B_m<1/(4m)\), eventual negativity is impossible.
Alternatively, disagreement with any one of the exact conditional
collision formulas also suffices.

For the selected translated progression, the paired correction under
eventual negativity has six boundary phases, so the same reasoning
gives a joint block collision lower bound 1/(6m); on each fixed
parity of original branch, the single carrier lower bound is 1/(2m).
These are conditional conclusions for actual full correction words.

## Exact finite-dimensional reference

code/verify/pr93_original_correction_bds.js uses the previously
certified bounds .39805<c<.39808, .2956798<theta<.2956799.
It orders all cuts exactly using integer affine interval arithmetic,
assigns both parity words to every cell, and computes the exact
quadratic matrix for B_m in the phase vector (1,c,theta).
For example, using p=1-2c,
\[
B_2=2p^2+2(1/2-p)^2.
\]
Approximate evaluations for illustration:
m 1,2,3,4,5,6,8,12,16,20; respectively
.5,.2585128993,.1377693489,.0963869222,.0673173125,
.0466772491,.0397171206,.0281096229,.0193028794,.0137807840.
At m=8, the effective number of blocks is ~25.18 rather than 256,
and B_8 is ~10.17 times the fair-i.i.d. collision mass.

This exact reference can be compared with finite-prime datasets or
complete-sign archives. No such comparison using a long
*untruncated* correction dataset has been performed. Rejection of
i.i.d. on its own has no force against eventual negativity: the
hypothesis already predicts strong dependence. A finite observed
deviation can always lie before a hypothetical cutoff. The useful
direction is a rigorous asymptotic collision bound for the actual
correction that conflicts with the conditional reference, or
infinitely many distinct forbidden words. A prime-independent
random model and BDS p-value do not justify this bound.

The interval certificate ran successfully, including all listed
dimensions. No network access or large orbit factorization required.
