# Exact horizontal root transfer for the octic congruent-number family

2026-12-18. AI-derived; independent review pending. Continues translated_octic_elliptic_discriminant_and_root_number.md, translated_middle_norm_slip_density.md and translated_octic_full_orbit_compensation_density.md.

On m=864k+3 put G(H)=y^2=x^3-H^2x. Its root number is sign(H) on this progression. A stronger 2-adic invariant is available: t=31/49 mod 128 implies t=15 mod16, v odd so v^8=1 mod16, and direct substitution gives N(15)=10 mod16. Hence H=10 mod16 and H/2=5 mod8 for every sample. Checked at the anchor H=-355430363035040694; polynomial modular evaluation agrees.

For any two orbit indices i,j in the progression, G(H_j) is the quadratic twist of G(H_i) by H_j/H_i, equivalently by H_i H_j. Set D=H_i H_j/4. D is odd and D=1 mod8 (both H/2=5 mod8). Multiplying by 4 does not change the quadratic twist isomorphism class. Signed squarefree part d of D is also 1 mod8 (odd squares=1 mod8). Its absolute squarefree parameter is 1 mod8 when D>0 or 7 mod8 when D<0, so the classical congruent-number root-number table gives W(G(D))=sign(D). Therefore
    W(G(H_i)) W(G(H_j)) = W(G(H_i H_j)).
This is exact for arbitrary two indices in the selected progression, not just a fixed lag. At tame p the horizontal twist parity is the symmetric difference of the odd-valuation supports; common odd valuations cancel. The stated 2-adic constraint is why there is no residual global sign correction here.

In fact for ANY finite list of sampled H_i (repetitions allowed), put M=prod H_i. After removing the even part of its 2-adic valuation, the signed squarefree class is 1 mod8 if the list length even and 2 mod8 if odd. Proof: each odd unit H_i/2=5 mod8; odd square factors do not affect mod8, and if the 2-adic exponent is odd the remaining factor 2 gives residue 2 mod8. From the same table W(G(M))=sign(M)=prod W(G(H_i)). Hence horizontal root signs respect all finite products on the generated squareclass subgroup; this does NOT imply equality of the underlying squareclasses. No parity or rank conjecture used.

## Lag-one density on the selected progression

Let r=u(1-beta), h=u(1-alpha), a=r/2,b=h/2 and delta={864 theta} from translated_middle_norm_slip_density.md. W(G(H))=-1 on P=[a,b] union [1-b,1-a] in circle coordinates, with measure h-r. For a lag ell in progression index, the horizontal flip probability is exactly mu(P symmetric_difference (P-ell delta)), and the lag autocorrelation is 1-2 times that probability. For ell=1, the only intersections P with P-delta are [1-b-delta,b] and [1-b,1+b-delta], of lengths h+delta-1 and h-delta. The requisite ordering follows directly from a<.0525, .2956<b<.2998 and .4673<delta<.4675, established by the earlier integral/shift bounds. Thus intersection measure 2h-1 and
    flip frequency = 2(1-h-r) = 0.663570901240172...,
    agreement frequency = 2(h+r)-1 = 0.336429098759828...,
    autocorrelation = 4(h+r)-3 = -0.327141802480344... .
Numerical values are approximate quadrature of exact ergodic formulas; arithmetic and interval ordering are exact. This lag is 864 original indices, not an ordinary consecutive-index law.

## Companion horizontal comparison

Write Vtilde=-sign(U)V as before. From W(E_i) Vtilde_i=-W(G(H_i)), for two indices i,j we obtain
    W(E_i) W(E_j) Vtilde_i Vtilde_j = W(G(H_i H_j)).
Under eventual W(E)=-1 (or eventual +1), the normalized companion must match the octic horizontal transfer eventually at every fixed lag. Infinitely many mismatches at lag 864 would force infinitely many original sign flips and hence infinitely many signs of both kinds. This is a sharper target than mere permanent absolute agreement and is independent of a global phase convention. The horizontal law is exact, but there is no proof of such mismatches yet. No new numerical original/companion root-number calculations or reviewer verification.
