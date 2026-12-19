# Translated triple: exact wild/tame cancellation and the two twist norm factors

2026-12-18. Proof given using full_circle_nodal_transfer.md, translated_companion_triple_gap_dichotomy.md, and triple_eligible_support_and_cubic_norm.md; AI-derived, independent review pending. No absolute root sign conclusion.

## 1. Exact location of relative cancellation

On a certified translated triple-agreement block n,n+1,n+2, n=2 mod864, the exceptional common-root prime 767397887 is excluded at all three indices. Every inherited discriminant prime p>=5 thus sees a square unit twist, so its multiplicative local sign and eligible support are exactly identical between E and V at the SAME index. At DIFFERENT indices the inherited eligible supports are pairwise disjoint, by the preceding gap separation theorem. It is important not to confuse these two statements.

Write rho_p=w_p(E)w_p(V), and let Tame=(-1)^(number of odd-valuation primes p>=5, p=3 mod4 in d). These primes are precisely the new negative tame factors: they are outside the inherited discriminant support in this cylinder, and hypotenuse primes are 1 mod4. The real ratio is +1, while rho_2 rho_3 Tame is the full relative sign.

The anchor/depth lemma gives t congruent to -7,31/49,161/961 modulo 2^7 and 3^3. At 2 the valuations of 1-t² are 4,5,6. The squareclass of d is that of -12t/(1-t²); its normalized odd unit modulo 4 is 1,3,1 respectively throughout these cylinders. Indeed t differences have valuation >=7 and t+t0 is even, so normalized 1-t² is fixed modulo 4 even for the largest denominator valuation 6, and t is fixed modulo 4. Hence the Hilbert factors h2=(-1,d)_2 are +,-,+. At 3 the valuations of d, already certified on these cylinders, are 0,-3,1, giving h3=(-1,d)_3=+,-,-. Since C2=+,+,+ and C3=+,-,+, one obtains

                          n   n+1 n+2
    rho2=C2*h2            +    -   +
    rho3=C3*h3            +    +   -
    sign(d)               +    -   +
    Tame=sign(d)*h2*h3    +    -   -
    R=rho2*rho3*Tame      +    +   +

The identity for Tame follows directly from Hilbert reciprocity, or the character modulo four of the odd part of |numerator(d)| denominator(d) after stripping 3. Thus two new negative tame parities compensate the change at 2 at the middle index and the change at 3 at the last. This is forced, not a statistical relation.

## 2. Refine the extra twist support into coprime factors

Use the primitive translated parameter t=u/v, v>0, and define U=u+v and H=v^8 N(t), with N the degree-eight numerator in full_circle_nodal_transfer.md. For the untranslated point x=m²/b², with coprime m,b and m odd, the translated t=1-2b²/m² is primitive, so v=m². Moreover 1-t and 1+t² have squareclass 2 on this branch: the first follows from x(Q+T)=2/x(Q), the second from t'=(t_old+1)/(t_old-1) and the untranslated square identity 1+t_old² square. The rational identity d=64 N(t)/((t²-1)^3(1+t²)) implies

    [d]=[-UH] in Q*/Q*².

Since N(-1)=-54 and gcd(U,v)=1, gcd(U,H) divides 54. Hence the odd-valuation inert prime support at p>=5 splits into two disjoint sets, those of U and H. Define sigma(Z)=(-1)^(#p>=5, p=3 mod4, v_p(Z) odd), for nonzero integers Z. Then Tame=sigma(U)sigma(H). This is a statement about parity of odd valuations, NOT the distinct-prime parity of the original multiplicative support.

For the three translated cylinders, U/v=1+t; v=m² odd, so the 2-adic normalized unit mod4 and valuations at 2 and 3 of U equal those of 1+t modulo the appropriate even valuation at 3. In fact v3(v) is even, so v3(U) need not literally equal that of 1+t, but their PARITIES agree. (At 2 v is an odd square.) The anchor data are:

                    n   n+1 n+2
    v2(1+t)         1    4   1
    odd unit mod4   1    1   1
    v3(1+t)         1    0   1

These data persist under the respective 2^7 and 3^3 perturbations. As sigma(Z)=sign(Z)*chi4(Z/2^v2(Z))*(-1)^v3(Z), this gives sigma(U)=(-sign U_n,+,-sign U_(n+2)) on the selected real interval, where U_(n+1)>0. One neighbor has z<2 and hence U>0; the other has z>2 and hence U<0. Therefore the possible exact patterns are

    middle sheet       sigma(U_n,U_m,U_(n+2))   sigma(H_n,H_m,H_(n+2))
    y_m>0                      +,+,-                   +,-,+
    y_m<0                      -,+,+                   -,-,-

Here m=n+1, and the sheet identification follows directly from z(Q_m-P)=(y_m+1)^2/(1-z_m)^2+1-z_m and z(Q_m+P)=(y_m-1)^2/(1-z_m)^2+1-z_m. The two sheets each have half the real Haar measure of the interval; each table row therefore occurs with exact density c/2 in the certified blocks (c>1/21000).

In particular H at the middle index ALWAYS has an odd number of p>=5, p=3 mod4 with odd valuation, so at least one such prime exists in the octic factor. It is absent from the inherited discriminant support at that index. On the lower sheet all three H factors have odd such parity. This gives a structural source of the compensating tame sign, independently of whether W is positive or negative.

Exact Fraction anchor calculation and 738 perturbation checks (3 anchors * 2 primes *41 shifts *3 unit denominators) passed for the data on v2(U/v), its odd unit modulo 4, v3(U/v), the d odd unit modulo 4, and v3(d). This numerical replay is corroboration, not the proof of the residue-cylinder stability above. No new full factorization or independent CAS replay.

## 3. Remaining obstruction

The new twist signs are now completely located on this region. However they cancel the wild sign changes exactly, leaving the inherited eligible parity as the sole absolute unknown. The octic nonneutrality (sigma(H)=-1) does not determine the parity of eligible primes dividing the sextic F. Thus this is an independent forced norm contribution and exact cancellation mechanism, not a proof that the original root number changes sign. The cubic sextic-field ideal parity target remains open.
