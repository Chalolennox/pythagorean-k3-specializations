# Repeated rough prime: full-torsion stratum and exact cyclic lifts

Proof given, human review pending. Assumes the finite-index adelic affine image from earlier notes and GRH for the fixed-base nonzero torsion point orbit fields (the zero-direction permutation input in the projective sieve). No full repeated-prime closure, no (L), (PG), (M), full S2 or Problem H. No PR83 change.

## Literature check
J:y^2=x^3-2x^2+2x has c4=-32, Delta=-256, j=128, not one of the rational CM j-invariants. A. C. Cojocaru, Square-free orders for CM elliptic curves modulo p, Math. Ann. 342 (2008) 587-615, and P.-J. Wong, Square-free orders for CM elliptic curves modulo p in short intervals, Math. Z. 312:33 (2026), https://doi.org/10.1007/s00209-025-03911-7, give strong CM results that cannot simply be applied to J. Wong's remark on p.2 (checked page image) cites non-CM asymptotics under GRH, Artin holomorphy and PCC. We do not assert a uniform moving-tail estimate for our curve from that remark; an asymptotic alone without sufficiently strong error is insufficient. This is a literature lead, not a comprehensive exclusion of all non-CM results.

## Proposition 1: the rank-zero linear stratum is summable
Over the fixed base F, for sufficiently large q with full linear GL2 image let Pi_q be the permutation character on nonzero q-torsion vectors. Its mean is 1 by transitivity, degree q^2-1, and Pi_q/(q^2-1) is a nonnegative majorant of the identity linear matrix. Its degree norm equals 1. The orbit field has degree q^2-1 over F, unramified outside q and fixed bad primes, with log absolute discriminant O_F(q^2 log q), as in the zero-direction conductor note. Dedekind GRH and the prime ideal theorem yield
#{degree-one primes p~X: g_q=I} << X/(q^2 log X)+sqrt(X)log^C(Xq).
To see the normalization directly, fixed points of Frobenius count degree-one relative primes in the orbit field; higher residue degrees and prime powers only increase the nonnegative weighted count, and division by q^2-1 cancels the degree/discriminant factor in the GRH error. The result is uniform for polynomial q. The same estimate applies over Q, or by finite union over fixed eligibility fields.

For residual R=N/d=cq^2 with d between sqrt X/log^A X and sqrt X log^A X, c<=log^B X, Hasse gives X^(1/4)/log^((A+B)/2) X << q << X^(1/4)log^(A/2) X. Summing the preceding estimate over dyadic q~Y gives O(X/(Y log X log Y)+sqrt(X)Y log^C X). The whole polylogarithmic band therefore costs X^(3/4) polylog X. Multiplication by log^(2A) X/X gives a summable dyadic contribution. This discards the entire g_q=I subclass whether or not the quotient is cyclic. This does not discard nonidentity rank-one g_q-I, which can have a cyclic quotient of order q^2.

## Proposition 2: exact rank-one lift probability
Set R=Z/q^2, and consider the 2 by 4 matrix C=[g-I | a | b]. Assume g0-I has rank one over F_q and both a0,b0 are in its image. Each of the eight entries has q independent lift choices under full affine Haar; all lifts of g0 are invertible. Pick a pivot column v of g-I whose reduction is nonzero. It is primitive over R, so its annihilator is the unique primitive covector line spanned by (-v_2,v_1). The joint quotient admits a cyclic quotient of order q^2 precisely when this covector annihilates every column. Equivalently each of the three remaining determinants det(v,w) vanishes modulo q^2. For each fixed lift of v there are q choices of lift for each other column satisfying its determinant condition: the determinant was already zero mod q, and its q-digit equation is a nonzero linear functional of the two free digits of w. Thus exactly q^2*q^3=q^5 out of q^8 lifts pass. This proves the conditional probability q^-3, including unipotent and semisimple rank-one linear strata, without any independence assumption beyond full Haar.

The mod-q rank-one stratum has q^3-2q-1 matrices out of |GL2(F_q)|=(q^2-1)(q^2-q), by counting nonidentity unipotents and diag(1,d) classes with d!=0,1. Conditional on this stratum, the two translations lie in the image independently with probability q^-2. The exact full-level probability for rank-one g0-I and cyclic quotient of order q^2 is (q^3-2q-1)/(|GL2(F_q)| q^5), asymptotic to q^-6. Rank-zero g0-I is not included in this probability. Local rarity is not a uniform arithmetic estimate.

## Executed finite replay
Standalone Python script code/verify/pr92_repeated_rough_lift.py, run locally in the ChatGPT container with Python 3, exhaustive all eight lift digits for one semisimple and one unipotent instance at each q=3,5. Actual output:
```
q=3 g0=(1, 0, 0, 2) a0=(0, 1) b0=(0, 2) total=6561 passes=243 expected=243 PASS
q=3 g0=(1, 1, 0, 1) a0=(1, 0) b0=(2, 0) total=6561 passes=243 expected=243 PASS
q=5 g0=(1, 0, 0, 2) a0=(0, 1) b0=(0, 2) total=390625 passes=3125 expected=3125 PASS
q=5 g0=(1, 1, 0, 1) a0=(1, 0) b0=(2, 0) total=390625 passes=3125 expected=3125 PASS
CYCLIC JOINT-INDEX LIFT REPLAY: PASS
```
The replay verifies the finite local calculation in representative cases, not the adelic assumptions or the analytic estimate. The general lifting count follows from Proposition 2.

## Remaining issue
Rank-one g_q-I and q^2 dividing the cyclic joint quotient in the critical band is open. Hasse alone is not sufficient: for q^2 comparable to sqrt X, the interval width and spacing of multiples of q^2 are comparable. Do not confuse full q-torsion rationality with q^2 dividing group order. No uniform square-divisor tail established. Human review pending.
