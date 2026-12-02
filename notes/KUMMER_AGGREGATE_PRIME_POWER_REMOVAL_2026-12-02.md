# Aggregate prime-power removal for joint Kummer support

Proof given, AI-authored, independently checked by Claude (AI review, not human peer review), 2 December 2026. [Independent audit](https://github.com/Chalolennox/pythagorean-k3-specializations/pull/83#issuecomment-7356060416) rederived the counting and exponent arguments and found no substantive error; the reviewer confirmed the cited supersingular exponent via a secondary source only. The review flagged a possible missing logarithmic factor in section 2; the stronger bound there is retained because dimension two forces q^2 | #J(F_{p^m}), and hence q=O(sqrt X) by Hasse, irrespective of the logarithmic modulus margin. Without this observation the weaker O(sqrt X log^B X) bound would still suffice for the final theorem. Unconditional auxiliary theorem; no new cutoff for the odd-index window, no individual-character moment bound, no closure of the weighted prime tail, S2 or Problem H. Complements KUMMER_ONE_SIDED_SMOOTH_EXPLICIT_FORMULA_2026-12-02.md and KUMMER_LOG_PROJECTIVE_MOMENT_RESPONSE_2026-12-02.md. No numerical experiment needed. PR83 untouched.

## 1. Statement and scope

Fix J/Q: y^2=x^3-2x^2+2x (discriminant -256, j=128, non-CM since 128 is not a rational singular modulus), a fixed number field F containing the marked points P,U, and fixed A,B>=0. Take a fixed nonnegative smooth w supported in (1/2,3), and let Q_X be the odd primes q with X^(1/4)/log^A X<q<=sqrt(X)log^B X. On the joint affine action on q-division torsors and q-torsion, F_q is the number of nonzero fixed covectors annihilating both translation coordinates, divided by q-1. Thus 0<=F_q<=q+1; if the linear fixed space has dimension at most one then F_q<=1. No full affine image or GRH assumption is needed for these inequalities.

Let Psi_q(X)=sum_{v,k>=1} log Nv w((Nv)^k/X) F_q(Frob_v^k), over finite primes v of F, using at ramified primes the inertia average over Frob_v^k I_v (linear extension of the usual character trace on inertia invariants). Let P_q(X) be the restriction to unramified residue-degree-one prime ideals and k=1. Then

0 <= sum_{q in Q_X} (Psi_q(X)-P_q(X)) <<_{J,F,A,B,w} X^(7/8) log X.

This is unconditional, using the classical unconditional supersingular-prime bound of Elkies, Theorem B (1991), checked directly on the original printed page 131. The earlier chat described this power bound as conditional on GRH; that qualification is unnecessary. An independent elementary sieve proof of the weaker O(X/log X) bound is included below. Both concern the aggregate nonnegative majorant, not individual projective characters.

## 2. Good unramified primes, including higher residue degree

Write Nv=p^f, m=fk. On the weight support X/2<p^m<3X. At p!=q of good unramified reduction, a nonzero F_q implies q|#J(F_{p^m}), since Frobenius on q-torsion is the mth power of rational Frobenius. Hasse gives #J(F_{p^m})=O(X). Only O_A(1) distinct primes q in Q_X can divide this order for large X. If the fixed covector space is two-dimensional, q^2 divides this order, so q=O(sqrt X) regardless of the upper logarithmic margin. Otherwise F_q<=1. The number of v above any rational p is bounded by [F:Q], and log Nv<= [F:Q] log p.

For m>=3, p=O(X^(1/3)), m=O(log X). For each (p,m), the possible f,k and v give bounded multiplicity because F is fixed. The sum over q of weights is O(sqrt X). Bounding the prime log weight by log X gives O_F(X^(5/6) log^2 X) for the total. For m=2, p is comparable to sqrt X, and (f,k)=(1,2) or (2,1), so both prime squares and degree-two prime ideals are covered. The contribution with fixed space dimension at most one is O_F(sqrt X) by Chebyshev's bound for the sum of log p.

## 3. Elementary quantitative sieve for the two-dimensional square stratum

If m=2 and the fixed space is two-dimensional, g_p^2=I, where g_p is mod-q rational Frobenius. Its determinant gives p^2=1 mod q. Put Y=sqrt X. For q<=Y/log Y the bound on the number of contributing q per p and Chebyshev give O_F(Y^2/log Y). For larger q, p=cq+/-1 with 1<=c=O(log Y). The standard dimension-two Selberg upper-bound sieve for the two linear forms n and cn+/-1 on an interval of length O(Y/c) gives uniformly

# {q comparable to Y/c: q and cq+/-1 prime} << (Y/(c log^2 Y)) c/phi(c).

Indeed odd c gives a parity obstruction for large primes; for even c the forbidden residue count at a prime l is 1 if l|c, and 2 otherwise. The singular series is O(c/phi(c)): at l|c, l>2 the ratio to the generic local factor is (l-1)/(l-2), which differs from l/(l-1) by a convergent product. The sieve remainder is uniform: squarefree divisor d has at most 2^omega(d) forbidden residues and the progression count error is at most that number. One may use a fixed small power of the interval length as the sieve level in the standard upper-bound theorem, so log(Y/c) is comparable to log Y and the remainder is smaller than Y/(c log^2 Y). Both prime forms exceed the sifting range for large Y. This is an application of the classical sieve, not a new prime-pair theorem.

Each pair contributes O_F((Y/c) log Y), so summing gives O_F(Y^2/log Y * sum_{c>=1}1/(c phi(c)))=O_F(X/log X). Convergence follows, for example, from phi(c)>>sqrt c (or its usual stronger lower bound). Thus no conjecture about prime pairs is needed.

## 4. Stronger power saving from the actual rational curve

For odd q, g_p^2=I implies g_p diagonalizable with eigenvalues among +/-1. If g_p=I then q^2 divides #J(F_p)=p+1-a_p; if g_p=-I then the quadratic twist has full rational q-torsion, so q^2 divides p+1+a_p. Either implies q=O(sqrt p). In the mixed case, q|a_p; if q>2 sqrt p then Hasse forces a_p=0. For p>3 this means supersingular reduction. Thus outside supersingular primes all rank-two square contributions have q=O(X^(1/4)), giving O_F(X^(3/4)) total by Chebyshev and the bounded divisor count.

At supersingular primes the weight bound is O(sqrt X) and only boundedly many q contribute per p. The total is O_F(sqrt X log X * pi_{J,ss}(sqrt(3X))). Theorem B of N. D. Elkies, Distribution of supersingular primes, Astérisque 198-199-200 (1991), 127-132, p.131, gives pi_{J,ss}(Y)<<_J Y^(3/4) unconditionally for fixed non-CM J/Q. Original PDF https://www.numdam.org/article/AST_1991__198-199-200__127_0.pdf (page 131, PDF index 5, page image checked). Theorem B uses Kaneko's small discriminant result and the class polynomial product argument; the result is quoted, not reproved here. This yields O(X^(7/8) log X) without GRH. Serre's older GRH estimate is not required. Supersingular marked-point rank-zero refinements are unnecessary for this bound.

## 5. Ramified factors

All ramification outside q is contained in a fixed finite set S (good reduction and the finite etale multiplication-by-q map over the good model at p!=q, with marked points extending by properness). Enlarge S for ramification of F. At fixed p in S and large q!=p, the cyclotomic determinant is unramified, so every element in the inertia coset Frob_v^k I_v has determinant p^m mod q. Unless q|p^m-1 its fixed space has dimension <=1. Only O_A(1) q in Q_X divide p^m-1=O(X); on those use q+1, on all others use 1. Thus the sum over q of inertia-averaged values is O(sqrt X log^B X). For fixed p there are O_p(1) integers m in the support interval, and multiplicity over v,f,k is bounded. Fixed bad-prime contribution is O_{F,S}(sqrt X log^B X).

At the moving p=q, for all sufficiently large q the field F is unramified above q. The determinant on inertia is surjective onto F_q^*, by the Weil pairing and the totally ramified local cyclotomic extension of degree q-1. In every inertia coset the fraction of determinant-one elements is 1/(q-1). Outside that fraction F_q<=1; inside it F_q<=q+1. The inertia average is therefore O(1), uniformly in q and k. Here q^m is in (X/2,3X), so m>=2 for large X (q<=sqrt X log^B X). Since q>=X^(1/4)/log^A X, only boundedly many m can occur (at most 4 for sufficiently large X). Chebyshev or integer counting gives O_F(sqrt X log X) for these terms. No first-power degree-one p=q term has weight support at large X.

Combining the estimates in sections 2,4,5 yields the stated O(X^(7/8) log X) bound. All constants are uniform over the specified modulus range, and finite unions of fixed eligibility fields preserve it.

## 6. Consequences and limitations

The full smoothed aggregate explicit formula can be replaced by its unramified degree-one prime sum with an unconditional power-saving error, including all prime squares, higher powers, higher residue degrees, moving ramification and fixed bad Euler factors. Under the separate GRH and conductor assumptions of the archived explicit-formula notes, the principal remaining input is the lower bound on the aggregate oscillatory nontrivial-zero sum. The main term is o(X); the prime-power removal is no longer an obstruction. No estimate on that zero sum is obtained here. In particular this does NOT establish the individual-direction logarithmic second moment: the majorant has much smaller pointwise values than individual characters in some strata.

Dividing the removal error by log X and multiplying by log^(2C) X/X gives O(X^(-1/8) log^(2C) X), summable over dyadic X, for any fixed near-critical inverse-square weight bound d_p>=sqrt X/log^C X. This is a statement about the size of the auxiliary error under that normalization, not a weighted-tail theorem for actual primes. The elementary X/log X version would give a summable normalized error only for C<1/2.

No need to pursue further refinements of prime-power contamination before addressing the central cyclic zero-functional count. No new support boundary or Problem H proof. Human review pending.
