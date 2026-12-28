# Sparse quotient-divisor families and cyclic weighted boundary (2026-12-07)

AI-authored proof given, independent human review pending. Continues PROBLEM_H_GRH_MODERATE_DIVISOR_QUOTIENT_TYPES. Uses its GRH point-field count and archived rank-two Kummer openness/independence. No new external theorem, numerical execution or proof of H_pi or H. The generic large squarefree cyclic factor remains open.

## 1. Sparse-level theorem

In a good prime band Z<p<=2Z use Q_p=J(F_p)/<P>, I_p=|Q_p|, and call p accessible if a signed rational geometric sextic target A belongs to <P>. The preceding quotient-type estimate, summed over types of order d, is
 # {p accessible in band:d|I_p} <<_u Z/(d^(3-u) log Z)+d^(1+u) sqrt Z log²(2dZ)
for every u>0, d<Z. Indeed any divisor d of I_p occurs as a quotient order, and the number of types is at most tau(d), while |Aut(F)|>=phi(a)phi(b)>>_u d^(1-u) for F=C_a x C_b, a|b, d=ab. Absorb the divisor-count loss by taking the input u smaller. For cyclic Q_p one can simply take F=C_d. This is a necessary finite-level upper bound; no claim that divisibility implies accessibility or an actual sign transition.

Suppose a (possibly Z-dependent) family D_Z of allowed detecting divisors satisfies
 # (D_Z intersect [M,2M)) <<_u M^(rho+u)
uniformly on the required dyadic bands, for fixed 0<=rho<=1 and every u>0. Then the union bound over those d yields, adjusting u,
 # {p accessible in band: exists d|I_p, d in D_Z intersect [M,2M)}
 <<_u Z/(M^(3-rho-u) log Z) + M^(1+rho+u) sqrt Z log²(2MZ).
For d in [Z^s,Z^t], 0<s<=t<1, sum dyadically, using geometric bounds (one can absorb a logarithm in the small exponent loss). With I_p<=Z^v the weighted mass is at most
 <<_u Z^(1+v-(3-rho-u)s)/log Z + Z^(1/2+v+(1+rho+u)t) log² Z.
If v<(3-rho)s and v+(1+rho)t<1/2 there is a fixed eta>0 with this mass O(Z^(1-eta)), for sufficiently small u. Balancing at s=t=1/8 gives threshold v<(3-rho)/8. More explicitly, for fixed 0<eps<(3-rho)/8 take v=(3-rho)/8-eps, s=1/8, t=1/8+eps/4. Then the two exponent margins before the u-loss are eps and eps-(1+rho)eps/4>=eps/2. This is a power saving for I_p<=Z^v with an allowed detecting divisor in [Z^1/8,Z^(1/8+eps/4)]. It does not assume the entire quotient exponent is moderate. The implied constants and eta may depend on rho,eps and the family-bound constants.

## 2. Perfect-power detecting divisors

For fixed integer j>=2 take D={k^j:k>=1}, so rho=1/j by elementary counting. Under GRH the power-saving weighted sectors extend to I_p<=Z^((3-1/j)/8-eps) if I_p has a j-th power divisor d in the window above. Examples j=2:5/16, j=3:1/3, j=4:11/32. These are upper index boundaries for those sectors, not all indices or all prime powers. The detecting divisor need not be the full I_p, and k need not be prime. In particular this applies to cyclic quotients with sufficiently large repeated-prime content. Squarefree I_p>1 has no such detecting divisor.

## 3. Polylog-smooth detecting divisors, including cyclic indices with rough cofactors

Fix K>=1 and y=(log Z)^K. Take D_Z the positive y-smooth integers. For any fixed sigma>max(0,1-1/K) with sigma<1, Rankin's elementary bound gives
 # {d<=2M:d y-smooth} <= (2M)^sigma prod_(ell<=y prime)(1-ell^-sigma)^-1.
The logarithm of the product is O_sigma(y^(1-sigma)) by the elementary sum over integers, which is o(log Z) since K(1-sigma)<1. Uniformly for M>=Z^1/8/2, this is M^(sigma+o(1)). Thus the sparse family hypothesis holds with rho=1-1/K (choose sigma arbitrarily close above rho and take Z sufficiently large). For K=1 this means a subpolynomial family on the relevant polynomial-size bands. No precise smooth-number asymptotic needed.

Let I_sm be the full y-smooth part of I_p. If I_sm>=Z^1/8, multiply its prime factors with multiplicity until first crossing Z^1/8. The resulting divisor d obeys Z^1/8<=d<=Z^1/8*y<Z^(1/8+eps/4) for all sufficiently large Z. Therefore, with no restriction on the remaining rough cofactor of I_p, the weighted mass
 sum_(p accessible in band, I_p<=Z^((2+1/K)/8-eps), I_sm>=Z^1/8) I_p
 <<_(K,eps) Z^(1-eta)
for some eta>0, by section 1. Examples K=1:3/8, K=2:5/16, K=3:7/24, and the bound tends to 1/4 as K tends to infinity. This covers wholly y-smooth cyclic indices in the stated interval, and also mixed indices whose small-prime part is large enough; it is strictly a sector condition, not a general statement on large squarefree indices. For fully smooth I_p<Z^1/8 use the previously proved moderate-exponent weighted tail with delta between 1/8 and 1/6 if a saving as I_p grows is needed. The sparse-level result does not remove small indices that have no polynomial-size detecting divisor.

## 4. Transfer to actual hybrid transitions

Use the fixed primary depth construction of PROBLEM_H_FIXED_DEPTH_DYADIC_AUXILIARY_SIEVE, with m_N>>N disjoint pairs, Y=N log N/(q log log N), q fixed. An ordinary support/baseline prime affects at most 24(N/r_p+1)<<NI_p/p+1 starts. For either new power-saving sector in dyadic prime bands Z between a fixed positive power of log N (up to a fixed factor) and Y, sum I_p/p << sum Z^-eta=o(1). The +1 cost over p<=Y is O(pi(Y))=o(N). Hence these sectors affect o(N) selected pairs, including low adjusted orders. They can be discarded before grouping the residual transitions with an additional o(N) error in the lower bound; no monotonicity of grouped parity mass is asserted.

Remaining obstruction: an index that is itself a large prime, or a product of large distinct primes with insufficient smooth part, may have no suitable detecting divisor. In particular this theorem supplies no improved cyclic prime-index boundary on the whole polynomial exponent range beyond the previous per-level GRH range. Counting high prime divisors of the reduction order is also distinct from counting quotient divisors: the new results concern the quotient index I_p. The unrestricted prime tail, smaller ordinary support and actual signed parity remain unresolved. No claim that any of these sectors has positive density on the actual orbit. No main or PR83 change.
