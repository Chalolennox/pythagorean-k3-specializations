# Large smooth order-part reduction and nonvacuity correction (2026-12-07)

AI-authored proof given, independent human review pending. Corrects the application of PROBLEM_H_GRH_CONDITIONAL_ACTIVATION_PARITY. Uses the archived composite auxiliary weighted GRH estimate from PROBLEM_H_GRH_COMPOSITE_ROUGH_SUPPORT_DELETION and the moderate-exponent weighted index tail from PROBLEM_H_GRH_WEIGHTED_ACCESSIBLE_QUOTIENT_SIEVE. No new numerical execution. No H or H_pi proof. Main and PR83 unchanged.

## 1. Mandatory nonvacuity correction

At a good prime p, Q_p=J(F_p)/<P> has at most two cyclic generators. If exp Q_p<=p^delta, then I_p=|Q_p|<=p^(2delta), and Hasse gives r_p=#J(F_p)/I_p>>p^(1-2delta). The preceding conditional activation note imposed r_p=r_0 d<=R V, p>=V^C, C(1/2-3delta)>5 with 0<delta<1/6 and R=V^o(1) in both displayed choices. Since C(1-2delta)>1, these sectors are empty for all sufficiently large N. In the concrete delta=1/12, C=24 example r_p>>V^20, versus r_p<=V^(1+o(1)). Therefore withdraw the intended nontrivial parity extension in that note (correction inserted at the top of the source file). The tuple estimate and formal conditional-moment bound do not themselves require that the selected prime family be nonempty. Future proposals must check Hasse and the exponent cap together with residual and frozen period cutoffs before asserting an arithmetic gain.

## 2. Large smooth part of actual reduction order

Use fixed sufficiently large q=599^h and T=floor(c log N), Y=N log N/(q log log N), as in the fixed-depth hybrid construction. For large N write g=log T, G=log log N (g=G+O(1)). Fix delta=1/12, sigma=1/2-3delta=1/4. Put R=T^(12 log log T), W=R^16. Define s_T(r)=product_(ell<=T prime) ell^v_ell(r), including ALL small-base powers, not just powers dividing the frozen period M_0. We prove
 sum_(W<=p<=Y, accessible, exp Q_p<=p^delta, s_T(r_p)>=R) 1/r_p=o(1).
The statement does not impose a rough-period cutoff or small frozen part. In particular p need not have a smooth entire order. All logarithms natural, N sufficiently large. The cutoff W=exp(O(log log N * log log log N)) is subpolynomial in N and W<Y eventually.

If s_T(r_p)>=R, multiply prime factors of the smooth part with multiplicity until reaching R. The first crossing gives a T-smooth b|r_p with R<=b<=RT. In all covering dyadic bands Z<p<=2Z, Z>=W/2, this b<Z for large N. The arbitrary-composite weighted auxiliary estimate in the composite rough-support note, BEFORE simplifying the totient ratio for rough b, gives
 sum_(p~Z, accessible,b|r_p,exp Q_p<=p^delta) I_p/p
 << (b/phi(b))²/(b log Z)+(b²/phi(b))Z^-sigma log²(2bZ).
The analytic prime-ideal input has now been directly checked: Grenie and Molteni, Explicit versions of the prime ideal theorem for Dedekind zeta functions under GRH, arXiv:1312.4463v4, printed page 3 Corollary 1.4, https://arxiv.org/pdf/1312.4463 (PDF page index 2 inspected). Its interval error is O(sqrt Z(log disc L+[L:Q]log Z)), with uniform constants, sufficient for the archived tuple bound. This verifies the cited analytic input, not an independent review of all prior tuple arithmetic.

For smooth b, Mertens' product estimate gives b/phi(b)<=product_(ell<=T)(1-1/ell)^-1<<g. Bound the harmonic sum of all smooth b>=R by Rankin with t=1/g:
 sum_(b>=R, T-smooth)1/b
 <= R^-t product_(ell<=T)(1-ell^(-1+t))^-1
 << g^(e-12),
where e is Euler's number. Indeed for T large t<=1/4, the logarithm of the product is <=sum ell^(-1+t)+O(sum ell^(-2+2t)) <=e sum_(ell<=T)1/ell+O(1)=e log log T+O(1), by Mertens' reciprocal-prime estimate. The power R^-t=g^-12 exactly. All higher prime powers included. No independence of primes.

