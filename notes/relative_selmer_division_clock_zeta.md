# Relative Selmer defect: exact division clocks and an all-prime valuation-tail reduction

2026-12-17. Status: Proof given, AI-derived, independent human review pending. Continues relative_selmer_relaxed_defect.md, common_selmer_tame_valuation_reduction.md, two_congruent_cubic_companion.md and the zero-twist exceptional-baseline notes. Checked PR93 head 61ff4a3bedcc73e710f53374381af0ab2ceac15b, including concurrent relative_selmer_central_order_reduction.md (which already proves the stronger 4P mixed-defect vanishing). New all-order coefficient identities and actual integer-density bound for the ordinary-division valuation correction. Original nP branch. No proof of relative-sign infinitude, no evaluation of remaining primitive-clock parity or high-high sextic tail. Main and PR83 untouched.

## 1. Tame relative signs, including arbitrary depth

Let R_n=W(M_t)W(L_t)=(-1)^D_t with D_t the sum of common-local Kummer discrepancies. Use primitive t=u/v, a=v²-u²,b=u²+v²,F=u^6-30u^4v²-24u²v^4-v^6. On nP, b and v are integer squares: z is a rational square, and 1+t²=y_J²/z is a rational square; primitivity gives the assertions. Write chi_p(c)=(c/p). The supports u,v,a,b,F are disjoint for p>=5. All formulas below are for discrepancy signs (-1)^delta_p, not an assertion of equality to ordinary local root-number ratios in general.

The uniform local projection theorem gives the complete table for p>=5:
    p|u, k=v_p(u):                  -chi_p(-1)^k
    p|v:                           -chi_p(-1)
    p|b:                           -chi_p(2)
    p|a:                           +1
    p|F, e odd:                    +1
    p|F, e=2k>0:                   -chi_p((-1)^(k+1)*F/p^(2k))
    elsewhere:                     +1.

Derivation. For p|uv with odd thickness k the defect is d-1, where d=2 if the unramified cubic splits fully, d=1 otherwise. Full splitting is equivalent to chi_p(-ab)=+1 by the separable original cubic reduction. For even thickness the defect is one iff the multiplicative companion is split, equivalently chi_p(ab)=+1. Therefore its sign is -chi_p(ab)*chi_p(-1)^k in both cases. At p|u, ab is square; at p|v it is minus a square and k is even. At p|b the thickness is v_p(b)/2, p=1 mod4, and the cluster splitting and nodal split characters coincide with chi_p(a*b0)=chi_p(2) since a=-2u² mod p and b0=b/p^v_p(b) is square. Both thickness parities give -chi_p(2). At p|a the only nonzero defect in the prior local theorem is dimension two, invisible modulo2. At odd F depth the common local line is the full Kummer image. At even F depth 2k the cluster splitting character is chi_p(b F/p^(2k))=chi_p(F/p^(2k)): the quadratic cluster discriminant differs from the whole cubic discriminant by a square unit and the latter has squareclass bF. For odd k use the d-1 defect, and for even k the nodal split character chi_p(-b F/p^(2k)) of M. This proves the table. The norm-square local group at infinity is zero or the two Kummer images are equal since a common quadratic class lies in both and real split cubic gives both real Kummer images dimension one; on the orbit F<0 or F>0 as applicable. More directly the two ordinary archimedean root numbers are both -1. For the parity formula it is safe to keep infinity together with the wild factors rather than infer local equality at every real specialization.

Let K_n=(-1)^(delta_2+delta_3+delta_infinity) and E_n the product of the even-F factors in the table. This yields a tame/finite-place exact reduction with K_n left unevaluated; no assumption of constancy or periodicity. On the original branch F is prime to 6 (canonical local orbit law) and F=+/-1 mod8 by the known dyadic orbit charts (even n gives v divisible by 4; odd n gives u divisible by 8). Thus (2/|F|)=1. The odd-F ordinary relative epsilon factors (2/p) also cancel COLLECTIVELY by Jacobi, despite the distinction between local defect and local epsilon signs.

## 2. Exact ordinary elliptic-division clocks, with no prime cutoff

