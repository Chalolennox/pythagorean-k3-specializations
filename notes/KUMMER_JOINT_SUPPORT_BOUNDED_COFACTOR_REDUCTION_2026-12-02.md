# General joint support: bounded-cofactor reduction and isolated rough-prime core

Proof given, human review pending. Same hypotheses as KUMMER_COMPOSITE_INDEX_SIEVE_2026-12-02.md and KUMMER_JOINT_SUPPORT_LOGARITHMIC_BOUNDARIES_2026-12-02.md: characteristic-zero independence of P,U, finite-index joint affine adelic image over the fixed eligibility field F, and Dedekind zeta GRH for the relevant torsor orbit fields. No additional analytic conjecture. Unlike the near-critical reduction in KUMMER_SMITH_ROUGH_AND_SPARSE_SIEVE_2026-12-02.md this is about unweighted general joint-index support, with no accessibility or d_p hypothesis. No full support tightness, S2, (L), (PG), (M), or Problem H theorem.

## 1. Setup

At a degree-one good prime of F with rational norm p in (X,2X], put D_p=|<Pbar,Ubar>|, R_p=N_p/D_p, and write Q_p=J(F_p)/<Pbar,Ubar>=Z/a x Z/b with a|b. Then R_p=ab. All estimates below count degree-one primes, with normalization X/log X; a finite union over eligibility fields and lifts gives the corresponding rational-prime estimates. Ignore finitely many fixed bad primes. Let log denote natural logarithms and fix delta>0.

The archived rank-two height bound gives
#{p~X:R_p>sqrt X(log X)^delta} << X/[log X (log X)^(2delta)],
since D_p<<sqrt X/(log X)^delta and the number of primes with subgroup size at most T is O(T^2/log X). Thus outside a density-zero set we may assume R_p<=sqrt X(log X)^delta, and hence a<=X^1/4(log X)^(delta/2).

## 2. Tight smaller Smith invariant

The archived composite bound is
sum_{p~X} F_m(p) <<_eps X/(m^(3-eps) log X)+sqrt X m^(1+eps)log^C X,
where F_m=C_m/phi(m) counts exact order m characters divided by phi(m); uniform for m<=X^b0 for any fixed b0<1. If m|a then F_m>=m. Consequently
#{p~X:m|a} <<_eps X/(m^(4-eps)log X)+sqrt X m^eps log^C X.
Fix integer A>=2 and take 0<eps<1/2. Sum over actual m=a>A up to X^1/4(log X)^(delta/2); after dividing by X/log X the main term is O_eps(A^(-3+eps)), and the error is O(X^(-1/4+eps/4) polylog X)=o(1). Including the discarded height tail, limsup_X of the normalized count with a>A is O_eps(A^(-3+eps)). The constants do not depend on A. Thus the smaller Smith invariant is tight.

## 3. Tight smooth part of b and all intermediate prime factors

Fix integer B>=2 and fixed 0<eta<1/12; let V=X^(1/4-eta) and Z=V/B. If the part s of b supported on primes <=Z satisfies s>B, multiply its prime factors with multiplicity until the product first exceeds B. This yields m|b with B<m<=BZ=V. The composite sieve bounds the union over these m, after normalization, by
O_eps(B^(-2+eps)+X^(-1/2)V^(2+eps) polylog X).
Choose eps sufficiently small depending on eta (and <1/2); the second term is o(1). Therefore the limsup of normalized count with s>B is O_eps(B^(-2+eps)), uniformly in fixed B.

Let W=X^1/4/(log X)^delta. For sufficiently large X, Z<W. The sharpened prime-level sieve of the logarithmic boundaries note gives the normalized number of primes with any divisor q of R_p in (Z,W] at most
O(1/(Z^2 log Z)+W^2/sqrt X)=o(1).
Since prime divisors of b and R_p coincide, outside this set the entire part of b supported on primes <=W is exactly s. Thus write b=s t, s<=B, with every prime factor of t>W. This controls high powers in s too; it is not merely a bound on distinct small prime divisors.

## 4. Bounded cofactor and near-quarter two-prime band

Outside the union of the exceptional sets in sections 1–3, a<=A, s<=B, R_p=ab<=sqrt X(log X)^delta, and t has all prime factors >W. Since W^3>X^1/2(log X)^delta for sufficiently large X, t has at most two prime factors counted with multiplicity. Since a<=A<W and a|b, a|s, so every rough prime occurs in the larger Smith invariant only (the rough part of Q_p is cyclic). Put c=as<=AB. Then R_p=c, cq, or cqr, including q=r, with q,r>W. In the two-factor case q<=r, so r<=R_p/q<=X^1/4(log X)^(2delta). In particular both q,r lie in (X^1/4/(log X)^delta, X^1/4(log X)^(2delta)].

For every fixed C sufficiently large take A=floor(C^(2/5)), B=floor(C^(3/5)); then AB<=C. The limsup normalized exceptional count is O_eps(C^(-6/5+3eps/5)), by the bounds for a and s (the a bound actually has loss 2eps/5). All height and intermediate-band errors tend to zero for fixed C. For every fixed delta>0 the remaining indices are therefore of the displayed three shapes with c<=C, up to exceptional normalized limsup tending to zero as C->infinity. Equivalently for any target logarithmic margin D>0 use delta=D/2 to confine both two-factor primes between X^1/4/(log X)^D and X^1/4(log X)^D. The order of limits is essential.

## 5. Exact residual support target

For fixed D>0, to prove joint-support tightness it now suffices to control, for each fixed positive integer c, the two families
(i) R_p=cq, q>X^1/4/(log X)^D, q<=sqrt X(log X)^D;
(ii) R_p=cqr, with q,r in the logarithmic quarter band of section 4 (allow equality).
It suffices that each family's normalized prime count tends to zero; then a finite union over c<=C followed by C->infinity closes the original support tail. Conversely tightness forces these growing-q families to have density zero. The bounded-index family R_p=c contributes nothing to the support tail once the tail cutoff exceeds C. The dyadic assertion yields the usual p<=X assertion by removing the small initial range and summing finitely many dyadic bands with adjusted margins.

In particular any q above X^1/4(log X)^D in the original power window can be treated as the unique rough prime of an exact bounded-cofactor index, up to arbitrarily small upper density. This is a general support reduction, not the near-critical accessibility reduction already archived. It neither proves that the isolated-prime family has density zero nor crosses the quarter-power boundary. The critical two-prime band is also open. No numerical computation required or claimed; no PR83 modification. Human review pending.
