# Joint residual index: moments and support (2026-12-01)

Proof given, human review pending. Builds on KUMMER_WEIGHTED_ACCESSIBILITY_2026-12-01.md, KUMMER_FRACTIONAL_MOMENTS_2026-11-29.md, KUMMER_ODD_SUPPORT_AVERAGE_CHEBOTAREV_2026-11-28.md and the candidate independence certificate. No new arithmetic moment theorem.

For a fixed candidate U over its eligibility field, write I= [J(F_p):<P>] and R=[J(F_p):<P,U>]. Accessibility iff I=R. Hence the normalized arithmetic moment of R^(1+s), 0<s<1, bounds the corresponding accessible moment of I, after a finite sum over candidate fields and degree-one primes. Growth O(X^theta), theta<s, suffices for fixed-frequency diagonal summability by the weighted accessibility note.

## Haar moments
For additive Haar 2x4 matrices over Z_q, row elimination gives independent geometric valuations with parameters q^-4 and q^-3 for the gcd of maximal minors. Thus E R_q^r=(1-q^-4)(1-q^-3)/((1-q^(r-4))(1-q^(r-3))) for r<3. This exact formula is for additive matrices, not affine Frobenius. Conditioning the first two columns plus identity to be invertible bounds E_aff(R_q^r-1)=O_r(q^(r-3)). Full odd translation product and finite-index local comparison (including 2) give finite global Haar moments for 0<r<2, conditional on the archived adelic inputs. No arithmetic transfer.

## Joint character majorant
For q odd, V=F_q^2, G=(V+V) semidirect H with SL2<=H<=GL2 and full translations, C_q counts nonzero covectors lambda fixed by g with lambda a=lambda b=0. F_q=C_q/(q-1) majorizes 1[q|R]. Orthogonality gives C_q=q^-2 sum_{u,v in F_q} Theta_uv, where Theta_uv=sum_{lambda!=0,lambda g=lambda} exp(2pi i lambda(ua+vb)/q). Each is the character induced from the stabilizer of a nonzero covector with the indicated additive translation character (degree q²-1). Nonnegative coefficients imply degree-weighted character cost exactly q+1. Transitivity and uniform translations give E F_q=1/[q²(q-1)], versus 1/[q(q-1)] for one point.

Under Hecke GRH and the corresponding uniform conductor bound for these joint monomial characters, the prime sum error is O_F(q sqrt(X) log^C(qX)). The conductor bound has not been separately established here. Summing over L<q<=Y gives normalized support bound O(1/(L² log L)+Y² X^-1/2 log^C' X), cutoff X^(1/4-epsilon).

## Height bound and open window
For independent P,U the relation lattice has index #<Pbar,Ubar>, regardless of accessibility. The rank-two height proof therefore bounds # {p~X:R>=Y} by O(X²/(Y² log X)), with fixed field constants. Large prime factors q>X^(1/2+epsilon) are negligible in density. The joint support window is (X^(1/4),X^(1/2)), with margins; this is not the single-point support window. An averaged signed error bound |sum_{Y<q<=2Y} E_q| << sqrt(X) Y^(1-delta+epsilon) for some delta>0 would overlap the height region and close joint large-prime support (assuming the other stated inputs). This is a target, not proved; support tightness alone does not give weighted moments.

## Earlier counting reduction and correction
If A(X,Y)=# {p~X:k_p=1,I>=Y} << X²/(Y^(2+eta) log X), integrating the minimum of this and the trivial count gives M_s<<X^((1+s)/(2+eta)), hence theta<s for s>1/(1+eta). This is only a sufficient conjecture. For the elementary large-index cutoff Y=X^alpha, the earlier chat estimate X^(1-alpha(1-s)) follows by integrating the rank-two tail, and is insufficient. For multiple accessibility, rank-three height gives normalized tail min(1,X^(2/3)/Y^(5/3)); integrating gives M_s<<X^(2(1+s)/5) for s<2/3, O(X^(2/3) log X) at s=2/3, O(X^s) for s>2/3. Direct rank-three inverse-square summability is already stronger for the purpose at hand.

No new Magma execution. A finite group replay and weighted moment numerical experiment remain to be implemented. No claim on full Fourier tails, Supp for the single-point index, extreme tails, C_prime or Problem H.