Let w_m=psi_m(P) be the signed EDS on J, with w_0=0,w_1=1,w_2=2,w_3=3,w_4=-20. For good p>=5 let r_p be the exact reduction order and s_p=v_p(w_(r_p))>=1. The standard denominator and formal-group laws give
    p|w_m iff r_p|m,
    v_p(w_m)=s_p+v_p(m) when r_p|m.
Here gcd(r_p,p)=1: J has rational 2-torsion, so for p>=7 its even group order is strictly below 2p by Hasse, and p=5 has group order8. The formal logarithm gives the second equality. The division-polynomial identity t_n=w_(n-1) w_(n+1)/w_n² holds before rational reduction. At p>=5 no prime divides adjacent w's, and none divides both w_(n-1) and w_(n+1), since r_p>2. Therefore the numerator exponents are exactly the EDS exponents at n-1,n+1, and denominator exponents twice those of w_n. At p|b, the point nP reduces to a non-T nonzero 2-torsion point. Equivalently r_p is even, [r_p/2]P is not T, and r_p|2n but r_p does not divide n. Such p automatically satisfy p=1 mod4. These clocks are not conjectural accessibility tests.

Define signs for positive m:
    A(m)=prod_(p>=5:p|w_m) [-chi_p(-1)^v_p(w_m)]
    B(m)=prod_(p>=5:r_p|m) [-chi_p(-1)]
    C(m)=prod_(p>=5:r_p|m, r_p even, [r_p/2]P!=T) [-chi_p(2)].
All products are finite because each p divides w_m. Then the complete relative identity is
    R_n=K_n E_n A(n-1) A(n+1) B(n) C(2n) C(n), n>=2.
In particular the numerator product telescopes on consecutive blocks [l,u] to A(l-1)A(l)A(u)A(u+1), and on step-two blocks to A(l-1)A(u+1). This does not remove the other moving factors or prove sign variation.

For exact-order parity bits in F2 put
    beta(r)=# {p>=5:r_p=r, p=1 mod4} mod2,
    gamma(r)=# {p>=5:r_p=r, p=1 mod8, r even, [r/2]P!=T} mod2,
    epsilon(r)=# {p>=5:r_p=r, p=3 mod4, s_p even} mod2.
These are finite, factorization-side coefficients of primitive EDS values, not values obtained by assuming random primes. Then B(m)=(-1)^sum_(r|m) beta(r), C(m)=(-1)^sum_(r|m) gamma(r), and
    A(m)=(-1)^sum_(r|m)(beta(r)+epsilon(r)) * I(m),
    I(m)=(-1)^sum_(p>=5:p=3 mod4,r_p|m) v_p(m).
Indeed at p=1 mod4 A and B both contribute -1; at p=3 mod4 B contributes +1, while A contributes -1 exactly when s_p+v_p(m) is even. Thus every p=3 mod4 ordinary coordinate prime drops out except an exceptional even formal depth or a prime dividing the integer index m. I(m) can be computed by factoring m itself and testing [m]P mod p for those prime factors; no factorization of the huge specialized sextic or denominator is required. The exceptional epsilon coefficients still require arithmetic information about primitive EDS factors.

## 3. All-prime integer tail for the extra valuation digit

Unlike the shifted algebraic sextic-hit classes, an I(m) correction requires p*r_p|m. For any Y>=5 the discrepancy between I(m) and its p<=Y version on 1<=m<=N is at most
    sum_(p>Y) floor(N/(p*r_p)) <= N sum_(p>Y) 1/(p*r_p).
No +1 per prime and no upper prime or order ceiling is needed. By the archived elementary height/order estimate (PR92 TORUS_REGULAR_SQUARE_DIVISOR_TAIL, PR93 section40),
    sum_(p>Y) 1/(p*r_p) << Y^(-1/3)/log Y.
Consequently the corresponding error for I(n-1)I(n+1), 2<=n<=N, is at most 2(N+1) times this convergent tail. This is uniform integer-index control of ALL omitted extra-valuation-digit ordinary-division factors, not merely Haar mass. The product has a limiting sign distribution by finite congruence approximation, Borel-Cantelli on Zhat and this actual-index estimate; joint distribution with any fixed congruence or real arc follows similarly. No independence among the primes is needed.

