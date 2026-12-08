# Logarithmic endpoint refinement of conditional joint support (2026-12-02)

Conditional implication proved below; analytic hypothesis unproved; human review pending. Refines KUMMER_CONDITIONAL_JOINT_SUPPORT_PCC_2026-12-02.md, without claiming it follows from ordinary PCC or GRH. Owner requested this refinement and a research question on PR83.

## Precise hypothesis

Keep the curve, candidate fields F, independence and full odd affine images of the preceding note. For each sufficiently large odd prime q let Theta_xi be the nonzero projective monomial characters indexed by xi in P^1(F_q). The translation characters (a,b) -> exp(2pi i lambda(ua+vb)/q) for lambda nonzero form one linear-group orbit of size q^2-1. The little-group induction from its stabilizer is irreducible (restriction to translations is multiplicity-free and transitive); distinct projective directions have disjoint translation spectra. Each L-function is zeta_{F(D)}/zeta_F with qD=uP+vU, degree q^2-1 and log conductor O_F(q^2 log q). General Artin holomorphy is unnecessary for this formulation.

Fix a nonnegative smooth compactly supported w on (1/2,3), >=1 on [1,2]. Define E_{q,xi}(X) as the sum of log Norm(v) w(Norm(v)/X) Theta_xi(Frob_v) over unramified prime ideals v of F. Its main term is zero by irreducibility and nontriviality. This definition uses primes, NOT prime powers. Omitting the fixed bad primes and q costs nothing for degree-one witnesses in (X,2X] when q<=sqrt(X) log^B X. Let E_00 denote the similarly centered prime sum for the zero-direction character, subtracting X integral w, since it is a transitive permutation character. Assume Dedekind GRH for the relevant fields (including zero-direction torsion field of a nonzero vector and F). 

(M_log): for some fixed 0<=a<2, uniformly for all sufficiently large X and odd primes q<=sqrt(X)(log X)^B with B=(2-a)/6,
sum_{xi in P^1(F_q)} |E_{q,xi}(X)|^2 <<_F,w X q^3 (log X)^a.
Constants independent of q and X; finite candidate fields. Alternatively assume the same bound in a larger fixed logarithmic neighborhood, then choose a smaller B if necessary. This is a hypothesis on actual smoothed prime sums, so no unproved transfer from a zero statistic is hidden in the statement.

## Proof

The exact nonnegative majorant F_q=Theta_00/[q^2(q-1)]+q^-2 sum_xi Theta_xi dominates 1_{q|R_p} at all unramified q!=p, including rank-zero linear Frobenius. Its mean is 1/[q^2(q-1)]. By Cauchy-Schwarz (M_log) yields normalized projective error O(sqrt(X) log^(a/2) X) for each q. The archived uniform GRH prime-ideal estimate for the zero direction of degree q^2-1 and log discriminant O_F(q^2 log q) gives normalized error O(sqrt(X) log^C X/q). To see the prime-power removal bound, each character has absolute value <= its degree, and the fixed-base prime powers of exponent >=2 up to 3X have total logarithmic weight O_F(sqrt X log^2 X); divide by q^2(q-1). Summing zero-direction errors for q<=Y gives O(sqrt X log^{C+1} X), negligible against X/log^A X for any fixed A. Omitted ramified terms in the zero direction are likewise negligible by the fixed bad set and q, degree bound and normalization. No analogous crude prime-power removal is claimed negligible for the projective family; this is why (M_log) is explicitly a prime-sum hypothesis.

For Y=sqrt(X) log^B X, sum the means for q>L to get O(X/L^2), and sum errors over primes q<=Y using pi(Y)<<Y/log Y. Divide by log X for degree-one rational prime witnesses on [X,2X] where w>=1. Thus small-q witness count is
O(X/(L^2 log X) + X/log^{2-B-a/2} X).
The existing rank-two height bound for q>Y gives O(X^2/(Y^2 log X))=O(X/log^{1+2B} X). Balance with B=(2-a)/6. The final count is
O(X/(L^2 log X) + X/log^{1+(2-a)/3} X).
At a=1, B=1/6 and exponent 4/3. Dyadic summation and then L->infinity prove joint odd-prime support tightness, hence both actual orbit branches. No power saving in q needed. All finite exceptional q absorbed in L.

## Alternative one-sided condition

It suffices instead that the signed normalized projective prime errors over every dyadic block (including truncated end blocks) Q<q<=2Q are bounded ABOVE by sqrt(X) Q/log^delta X, delta>0, uniformly up to Y=sqrt(X) log^(delta/3) X. Summing geometric blocks costs O(sqrt(X)Y/log^delta X). After division by log X and addition of the height tail, the relative density error is O(log^(-2delta/3) X), besides O(L^-2). This condition controls only the needed linear combination; no formal implication between it and the published PCC package is asserted.

## Motivation and remaining analytic difficulty

Under GRH, smooth Mellin weights decay rapidly; uniform zero counting bounds the formal diagonal sum of squared weights over q+1 projective L-functions by O(q^3 log q). This motivates a=1 for a zero-sum variance, but does not prove (M_log) for prime sums: repeated/nearby zeros, central zeros, correlations at t=log X, and prime powers and uniform explicit-formula remainders must be controlled. In particular the diagonal alone is not a pointwise bound. For prime sums the removal of prime powers may itself have a non-negligible bias; a useful proof should treat it explicitly rather than bound each direction trivially. The previously discussed interpolation in Murty–Murty–Wong Theorem 5.3 is not certified uniform as q grows: low zeros and the splitting height tending to 1 remain obstacles. No claim that ordinary PCC implies this refinement. Strong PCC proof in preceding note remains the independent published-hypothesis route. The refined hypothesis is narrower in scope and has a natural variance scale, not a proved logical weakening of strong PCC.

No weighted-tail, prime-power tightness, full S2 or Problem H claim. No numerical replay.