# Möbius valuation-depth compression of the complete companion and a mod4 finite-sum obstruction

2026-12-18. PR93. AI-derived proof given, independent review pending. Continues companion_unitary_ideal_coefficient_obstruction.md and horizontal_regular_square_lift_tail.md. All-prime finite-depth coefficient approximation, exact error, and a quantitative unconditional moderate-prime regular-depth bound. No full companion recurrence, finite rotation formula, or Problem H closure.

## 1. Ordinary products once valuation depth is bounded

Use the same ideal monoid of K outside S and relative zeta quotient B=Z_(L/K)/Z_K^[2]. B_q(T)=(1+T)/(1-T) at split q, 1 at inert q. For a formal ideal series, superscript [j] replaces each ideal by its jth power (at each prime replace T by T^j). For K0>=1 put
 H_(K0) = Z_K prod_(1<=j<=K0) (B^[j])^mu(j).
Here mu is the ordinary integer Mobius function, and all ideal operations are ordinary convolution. At a split prime mod4, B_q(T^j) is 1+2 sum_(l>=1) T^(jl); products and inverse powers retain only the linear terms with coefficient2. Thus
 [q^e]H_(K0) = 1+2 sum_(j<=K0) mu(j) floor(e/j) mod4.
At inert q the coefficient is1. Since sum_(j<=e) mu(j) floor(e/j)=1 for every e>=1 (sum the ordinary divisor Mobius identity), this has precisely the full root-sign local coefficient 3 for 1<=e<=K0. Its exact local modulo4 sign discrepancy at larger e is (-1)^sum_(K0<j<=e) mu(j) floor(e/j). Consequently on the actual orbit pencil a_n, let W_(K0)(n) be the sign represented by [a_n]H_(K0) mod4. Then
 W(E_n)/W_(K0)(n) = (-1)^[sum_(eligible p|F_n) sum_(K0<j<=v_p(F_n)) mu(j) floor(v_p(F_n)/j)].
The companion multiplies by the same exact odd transfer sign, so has exactly the same discrepancy. THIS IS NOT A PRIME CUTOFF: H_(K0) contains primes of arbitrary size and is a finite product of fixed-field relative ideal-zeta factors for fixed K0. The selected ideal must still be retained; ordinary rational norm-indexed coefficients combine different ideals of the same norm. All archived squarefree odd examples are already reproduced for K0=1.

The infinite formal product H_infty implements the full unitary coefficient mod4 on every ideal, since each fixed ideal coefficient only sees finitely many exponent rescalings. In the normalized mod4 Euler factors, the required exponents at each j are uniquely mu(j) mod2, by the divisor-sum inversion; hence restricting to this B^[j] basis one cannot replace every depth by a finite rescaling list. No evaluation of the all-prime coefficient on the growing orbit is inferred from the formal identity.

## 2. Uniform actual-orbit depth error for moderate regular primes

Write n=2m+1, m<=N, d_p=r_p/gcd(2,r_p) for the odd-orbit period. Let X_N=N(log N)^(1-eta), any fixed 0<eta<1. A regular p means formal valuation s_p=v_p(z([r_p]P))=1. For each eligible residue mod d_p, the archived simple-root lifting theorem supplies exactly one p^k-hit at every successive formal digit, so the depth >=K0+1 cylinder has period d_p p^K0. The count in m<=N is bounded by N/(d_p p^K0)+1. There are at most twelve hit classes. Accordingly the upper limiting fraction of m with ANY regular eligible p<=X_N of depth >K0 is bounded by sum_(regular p) |H_p|/(d_p p^K0). Indeed the additive counting errors are at most12 pi(X_N)/N=o(1), and the main term can be bounded by the full convergent integer majorant for K0>=2. This is a uniform moving-cutoff statement on actual indices, not a Haar-to-integer interchange.

Executed a fresh exact finite-field scan through1000, finding precisely six eligible odd clocks:
 p   d_p   |H_p|
 83   39      4
 197  46      2
 307  163     4
 547  51      2
 631  169     2
 823  213     2.
In particular there is no eligible odd prime smaller than83. Exact modular Kummer ladders modulo p^3 at order r_p certify all six regular: projective denominator divided by p^2 (mod p), respectively 41,105,190,113,496,313, nonzero, with numerator a unit in every case. Thus for K0>=2,
 bound B_K0 <= sum_(six rows) |H_p|/(d_p p^K0) + 12/((K0-1)*1000^(K0-1)).
The last term bounds ALL p>1000 by the integer integral test, without assuming an order distribution or prime independence. Executed strict rational checks:
 K0=4: B_K0 < 6.2e-9
 K0=5: B_K0 < 2.92e-11
 K0=6: B_K0 < 3.17e-13.
These bounds concern the upper limiting FRACTION of odd orbit positions at which the corresponding ALL-PRIME coefficient approximation can fail DUE TO a regular eligible prime p<=X_N of depth >K0; there can be additional failure due to other primes. In particular this does not say actual full-sign approximation error is at most these numbers.