The proof of the quoted bound is elementary: for X<p<=2X exact order r, p divides the denominator root of x(rP), whose log is O(r²); hence there are O(r²/log X) such primes. Split at T=X^(1/3); summing 1/r over r<=T gives O(T²/log X), and r>T uses pi(2X)=O(X/log X). Divide by X and sum dyadic blocks. This does not bound sum 1/r_p over arbitrary primitive-clock populations. In particular epsilon(r), beta(r), gamma(r) may not be discarded just because each individual clock has a known period.

## 4. Direct relative zeta transform in characteristic two

Set eta_n=(1-K_n)/2, f_n=(1-E_n)/2 and d_n=(1-R_n)/2, viewed in F2. Write formal ordinary series
    L_h(z)=sum_(r>=1) h(r) z^r/(1-z^r)
    J(z)=sum_(p>=5:p=3 mod4) sum_(j>=1) z^(r_p p^j)/(1-z^(r_p p^j))
    H_gamma(z)=sum_(r even) gamma(r) z^(r/2)/(1-z^r).
These are coefficientwise finite (for J, p^j r_p cannot exceed the coefficient index). Then, for coefficients n>=2,
    sum d_n z^n = sum (eta_n+f_n) z^n
       +(1+z+z^(-1))*L_beta(z)
       +(z+z^(-1))*(L_epsilon(z)+J(z))
       +H_gamma(z)  over F2.
No negative powers appear since r_p>2. The shift terms encode n-1,n+1; H_gamma encodes odd multiples of r/2. The ordinary-division part is now exactly a Lambert-series transform of primitive order bits plus a fully controlled higher-valuation correction.

One can also give an ordinary analytic Dirichlet series for an INTEGER lift of these parity counts. For the beta and epsilon divisor sums use zeta(s) sum h(r)/r^s; for shifted sums replace zeta(s) by zeta(s,1+1/r)+zeta(s,1-1/r), the Hurwitz zeta pair, inside the r-sum. For the b term use zeta(s)(1-2^-s) sum_(r even) gamma(r)/(r/2)^s. The analogous shifted J terms sum over moduli r_p p^j. All of these converge absolutely for Re(s)>1, as the order bits are bounded and sum_(p,j) (r_p p^j)^(-sigma) converges for sigma>1. These are transforms of integer counts congruent to the defect, not the root-number series itself. Reduction modulo2 occurs on coefficients, not on analytic values. The genuine relative sign Dirichlet transform remains sum R_n/n^s, equal to sum_(n>=2) n^-s minus twice the Dirichlet series of the 0/1 representatives d_n. No analytic continuation or pole residue of that parity-reduced series follows from the Lambert identities.

## 5. Verification and remaining obstruction

Executed exact EDS recurrence, finite integer factorization with independent trial-division prime verification, finite-field order checks for every prime dividing w_m, m<=14, formal-depth identity checks and coordinate sign comparisons for 2<=n<=7. All 27 prime clocks passed. The coordinate triple (u,v,b) signs were (1,1,1),(-1,1,-1),(-1,-1,1),(1,-1,-1),(1,-1,-1),(1,-1,-1). Although their product is +1 for all six, the direct exact 8P calculation gives (-1,-1,-1), product -1. Thus a universal constant-coordinate-product identity is false; no inference from the small initial pattern. Consecutive-block identities also checked. See code/verify/pr93_relative_division_clocks.py and observed output.

The exact remaining unknowns are the primitive-clock parities beta,gamma,epsilon, the finite-place sign K_n, and the even-F normalized-unit tail E_n. At simple good sextic hits E_n has the same rare-versus-exceptional baseline decomposition as the earlier zero-twist even-F factor (the extra character depends on depth mod4, so the half-unit counting is unchanged), but its unrestricted high-high tail has not been controlled. The all-prime estimate here applies to I only, not to E or to the primitive-order clocks. No proof that odd relative defect occurs infinitely often; no independent Selmer or root-number engine, numerical L-values, full CI or human review.