# Fractional residual-index moments and smooth-part tightness

Proof given, human review pending. Builds on the odd adelic image, monomial Hecke estimates and odd support note (3e6253f). No arithmetic full moment or Problem H theorem claimed.

Write Q_p=J(F_p)/<P> = C_a x C_b with a|b, I_p=ab. Use degree-one good primes of the fixed eligibility field F, with pi_F normalization, or rational primes over Q. Omit finitely many bad primes and residue-characteristic division levels (for sufficiently large rational p, p cannot divide N_p by Hasse and rational 2-torsion).

## Haar moment

For additive Haar M in Mat_{2x3}(Z_q), the minimum entry valuation V1 has law (1-q^-6)q^-6k. After removing this common power and choosing a unit pivot, the remaining 1x2 row gives the second invariant. Alternatively the cokernel-size valuation has the distribution of a sum of independent geometric variables of parameters q^-3 and q^-2: eliminate the first row, whose minimum valuation has parameter q^-3, by a unimodular column change; the second row remains independent uniform, and the gcd of maximal minors is the product of the first-row gcd and the gcd of the last two second-row entries. These variables are NOT individually the ordered Smith invariants. Thus E_add I_q^s=(1-q^-3)(1-q^-2)/((1-q^(s-3))(1-q^(s-2))) for s<2. Conditioning on g invertible bounds E_aff(I_q^s-1) by O_s(q^(s-2)). Full odd affine product and finite-index comparison over F (including 2) give E_Haar I^s finite for 0<s<1. No transfer to full arithmetic moment asserted.

## Exact divisor and incidence identities

J_s(m)=m^s product_{q|m}(1-q^-s)>0, sum_{m|n}J_s(m)=n^s. Thus sum_p I_p^s=sum_m J_s(m) # {p:m|I_p}. For p in (X/2,X], H_X(D)=sum_{m<=D} # {p:p|B_m}=sum_p floor(D/d_p), where d_p=ord_p(P). A_X(D)=# {p:d_p<=D}=sum_{k<=D} mu(k) H_X(D/k). Heights give A_X(D)<<min(X,D^3)/log X, hence normalized index moment O_s(X^(2s/3)) for 0<s<3 by partial summation. No cancellation in the Mobius inversion follows from the unsigned height bound. A uniform normalized moment O(1) for any s>0 suffices for support tightness; even O(X^(s/4-delta)) with delta>0 suffices to bridge the odd-prime gap by Markov and the existing small-prime cutoff.

## Truncated odd exponent moment

Define T_s(X;Y)=pi_F(X)^-1 sum_p sum_{m|b_p, m odd, m<=Y} J_s(m). Since 1[m|b_p]<=C_m/phi(m), the existing monomial Hecke GRH estimate for C_m, with uniform conductor bound and Haar mean 1/m, gives
T_s <= sum_{m<=Y} J_s(m)/(m phi(m)) + O_F(X^-1/2 log^C(XY) sum_{m<=Y} J_s(m)m^2/phi(m)).
The first sum is bounded for 0<s<1; the error is O_{s,epsilon}(X^-1/2 Y^(2+s+epsilon) polylog(XY)). Therefore T_s=O_{F,s,epsilon}(1) for Y<=X^(1/(4+2s)-epsilon), with fixed positive margin. This is an exponent-divisor bound, not the full index-divisor moment: m|I does not imply m|b.

## Smooth-part tightness

Let b_{p,Z}=product_{odd q<=Z} q^v_q(b_p). If b_{p,Z}>L and LZ<=Y, multiplying prime factors with repetition until first exceeding L yields m|b_p with L<m<=LZ. Since J_s(m)>>_{s,eta}m^(s-eta) for any 0<eta<s (finite small-prime factors absorbed into constant), positivity gives
# {p:b_{p,Z}>L}/pi_F(X) << L^(-s+eta).
The odd smooth part of I_p is <=b_{p,Z}^2, so the analogous index bound has exponent (-s+eta)/2. This controls accumulation of small prime factors and high powers, uniformly within the truncation range, not intermediate single large prime factors.

For Z=X^alpha, 1/5<alpha<1/4, the rough part of I_p has at most four prime factors counted with multiplicity for sufficiently large X. If it has at least three, I_p>Z^3 and d_p<<X^(1-3alpha); the height bound yields density O(X^(2-9alpha)), which tends to zero for alpha>2/9. Thus choose 2/9<alpha<1/4 and sufficiently small s with alpha<1/(4+2s). Outside a density-zero set, at most two rough prime factors remain. Two factors whose product exceeds X^(2/3+epsilon) are also excluded in density by heights. The one-factor case and two-factor products below that threshold remain open. All smooth-part estimates conditional on stated Hecke GRH; height reductions unconditional. No new computational claims.

## Earlier exploratory approaches

Projective stabilizer compression gives F_q=Ind_B^G 1_{ker rho}, where rho maps the projective covector stabilizer to AGL1(F_q). Its dimension-(q-1) constituent induces to dimension q^2-1, so this alone gives no improved Chebotarev cutoff. Divisor switching counts p|B_m with N_p/m odd prime, exactly equivalent to pairs (p,q) with q|I_p and N_p/q<=D. A uniform bound O(D^(4/3-delta)) would suffice in combination with the small-prime cutoff. The predicted dyadic asymptotic D log(2)/((1-beta)log^2 X) for D=X^beta is heuristic only. Earlier chat numerical tables lack a reproducible execution record and are NOT certified or used here. Ordinary Koblitz sieve exclusions at auxiliary r not dividing m only constrain det(I-g_r), not translations, and give logarithmic rather than polynomial density savings. No literature theorem claimed without verification.
