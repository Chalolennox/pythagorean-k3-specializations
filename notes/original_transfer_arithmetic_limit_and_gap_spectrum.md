# Actual periodic local-product counterexample and single-mode gap criterion

2026-12-18. PR93. Proof given, independent review pending. Continues original_transfer_frequency_rank_four.md. Owner requests a structural proof of an algebraic companion gap ratio. This note identifies why periodic local factors alone cannot imply algebraicity, even on this exact curve, and gives a weaker, concrete spectral target for the arithmetic companion. No proof of that target or absolute-sign infinitude. Main and PR83 unchanged.

## 1. The actual fourth-norm sign is a pointwise product of periodic finite-precision factors

On odd n=2m+1, the archived dyadic formula in full_circle_nodal_transfer.md and original_orbit_nodal_transfer_density.md gives d/64 in Z_2^times and d/64=1 mod8. Write d=2^6 U/V with signed odd coprime U and positive odd V. Then U/V=1 mod4 implies

    sign(d)= product_(ell odd prime, ell=3 mod4) (-1)^{v_ell(d)}.

Indeed the mod4 character of U/V equals sign(U) times the product of mod4 characters at the prime factors of abs(U)V with their valuations, and equals +1. Signed valuations and their absolute values give the same parity.

For each odd ell and integer k>=1, define the bit 1_{|v_ell(d(t_n))|>=k}. The set of points with this finite precision property is clopen on the compact ell-adic group J(Q_ell): the rational function d(t(Q)) extends as a morphism from the smooth proper curve to P^1 (zeros and poles included), and the condition is a union of clopen projective valuation discs. A clopen subset of the compact totally disconnected group is a union of cosets of some finite-index open subgroup: cover it and its complement with finitely many open subgroup cosets and refine to their common subgroup. Hence its restriction to the orbit nP, and in particular to odd n, is periodic. This does NOT claim each untruncated single-prime parity factor is periodic; valuations can be unbounded.

Since each nonzero rational d(t_n) has only finitely many nonzero valuations, the full relative sign on odd indices is exactly

    R_(2m+1) = product_(ell=3 mod4 prime) product_(k>=1)
                      (-1)^{1_{|v_ell(d(t_(2m+1)))|>=k}}.

At each fixed m this product is eventually constant as finite truncations exhaust its factors. Every finite truncation is periodic. Nevertheless the full odd word has transcendental opposition density and ratios M5/M22 (original_transfer_frequency_rank_four.md). This is an ACTUAL arithmetic counterexample, not only an abstract clock simulation: finite periodic products and pointwise stabilization cannot imply algebraic frequencies of the limit. The root-number local factors for the companion likewise cannot be presumed to have a frequency-preserving cutoff limit.

## 2. Strict failure of mean approximation

Let g_m be the transfer opposition bit and T_m any periodic bit, with density rho. Irrational equidistribution on each residue class gives exact independence of T and g. Therefore

    dens(g != T) = gamma + (1-2gamma) rho >= gamma > 0.07685,

where gamma=mu(A). Thus the actual local product in Section 1 cannot converge to g in Cesaro Hamming mean, regardless of the order of exhausting its finite prime/precision factors. The lower bound is optimal over periodic predictors (T identically zero). The same lower bound holds for logarithmic mean by partial summation; no transfer of primewise pointwise convergence to averages is possible.

In fact each gap event C_j of g is a rotation cylinder of measure M_j. Its discrepancy from any periodic bit of density rho is M_j+(1-2M_j)rho>=min(M_j,1-M_j). For j=5,22 this gives a strict positive lower bound. So even replacing the sign by a fixed return-gap event does not remove the nonuniformity problem.

This isolates an actual problem with a proposed structural proof based solely on locally periodic arithmetic or pointwise prime product. A successful proof must exploit an additional property of the genuine inherited sign or evaluate a joint arithmetic-real average.

## 3. Explicit gap-five and gap-twenty-two sectors

Use h=q(P), a,c,b=1/2-h, theta=2h, x_m={h+m theta}, A as in original_transfer_sturmian_gap_law.md. Sweeping the same length-23 exact cut partition, and merging adjacent cells with the same first return, gives the two single-arc gap cylinders

    C5:  [c+3-10h, 1-c),
    C22: [11-c-34h, c+3-10h).

Verified by exact rational sorting and symbolic coincidences, using the certified enclosures for a,c,h from the previous gap-law script (outward rounded at 10^-12). The endpoints are respectively approximately (.507330630,.535870635) and (.482754935,.507330630). Their lengths recover M5 and M22 exactly.

Both sectors lie in (.464,.536), on which cos(2*pi*x)<-0.97 by cos(t)>=1-t^2/2 and pi<22/7. M5>0.02853, M22>0.02457 (same exact rational enclosures; verify M22 actual length .02457569). Therefore each has an explicit strictly negative first harmonic:
    integral_C5 cos(2*pi*x) dx < -0.0276,
    integral_C22 cos(2*pi*x) dx < -0.0238.
For C5 the exact value is [sin(2*pi*(1-c))-sin(2*pi*(c+3-10h))]/(2*pi), approximately -0.02823968; for C22 replace endpoints accordingly, approximately -0.02453938. The strict coarse bound for C22 can be obtained from M22>0.02457 and cos<-0.97, whose product .0238329 exceeds .0238. Approximation values not used as proof.

## 4. A weaker arithmetic target than algebraicity of a gap ratio

Let v_m be the full odd-companion positive bit. Write D_j(m)=v_m v_(m+j) product_(1<=k<j)(1-v_(m+k)), the actual gap-start indicator. Eventual negativity of original W gives v=g beyond its cutoff, hence D_j=1_Cj(x_m) eventually. In particular the two cosine moments must exist and obey the strict negative bounds above:
    lim N^-1 sum_(m<N) D_5(m) cos(2*pi*x_m) < -0.0276,
    lim N^-1 sum_(m<N) D_22(m) cos(2*pi*x_m) < -0.0238.

Consequently proving independently that either one of these signed Cesaro correlations vanishes (or even has a nonnegative limsup) proves original positive infinitude. No need for existence, rationality or algebraicity of the companion's gap ratio. Every finite-precision local approximation to D_j is periodic, and hence has correlation exactly zero by irrational equidistribution. One sufficient condition is approximation in this single Fourier moment only, much weaker than full mean convergence or uniform tail-density control. The actual untruncated moment is NOT evaluated by this observation. The failure of mean approximation for the relative word in Section 2 explains why a limit interchange still requires independent arithmetic evidence. The real gap cylinders are negative under this observable; a proof of uniform real phase distribution of actual companion gap starts, even just in this first harmonic for one named gap, would supply the missing argument.

Verification: exact rational length-23 sweep for the two intervals, with endpoint-affine coefficients, executed in JavaScript; uses enclosures from code/verify/pr93_sturmian_return_gap_certificate.py. No new absolute-sign computation or CI. The prime-product argument and moment obstruction are proofs from archived local identities.
