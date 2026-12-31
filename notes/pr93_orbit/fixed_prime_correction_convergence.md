# Fixed-prime periodic approximation

PR #93. AI-assisted with ChatGPT. Proof given, independent human review pending. The full orbit tail remains open.

Let J/Q be the driver, P a nontorsion rational point, and p>=5 a good prime. The compact closure H_p of ZP in J(Q_p) is infinite (the embedding is injective), hence its Haar measure has no atoms. The orbit is equidistributed in H_p: on every finite quotient by a congruence subgroup it cycles uniformly; locally constant functions approximate continuous functions uniformly.

Write t=1-x, and represent t by primitive local homogeneous coordinates (u:v). The homogeneous sextic F(u,v)=u^6-30u^4v^2-24u^2v^4-v^6 has a well-defined valuation independent of primitive representative. Its zero set on J is finite, including after restriction to H_p. The clopen sets A_k={v_p(F)>=k} decrease to this finite set, so Haar(A_k)->0. Their orbit densities equal Haar(A_k) by finite quotient equidistribution.

For the k=0 support correction, F_n=S_n Q_n^2 with signed squarefree S_n. At p of positive even valuation 2e, (2S_n/p)=(2 F_n/p^{2e} / p), since Q_n/p^e is a p-adic unit and its square does not affect the Legendre symbol. Thus the local factor is - (2 normalized F_n/p) at positive even valuation, and +1 otherwise. Primitive local scaling of F by a sixth power does not change this character. This factor is locally constant off the finite zero set. Truncate it by assigning +1 on A_k. The truncated factor is locally constant everywhere, hence factors through a finite congruence quotient of H_p and is periodic in n. Its upper disagreement density is at most Haar(A_k)->0.

The same argument works on any fixed arithmetic progression, replacing H_p by the coset aP+closure(Z mP), still nonatomic. Finite products of such factors are approximable in density by periodic sequences via the union bound. This establishes fixed-prime convergence for the specified support correction, not for unidentified additional nonlinear factors.

Remaining global hypothesis: the upper density of negative omitted prime-product signs tends to zero as the prime cutoff tends to infinity. Local nonatomicity does not imply this uniform tail estimate. A sufficient stronger condition is the vanishing upper density of indices with p^2|F_n for some p beyond the cutoff. No assertion of global convergence or original positive-sign infinitude is made.
