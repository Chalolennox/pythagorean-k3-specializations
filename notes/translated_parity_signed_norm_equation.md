# Permanent negativity as a parity-signed sextic–octic norm equation

2026-12-18. AI-derived; independent review pending. On fixed translated progression m=864k+3 only. Uses translated_sextic_octic_mutual_norm_bridge.md, translated_octic_boundary_large_prime_parity.md, translated_octic_full_orbit_compensation_density.md and translated_middle_companion_bias_cutoff.md.

Let E_rad=product of the DISTINCT eligible primes p>=5 dividing F_m (eligibility character gamma=2t(1-t^2)). This radical is squarefree, even valuations not excluded. The exact original root number is W_m=-mu(E_rad). The octic on this cylinder has v2(H)=1 and v3(H)=3, and its odd-depth inert parity is sigma(H)=-sign(H). Write
    |H|=54 A_o B_o Q^2
where A_o and B_o are squarefree coprime positive products of odd-valuation primes p>=5 with p=1 and 3 mod4 respectively, and Q is the positive square factor, coprime to 6 (Q need not be coprime to A_o B_o). Then sigma(H)=mu(B_o). The exact norm equality H+C F=-U K^2 becomes
    C F+U K^2=54 mu(B_o) A_o B_o Q^2.
On the progression no tame prime divides both F and H (the sole exceptional prime is excluded), so gcd(E_rad,B_o)=1. Put J_rad=E_rad B_o. It is squarefree and mu(J_rad)=mu(E_rad)mu(B_o). Thus the new signed equation
    C F+U K^2=54 mu(J_rad) A_o B_o Q^2                     (*)
is equivalent, for the actual nonzero orbit data, to mu(E_rad)=+1, equivalently W_m=-1. More generally
    C F+U K^2=-54 W_m mu(J_rad) A_o B_o Q^2.
This is an arithmetic reformulation of permanent negativity: (*) must hold at EVERY sufficiently large index in this progression. It is not a claim of equivalence for arbitrary freely chosen integer variables without the original norm identity, octic factorization, eligibility definition, and orbit restriction.

The sign of the RHS records the octic contribution directly. Under eventual negativity, both sign classes of (*) must be infinite, with densities (conditional on the progression) 0.524732009647712... for mu(B_o)=+1 and 0.475267990352288... for mu(B_o)=-1, by the previously proved exact elliptic integral formulas. Within the balanced beta region, each class has conditional density 1/2. Finiteness of one of these parity-constrained classes on the orbit, or an upper density strictly below its required density, would contradict eventual negativity. Infinite solutions of the underlying unrestricted norm equation do not alone prove either of these parity-constrained densities.

The normalized companion Vtilde=-sign(U)V satisfies Vtilde=W_m sigma(H)=-mu(J_rad); under (*) it equals -mu(B_o)=sign(H). The octic compensates in the companion/relative sign, not in the original W_m whose eligibility is unchanged.

Exact replay at m=3, t=31/49: F=-212434371414=-(2*3^3*23*83*2060749), H=-355430363035040694=-(2*3^3*24697*266511874313), E_rad=1 (gamma numerator 2uv(v^2-u^2) gives nonsquare for every p>=5 dividing F), A_o=6582043759908161, B_o=Q=1. With C=-11441,U=80,K=-66426642, both sides of (*) equal 355430363035040694. Factorization/Legendre symbols checked locally with SymPy. This is one finite check, not an infinitude certificate.
