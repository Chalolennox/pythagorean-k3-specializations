# Local Dirac test for the octic horizontal transfer

2026-12-18. AI-derived; independent review pending. Uses translated_octic_horizontal_spectral_obstruction.md, translated_octic_horizontal_aperiodicity.md and translated_octic_boundary_large_prime_parity.md. No proof of absolute sign infinitude.

Let x_k=x_0+k delta mod1 on m=864k+3, L(x)=g(x)g(x+delta) and B_k=C_k C_(k+1) for normalized companion C. Exact identity W_k W_(k+1) B_k=L(x_k). The distributional derivative of the octic horizontal step function on the circle is
 dL=2[-Dirac_a+Dirac_(1-b-delta)-Dirac_b+Dirac_(1-a-delta)-Dirac_(1+a-delta)+Dirac_(1-b)-Dirac_(1+b-delta)+Dirac_(1-a)].
This follows directly from its four negative intervals in the spectral note. The endpoints are distinct by the existing bounds. The derivative is a distribution on the real circle, not a claim that the rational orbit exactly hits any endpoint.

Select the falling jump at a. With epsilon=1/100, the two open arcs I_-=(a-epsilon,a), I_+=(a,a+epsilon) lie on its +1 and -1 sides respectively, with no other boundary. This follows from .035<a<.038, .2956<b<.2998, .4674016<delta<.4674196; endpoint hits have density zero. For any bounded sequence Y define
 J_epsilon(Y;K)=(1/(2 epsilon K)) sum_(k<K) Y_k [1_(I_-)(x_k)-1_(I_+)(x_k)].
This is half the negative distributional derivative tested with the triangular bump phi=max(1-|x-a|/epsilon,0) for a circle function Y. Equivalently it is the difference of two one-sided approximate Dirac averages divided by two. A literal delta evaluated at discrete orbit points is not the appropriate test.

By equidistribution J_epsilon(L;K)->1. For any periodic bounded sequence Y, J_epsilon(Y;K)->0 via residue-class equidistribution and equal arc lengths. This also holds for bounded finite-prime clock functions by the valuation-depth periodic approximation argument, and any Besicovitch mean-absolute limit of bounded periodic sequences with epsilon fixed. It does not hold automatically for the full companion B.

Let D_epsilon(K) count indices k<K on I_- union I_+ with B_k != L(x_k). Then exactly, up to endpoint convention,
 D_epsilon(K)/K = (# arc visits)/(2K) - epsilon J_epsilon(B;K).
Hence liminf D_epsilon/K=epsilon(1-limsup J_epsilon(B;K)). Every such mismatch forces W_k != W_(k+1); each positive W (and each negative W) accounts for at most two flips. Thus either original sign has lower density on this progression at least
 (epsilon/2)(1-limsup J_epsilon(B;K)).
It suffices to bound this single localized score strictly below 1. Under eventual constant W it must instead tend to 1. If B has a limiting conditional circle mean function continuous at a, then J_epsilon(B) tends to 0 as epsilon->0, so sufficiently small fixed epsilon certifies positive lower densities. Continuity is not assumed or proven for B. No Fourier cancellation at all other frequencies is required.

Finite arithmetic clocks have zero localized score; the octic's own infinite-prime parity already realizes the jump. Disjoint inherited sextic and octic prime supports do not imply that the full companion cannot realize it. A genuine upper bound for B, or another independent constraint on its one-sided conditional means, remains necessary. This is a local alternative to the fourth-harmonic test, not a resolution of the remaining parity problem.
