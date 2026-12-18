# Full companion sign via relative ideal coefficients and a unitary convolution

2026-12-18. PR93. AI-derived proof given, independent review pending. Continues companion_mechanical_encoding_local_recurrence.md, nodal_companion_first_split_pair_zeta_identity.md, original_euclidean_accumulation_cubic_parity.md, and eligible_multinorm_identity_frobenius_obstruction.md. Exact all-prime coefficient identity, including even positive valuations, and an ordinary-Euler-product obstruction. Not a finite real rotation encoding or an absolute-sign infinitude proof.

## 1. One fixed quadratic extension of the sextic ideal pencil

Let D(t)=t^6-30t^4-24t^2-1, K=Q(theta), D(theta)=0, gamma=2theta(1-theta^2), L=K(sqrt(gamma)). The degree-six irreducibility and discriminant are archived; K is unramified and monogenic at primes outside S={2,3,23}. The extension L/K is quadratic: Norm_K/Q(theta)=-1, Norm_K/Q(1-theta^2)=D(1)D(-1)=54^2, hence Norm(gamma)=-432^2, which is not a rational square.

For an odd n on the original branch write t_n=u/v in lowest terms, F=v^6 D(u/v), A=2uv(v^2-u^2). The archived local law has F prime to S, gcd(F,A)=1, and W(E_n)=(-1)^s, where s counts distinct p|F with (A/p)=+1 (n=1 has F=-1). Put a=(u-v theta). Its norm is |F|. Each p|F has v a unit and the unique prime ideal q|p dividing a is the degree-one root prime theta=u/v mod p, since D has simple roots outside S. Its ideal valuation is exactly v_p(F). At such q, gamma is a unit, L/K unramified, and the quadratic residue character of gamma equals (A/p) (v^4 is a square). Thus s counts precisely distinct split prime ideals q dividing a, regardless of exponent. No degree-12 extra selector is needed for this formulation.

## 2. Fixed ideal-zeta quotient and exact unitary-divisor transform

Use formal series indexed by the nonzero integral ideals of K away from S, with ordinary ideal convolution (not merely the rational integer norm-indexed series, which loses the selected prime identity). Z_K has coefficient1 on every such ideal; Z_(L/K) has coefficient at d equal to the number of L ideals with relative norm d. Write Z_K^[2] for the series supported on squares of K ideals, coefficient1 there. Set
 B = Z_(L/K) / Z_K^[2].
These are ordinary formal Euler operations. At q put T for the monomial q. If q splits in L/K, B_q=(1-T^2)/(1-T)^2=(1+T)/(1-T). If q is inert, B_q=(1-T^2)/(1-T^2)=1. Thus b(q^e)=2 for a split q and 0 for an inert q, for EVERY e>=1, where b is the coefficient function of B.

Define unitary convolution by
 (b *_u 1)(a)=sum_(d|a, gcd(d,a/d)=1) b(d).
Each prime exponent is selected in its entirety or not selected. Multiplicativity yields
 (b *_u 1)(a)=prod_(q^e||a) (1+b(q^e))=3^s.
Consequently W(E_n)=(-1)^(( (b *_u 1)(a_n)-1 )/2); equivalently its value is +1 when this coefficient is 1 mod4 and -1 when it is 3 mod4. The exact odd transfer then gives W(V_n)=sgn(d(t_n)) W(E_n), where d is the archived nodal twist parameter. All positive-even valuation corrections have been absorbed into the UNITARY operation, not discarded. The equivalent squarefree-divisor formula is sum_(d|a) mu_K(d)^2 b(d)=3^s. This is a fixed degree6/12 ideal-coefficient expression for the complete companion sign, not the earlier rational zeta coefficient for only P2; unlike ordinary Dirichlet multiplication it retains the selected root prime and counts distinct support at all exponents.

The same 3^s is the earlier cubic-root count modulo |F|. Here it is recovered by a fixed relative norm-zeta quotient and a single unitary transform. No efficiency or finite real-phase regularity is asserted.

## 3. Exact obstruction to finite ordinary Euler products, even mod4

On the ideal monoid let w be the multiplicative sign with w(q^e)=-1 at every split q for e>=1 and +1 at inert q. Its local factor at a split q is
 W_q(T)=1-sum_(e>=1) T^e=(1-2T)/(1-T).