The argument extends to moderate primes with s_p<=S0, fixed S0: for K0>=S0, on a residue with v_p(F)>=s_p, the formal-group map after dividing by p^s_p has a unique root at each further precision, giving depth >K0 duty <= |H_p|/(d_p p^(K0+1-s_p)); other residues have depth<s_p and do not contribute. Replace K0 by K0+1-S0 in the majorant if this exponent>=2. Every fixed finite set of exceptional primes can therefore be absorbed by increasing K0, with arbitrarily small limiting error. No uniform bound for unbounded formal depths is asserted.

The exact remaining error is supported on eligible primes with depth>K0 in the very-large range p>X_N, or with exceptional formal depth not covered above. The main weighted ideal-zeta coefficient itself also needs an orbit-specific evaluation or nontrivial recurrence estimate. Neither follows from the small moderate-depth error.

## 3. Stronger finite-sum no-go, even modulo4

The previous note proved no finite integer-power ordinary Euler PRODUCT can represent the local full eligible sign modulo4, and no finite characteristic-zero sum on the entire ideal monoid. Extend the obstruction to finite sums modulo4 with integer coefficients.

Suppose on all integral ideals outside a finite exclusion we had w(a)=sum_i c_i f_i(a) mod4, for finitely many multiplicative coefficient functions of finite integer-power ordinary fixed-field zeta products (positive integral rescalings), c_i in Z/4. Take infinitely many degree-one K-primes completely split in the compositum of the fixed fields and L, avoiding exclusions (Chebotarev). Each f_i has the same local coefficient sequence A_i(e) at these primes, with A_i(0)=1. The target W(e)=1 if e=0 and 3 mod4 otherwise. Evaluating on products of distinct chosen primes with specified exponents proves all polynomial moment equalities in the coordinates A_i(e), with target vector W(e); the constant uses the unit ideal.

For each bad candidate i with A_i(e_i) even at some exponent e_i, form Q(X)=prod_bad X_(e_i)^2. Q is zero mod4 on every bad candidate, and1 on every all-odd candidate and the target. Apply the moment equality to Q, then to Q X_e. The remaining good indices satisfy sum_good c_i=1 mod4 and sum_good c_i A_i(e)=W(e) mod4 for all e.

Write A_i(e)=1+2 a_i(e) mod4 and W(e)=1+2 a_*(e), a_*(e)=1_(e>=1). Then a_*(e)=sum_good (c_i mod2) a_i(e) over F2. For a good candidate let A_i(T) be its ordinary local series, P_i(T)=(1-T)A_i(T). It is a finite integer-power cyclotomic product equal to1 mod2. By the previous note's odd-index factorization lemma it is a finite product of R_j=(1-T^j)/(1+T^j). Therefore mod2 the discrete difference a_i(e)-a_i(e-1) is a finite divisor sum sum_(j|e) b_(ij), and the same holds for a_*. For any prime ell larger than every j in these finite supports, the divisor sum at e=ell must equal its value at e=1. But the target discrete difference is1 at e=1 and0 at EVERY e>1. Contradiction. The proof also handles an empty good set (then Q moment gives 0=1).

Thus finite integer-linear sums of finite integer-power ordinary zeta products cannot give the full distinct sign modulo4 on the full ideal monoid. This does not exclude finite identities restricted to the actual elliptic norm pencil, nonlinear coefficient operators, or the depth-indexed infinite product above.

## 4. Ambient analytic convergence (not orbit mean)

For completeness, norm-index the full multiplicative eligible sign w on all K ideals outside S and write chi for the quadratic Hecke character of L/K. At split q the weighted sign local factor is 1/(1+T); at inert q it is 1/(1-T); their global product is zeta_K(2s)/L(s,chi), with S factors omitted. Hence
 sum_a w(a)/Norm(a)^s =
 zeta_K(2s)/L(s,chi) * prod_(q split) (1-2 Norm(q)^(-2s)/(1-Norm(q)^(-s))).
Initially Re(s)>1, the correction product is absolutely convergent for Re(s)>1/2 (locally uniformly away from any pole; norm>=5 outside S). At real s=1 it is positive finite nonzero, as is L(1,chi)=Res(zeta_L)/Res(zeta_K) with the matching finite Euler factors. Thus the full eligible-sign ideal Dirichlet series has a finite nonzero limit at1, and its (s-1)-normalized Abel mean is zero. This ambient convergence is not a mean along a_n: the selected elliptic pencil is exponentially sparse by height, and the ideal average contains many unrelated ideals.

## 5. Checks and scope

Executed mod4 formal convolutions for every depth cutoff K0=1..64 and exponents e=0..128, checking both the floor-sum representation and exactness through cutoff. Executed finite-field prime scan and six modular Kummer ladders, and exact rational checks of the three displayed numerical bounds. No full-sign evaluations at new growing orbit indices, no new prime-factorization or independent CI/human review. Main and PR83 untouched.
