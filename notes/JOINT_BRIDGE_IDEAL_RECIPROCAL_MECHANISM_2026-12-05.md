# Residual bridge as an ideal-arithmetic reciprocal mechanism (2026-12-05)

AI-authored elementary deduction, independent review pending. Research priority revised by owner: understand the residual mechanism in its own right, rather than treating synchronization with the known parity as the primary goal. Follows JOINT_BRIDGE_CUBIC_NORM_2026-12-05.md, JOINT_BRIDGE_DIGIT_COMPARISON_2026-12-05.md and JOINT_BRIDGE_RAY_CLASS_NORM_OBSTRUCTION_2026-12-05.md. No parity-distribution, rank or Problem H theorem. No new numerical run. The comparison is with an exact multiplicative ideal function, not an independence model for orbit indices.

## 1. Canonical good-prime ideal extension

Let K=Q(theta), D(theta)=0, D=t^6-30t^4-24t^2-1. Set gamma=2theta(1-theta^2), and let S be the prime ideals above 2,3,23. For a prime ideal q outside S put d_q=(69/q), chi_q=(gamma/q), quadratic residue characters over its residue field. These are well-defined units: Norm(theta)=-1, Norm(1-theta)=Norm(1+theta)=D(1)=-54, so gamma is supported only above 2,3; 69 is supported above 3,23. For all integral ideals coprime to S define the multiplicative functions
 C(q^m)=d_q^m,
 U(1)=1,
 U(q^m)=-d_q for m odd,
 U(q^m)=-chi_q for m positive even.
These definitions on higher residue degrees are a natural chosen extension of the original local rule, not a claim that other extensions are impossible.

For alpha_n=u_n-v_n theta, the prime-to-S part a_n of its principal ideal has exactly one prime ideal of degree one above each good rational prime dividing F_n, with the same multiplicity (previous cubic norm proof). Hence C(a_n)=C_n=(69/N_n'), and U(a_n)=lambda_+(N_n')*(-1)^c_n^+ from the previous bridge formula, since 23 is ineligible on the hit classes and 2,3 do not divide F_n. Thus W_n=eps_n R_n U(a_n). No new evaluation of U(a_n) follows merely from this extension.

At every odd prime-power valuation the local U and C signs are opposite. On squarefree ideals U(a)=mu_K(a) C(a), where mu_K is the ideal Möbius function. This identifies precisely the extra parity information even for the squarefree part. The local relation is known algebraically from the earlier bridge; the new result below is the exact Dirichlet-convolution/Euler-product representation retaining all even valuations.

## 2. Exact Euler factor and global factorization

Let w be a complex variable with Re(w)>1 and put x=N(q)^(-w). Use superscript (S) for removing S factors. Write L^(S)(w,d) for the quadratic Hecke L-series of K(sqrt(69))/K with S omitted, and zeta_K^(S) for the corresponding incomplete Dedekind zeta function. Absolute convergence in this domain permits termwise products. Then
  F_C(w)=sum_(a,S)=1 C(a)/N(a)^w = L^(S)(w,d).
For U the Euler factor is
  sum_m U(q^m)x^m = (1-d_q*x-(1+chi_q)*x^2)/(1-x^2)
                    = (1-d_q*x)/(1-x^2) * (1-(1+chi_q)*x^2/(1-d_q*x)).
Consequently
  F_U(w)=zeta_K^(S)(2w)/L^(S)(w,d) * G(w),
  G(w)=prod_(q outside S,chi_q=+1) [1-2*N(q)^(-2w)/(1-d_q*N(q)^(-w))].
The even-valuation correction is retained exactly. It is not an approximation. G converges absolutely and locally uniformly for Re(w)>1/2: the denominators are bounded away from zero on each closed sub-half-plane in this range and the prime ideal sum of N(q)^(-2 Re(w)) converges. G is holomorphic there; no claim of nonvanishing everywhere. In particular
  F_C(w) F_U(w) = zeta_K^(S)(2w) G(w)
in the absolutely convergent domain. The RHS has an absolutely convergent ideal Dirichlet series for Re(w)>1/2, as is also immediate from the explicit coefficients in section 3. In the natural ideal ensemble the first-order Euler factors of the two parity functions are reciprocal. The nonreciprocal correction lives at second and higher prime powers. This is a mechanism-level distinction rather than a correlation statement. It is NOT a pointwise product identity on orbit values and is NOT an equality between their orbit-average generating functions.

## 3. Exact ideal-divisor convolution and higher-power support

Define H=C*U by ideal Dirichlet convolution, H(a)=sum_(b|a) C(a/b) U(b). It is multiplicative and its Euler series is the preceding product. In particular H(q)=0. Direct multiplication gives its local generating series
  sum_m H(q^m)x^m = [1-(1+chi_q)*x^2/(1-d_q*x)]/(1-x^2).
For m>=2,
  H(q^m)=1_(m even) -(1+chi_q)*sum_(j=0..floor((m-2)/2)) d_q^(m-2-2j).
Thus when chi_q=-1 the coefficients are 1 at even powers and 0 at odd powers. When chi_q=+1, H(q^(2k))=1-2k for k>=1 and H(q^(2k+1))=-2k*d_q for k>=1. The coefficients are bounded by m in absolute value at each prime power, and only exponents zero or >=2 can contribute. H is supported on powerful ideals (every occurring prime has exponent at least two). Consequently its Euler series is absolutely convergent for Re(w)>1/2. Equivalently
  U = (mu_K*C_pointwise) * H,
where mu_K*C_pointwise means pointwise multiplication mu_K(a)C(a), not convolution. Indeed the convolution inverse of the completely multiplicative C is mu_K(a)C(a). In particular the main squarefree arithmetic contribution is a twisted Möbius function; the additional valuation mechanism is an explicit powerful-ideal divisor correction.

## 4. Next mechanism investigation, with scope

This is an exact ideal arithmetic model for the unknown function, not a new global reciprocity law. The earlier ray-class obstruction explains why ordinary characters cannot evaluate it on general principal ideals. The new convolution identity allows a different line of investigation: ask whether divisors of the orbit ideals a_n, especially the squarefree Möbius part and the powerful-ideal correction, have a curve-specific structure. Compare their ideal-factorization mechanisms with the known quadratic character, not only their truncated coverage decay. The natural analytic question becomes how the reciprocal quadratic L-factor and explicit higher-power correction manifest on the thin sequence a_n. Ordinary Dirichlet series results over all ideals, even if available, do not transfer automatically to this sequence. No claim of statistical independence, asymptotic equality, or synchronized/unsynchronized full parity. The owner has explicitly deprioritized synchronization.

Novelty check: previous cubic norm, second character, ray-class obstruction, trajectory, digit comparison and twisted L-function investigation notes were reviewed for scope. The latter concerns the elliptic curve twisted by the target-point representation, a different L-function. The present identity is a direct elementary deduction from the archived local bridge rule. No literature priority claim, no new numerical computation or independent human review. Main, canonical paper and PR83 unchanged.