Every finite product of ordinary fixed-extension zeta Euler factors with positive integer index rescalings has local form prod_(j in finite set) (1-T^j)^c_j. For integer exponents c_j there is no equality to W_q(T), even coefficientwise modulo4.

Proof of mod4 statement. Multiply by 1-T, so it suffices to rule out a finite product P congruent to 1-2T mod4. Then P=1 mod2. Group j=2^a d by odd d. Mod2, (1-T^(2^a d))=(1-T^d)^(2^a), hence the total exponent E_d=sum_a 2^a c_(2^a d) must vanish for every odd d. Indeed, if not, choose the largest odd d with E_d!=0 and consider a primitive d-th root in the algebraic closure of F2; its zero/pole order is E_d, because all other nonzero multiples of d are larger. It cannot occur in the constant1. This handles d=1 as well.

Using R_j=(1-T^j)^2/(1-T^(2j)), repeatedly replace each larger index factor by the square at half index divided by R at half index. Since every E_d=0, this expresses P exactly as a finite product of integer powers of R_j. But
 R_j=(1-T^j)/(1+T^j)=1+2 sum_(k>=1) T^(jk) mod4.
Modulo4 all cross terms vanish, including for negative powers, so the coefficient at T^e (e>0) in P is 2 times a finite divisor sum sum_(j|e) a_j mod4. At e=1 and at every prime ell larger than every index j, these coefficients are identical. They cannot be respectively 2 and 0 as in 1-2T. QED.

Thus ordinary fixed-zeta integer-power products cannot even reproduce the mod4 root-sign local coefficients on the full ideal monoid. The unitary transform in Section2 is a genuine change of arithmetic operation, not a disguised finite ordinary product. This includes the local positive-even contribution intrinsically.

There is also a simpler exact obstruction with arbitrary constant complex powers (normalized formal branch): local finite products of (1-T^j)^c have no zeros in |T|<1, whereas W_q has zero at T=1/2. Moreover finite LINEAR COMBINATIONS of such fixed-field Euler products cannot give the full exact sign coefficient function on all ideals. To see this, choose infinitely many rational primes completely split in the normal closure of the compositum of L and all candidate fields (Chebotarev), omitting bounded exceptions. Choose a degree-one K-prime above each. Each candidate i has a fixed local coefficient sequence A_i(e) on these primes. For each i choose e_i>=1 where A_i(e_i)!=-1, guaranteed by the local zero obstruction. A putative finite linear combination with coefficients c_i gives equality of all monomial moments of the vectors (A_i(e_j))_j with the vector (-1,...,-1), by evaluating at products of distinct chosen primes to the indicated powers. Evaluate the polynomial prod_i (X_i-A_i(e_i)): it vanishes on every candidate vector, but is nonzero at (-1,...,-1), contradiction. The constant monomial is included via the unit ideal. This exact argument is over characteristic zero, not a no-go for arbitrary finite sums modulo4.

Scope: these no-go statements concern representations valid on the full ideal monoid, not identities only on the very special orbit pencil a_n. They do not exclude nonlinear coefficient operations, the unitary convolution just constructed, or a separate finite real-sign identity peculiar to the orbit.

## 4. Executed exact checks and the remaining real encoding problem

Used exact rational addition on J and canonical data/factorizations.json, independently reconstructed F, checked the products and gcd(F,A), and evaluated both gamma(theta mod q) and A by modular exponentiation at every archived complete odd-index prime. Reused archived primalities; no new primality certificates. Result:
n=3: 2 prime ideals, split count1, +/- pattern +-, coefficient3, W=-1.
n=5: 3 prime ideals, split count1, pattern -+-, coefficient3, W=-1.
n=7: 4 prime ideals, split count2, pattern --++, coefficient9, W=+1.
n=9: 5 prime ideals, split count0, pattern -----, coefficient1, W=+1.
Checked the two B local coefficient formulas at every exponent 1..64, and 128 finite combinations of R_j for j<=7 through degree61; all agreed with the mod4 divisor sum and had identical coefficients at degrees1 and61. These checks illustrate the exact proof; they are not a new full sign computation at large indices.

The open finite rotation reduction is now equivalently to evaluate the unitary coefficient modulo4 on the actual pencil using locally stable real/finite-local functions at a known mismatch witness (e.g. n=7 or9). Standard norm zeta products alone cannot achieve this generically, because their local series do not implement distinct rather than weighted splitting parity. Actual orbit-specific input remains essential. No full CI or independent human review; main and PR83 unchanged.