Sum the weighted auxiliary bound over distinct detecting b<=RT, using the harmonic estimate for the main term and sum b<=O((RT)^2) for the error (even sum over all integers). In a band Z>=W/2 get
 sum_(population in band) I_p/p
 << g^(e-10)/log Z + g(RT)^2 Z^-sigma log²(2Z).
By dyadic summation up to Y, the first term is O(g^(e-10) G)=o(1), using sum_(dyadic Z)1/log Z=O(log log Y)=O(G). The second is O(g(RT)^2 W^-sigma log² W)=O(g T² R^-2 log² W)=o(1) since W=R^16, sigma=1/4, and R grows faster than every fixed power of T. Hasse gives 1/r_p<<I_p/p, proving the assertion. For general fixed 0<delta<1/6 the same proof takes W=R^C for any fixed C(1/2-3delta)>2, with strict margin. For general R=T^(K log log T), K>e+3 is sufficient (K=12 is a convenient choice). No claim for smaller p<W. Partial dyadic bands at the ends only reduce the nonnegative sum.

## 3. Combine with the previous weighted large-index tail

The moderate-exponent weighted tail already proved in PROBLEM_H_GRH_WEIGHTED_ACCESSIBLE_QUOTIENT_SIEVE gives
 sum_(p~Z, accessible, exp Q_p<=p^delta,I_p>S) I_p/p
 << 1/(S^(1/3)log Z) + Z^-sigma log² Z.
Use S=G^6 and sum over dyadic Z>=W/2 up to Y. This is O(G^-1)+o(1). Therefore the union of s_T(r_p)>=R or I_p>S inside the stated prime and exponent range has sum 1/r_p=o(1). An ordinary sign at p is negative on at most 12 classes modulo r_p. Its endpoint incidence in [1,N] is at most 12(N/r_p+1); consequently the entire union costs o(N)+O(pi(Y))=o(N) indices and at most that many pairs of ANY disjoint matching, since q is fixed and pi(Y)=O(N/(q G)). It may be omitted from or added to a hybrid with loss o(N) in its positive-density reversal-pair lower bound, without a common-shift condition. This does not prove that an enlarged hybrid including all surviving ordinary factors has positive-density reversals.

For every remaining prime in this range, put d=r_p/s_T(r_p) (full rough part, not primary-adjusted order). Hasse and I_p<=S imply
 d >> p/(R G^6).
Since p>=R^16 and G^6=R^o(1), for any fixed eta>0 and sufficiently large N this gives d>=p^(15/16-eta). More generally by taking W=R^C with C>2/sigma, the exponent 1-1/C-eta can be made arbitrarily close to one, at the price of raising the small-prime cutoff W. This is a substantive structural restriction on the *surviving* moderate-exponent ordinary population. It does not bound the largest individual prime factor of d; d could be a product of many rough factors. No assertion of distribution or density of the surviving primes.

In particular for a growing V=exp(log N/(log log N)^2), R=V^o(1). The original proposed family p>=V^24, d<=V with moderate quotient exponent, now with NO bound on its small-base part, is contained in the negligible union above for large N (because if both s_T<R and I_p<=G^6, d>>p/(R G^6)>V). In fact the s_T deletion alone suffices by r_p>>p^(5/6): d<=V forces s_T>>V^19>R. This replaces the vacuous original sector with a valid deletion theorem, not a claim of successful conditional parity mixing at large p relative to d.

## 4. New research constraint

For the surviving moderate-exponent factors at p>=W, small residual periods compared to p cannot supply significant compensation. Consequently an attempt to control parity by dividing the progression into small residual periods and demanding p much larger than a high power of those periods will not reach the principal population. Need a parity estimate at d approximately p (up to the explicit subpolynomial and log factors), or an incidence estimate for that large-rough-period population. The near-linear prime window already removed in the earlier weighted index note remains removed, but the accumulated incidence over the long range of smaller p is still uncontrolled. Large quotient exponents and p>Y, deep primary effects outside the stated deletion range, and the unrestricted rare tail remain open. No block-decomposition theorem or H_pi claimed. All new analytic estimates conditional on GRH for the archived tuple fields; independent human review pending. No new numerical test.