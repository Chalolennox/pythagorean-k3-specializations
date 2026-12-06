# Infinite weighted Haar cancellation

Proof given, human review pending. Depends on the odd adelic and corrected two-primary weighted constant notes; does not establish prime-average convergence.

Over the eligibility field F=Q(U,sqrt(g)), put B_l=T_l/(rho_l(sigma)-1)T_l, I_l=[B_l:<b_P>], W_l=I_l 1_{b_U in <b_P>}. Determinant-zero loci have measure zero by openness. Conditional on full torsion action, splitting field action, P division action, eligibility and all 2-primary candidate action (sigma-algebra A), the odd candidate translations are independent uniform by full odd adelic Kummer image and primary decomposition. Quadratic eligibility cannot cut odd translations. Consequently E[W_l|A]=1 and E[W_l^2|A]=I_l. For finite odd S, E[W_2 product_{l in S} W_l]=E[W_2]=1, by projection of Haar to the 2-primary group.

Index event: Nakayama implies I_l=1 iff b_P generates coker(g-I) mod l. Under unrestricted Q Haar the mod-l affine image for P is full (follows from full odd translation over K and full linear image). For q=l, GL2 order q(q-1)^2(q+1). Rank-one g-I count (q^2-1)+(q-2)q(q+1)=q^3-2q-1. Rank zero occurs only at identity. Conditional failure probabilities for cokernel dimensions 0,1,2 are 0,1/q,1. Thus
Pr_Q(I_l>1)=(q^3-q-1)/(q^2(q-1)^2(q+1))=q^-2+O(q^-3).
Restriction to F multiplies any event probability by at most [F:Q], so the sum of odd index-event probabilities is finite. No independence of linear actions is needed.

Borel-Cantelli gives an almost surely finite A-measurable set R={odd l:I_l>1}. Outside R, W_l=1. For X_n=W_2 product of first n odd weights, the filtration A plus first n odd candidate translations makes X_n a nonnegative martingale with expectation 1. Its almost sure limit is X_inf=W_2 product_{l in R} W_l. Partitioning by the countably many finite sets R, conditional independence gives E[X_inf|A]=W_2. Hence E[X_inf]=1, and Scheffe's lemma gives L1 convergence and uniform integrability. No second moment bound required.

Conclusion: C_Haar=1 for the infinite weighted product, conditional on documented arithmetic inputs. This does NOT prove C_prime=1: uniform weighted Chebotarev and growing-prime tail estimates remain open. In particular Haar Borel-Cantelli cannot simply be transferred to actual Frobenius samples.

Companion finite matrix enumeration checks the local count and affine failure formula; symbolic proof does not depend on finite enumeration.
