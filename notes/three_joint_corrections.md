# Eliminating one or two corrections from the four-twist identity

Continues uncorrected_controls_four_twists.md. This derivation uses the local root-number formulas in Theorem 2.8 of https://doi.org/10.1007/s40993-016-0060-8. Independent review pending.

## Three individual comparisons

Fix a branch i and write L(r)=W(E_i^(r)) W(B^(br)), c=c_n, d=d_n, J=J_i(n), and F=N_i the positive sextic stripped of 2 and 3. Use n>=2. For r nonzero rational set m(r) equal to the absolute numerator times denominator in lowest terms, stripped of 2 and 3. Write

    A(r) = -w_2(E_i^(r)) w_3(E_i^(r)) (-1/m(r)) W(B^(br)),
    H(r) = {p | F : v_p(r) even},
    r_p = r p^(-v_p(r)),
    Z(r) = product over p in H(r) of [-(c r_p / p)].

Parenthesized residue symbols are Jacobi or Legendre symbols. A(r) uses only two local root numbers, reduction modulo four, the sign and the 11-adic valuation of br. We claim

    L(r) = A(r) Z(r),
    L(q) L(qc) L(qcd) = J A(qd) Z(qd).

The second line substitutes the first into the four-twist identity. For q=1, H(d) consists precisely of primes of positive even sextic valuation. For general q, it consists of primes where v_p(q) and v_p(F) have the same parity. In particular H(qd) is empty if F is squarefree and q has even valuation at every p|F. Then the three individual comparisons have a completely explicit product J A(qd). Testing the hypothesis is a separate cost. If q already has odd valuation at every p|F, use q in place of qd as the eliminated vertex by interchanging q and qd.

## Local proof

At p>=5 on the sextic, the untwisted reduction is multiplicative. Its splitting character is (c/p). Indeed -c6 has square class -3B(t) for B(t)=2t/(1+t^2), and its ratio to 2t(1-t^2) is a square modulo D(t)=0 by (1-t^2)^3=-27t^2(1+t^2). The isogeny calculation identifies this class with c. An even valuation twist gives local sign -(c r_p/p), while an odd valuation twist gives (-1/p).

Away from the sextic and the hypotenuse there is good reduction, contributing 1 at even depth and (-1/p) at odd depth. At hypotenuse primes p>=5 the valuation of 1+t^2 is even, since y^2=x(1+t^2) on the driver and x has square class 1 or 2. These primes are 1 mod 4. At positive depth h the original short coefficients have valuations -h,-h and the discriminant valuation is -3h. After twisting, the discriminant valuation is thus 0 or 6 modulo 12. The j-invariant is integral, so the minimal valuations are 0 or 6 and the local signs are 1 in either case. This agrees with the same rule. Multiplying the odd-depth terms gives (-1/m(r)). The real place contributes -1. This proves the first formula.

## A stronger two-comparison reduction and its precise residual bit

Since c is a unit at every p|F, the sets H(r) and H(rc) agree and

    Z(r) Z(rc) = product over p in H(r) of (c/p) = T(r).
    L(q) L(qc) T(qd) = J A(qd) A(qcd).

Thus there is an unconditional three-sign identity with two individual comparisons and one residual arithmetic sign. For q=1 only INELIGIBLE positive even-depth primes affect T(d). The right side is factorization-free. When T(qd)=1 only two comparisons remain. This does not prove the residual sign always equals 1. Nor does it supply the two individual signs from their product.

## Checks

Run python scripts/verify_three_corrections.py with cypari2 installed. Uses the 48 stored comparisons in notes/period9_global_signs.csv and the checked factors in scripts/verify_period9_global.py. For base and octic use qd as eliminated vertex. For the deliberately ramified input use q. The empty-set criterion holds in every row, and all three- and two-comparison checks pass. These are checks against previous sign data, not new independent samples.

Two additional local checks outside the short sample for the original branch at q=1 illustrate exactly what cancellation does. At n=612, p=83 has depth two, (c/p)=1, and d_p=51 mod 83. Both d and cd give local signs -1. At n=32, p=23 has depth two, (c/p)=-1, and d_p=11 mod 23. The local signs are -1 and +1. Only the latter prime contributes a minus to T(d). Neither calculation asserts that no other prime contributes at that index.
