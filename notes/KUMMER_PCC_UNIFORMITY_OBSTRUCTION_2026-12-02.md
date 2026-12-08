# PCC uniformity obstruction and rough-index criterion

Proof certificate; human review pending. No new numerical computation. No closure of (L), (PG), (M), full S2 or Problem H. Complements KUMMER_PROJECTIVE_ZERO_CORRELATION_2026-12-01.md and KUMMER_SMITH_ROUGH_AND_SPARSE_SIEVE_2026-12-02.md.

Source: M. R. Murty, V. K. Murty and P.-J. Wong, The Chebotarev density theorem and the pair correlation conjecture, JRMS 33 (2018), 399–426, https://www-math.nsysu.edu.tw/~pjwong/stuff/PCC-JRMS.pdf . Checked Conjecture 3.2 (p. 408), Theorem 5.3 (p. 412), and the displayed final bound of its proof (p. 414) directly against the PDF.

## Certificate 1: zero-frequency obstruction

Let chi be an irreducible character of degree n, over a fixed base F, and let L_chi(T)=log A_chi+[F:Q] n log T denote the logarithmic conductor parameter. Under GRH the zeros have real ordinates gamma. In the pair correlation sum of Section 3 the weight on a difference t is 4/(4+t^2), and the phase is exp(2 pi i Y t). At Y=0 all summands are nonnegative and each diagonal term is one (count zeros with multiplicity as separate entries). Thus P_T(0,chi)>=N_chi(T), with the corresponding convention on positive or signed ordinates. For each fixed chi, the standard zero-counting asymptotic as T tends to infinity gives N_chi(T) asymptotic to a positive absolute constant times [F:Q] n T log T. In particular liminf P_T(0,chi)/(T L_chi(T)) is bounded below by a positive absolute constant. No uniform zero-counting remainder is required: first let T tend to infinity for each fixed chi.

Conjecture 3.2 includes Y=0 for every positive A. Its specialization m_chi=n, c_chi=1/n, r=1 would, if uniform in chi, give P_T(0,chi)/(T L_chi(T)) <= C_A/n. Consequently n is bounded in terms of C_A. For the full affine projective torsor representations of degree q^2-1, this is impossible as q tends to infinity. More generally any coefficient c_chi tending to zero with r=1 is ruled out in this uniform all-frequency formulation. This is not a claim that a fixed-representation bound with representation-dependent constants is false, nor a refutation of an appropriately restricted-frequency conjecture.

## Certificate 2: formal substitution versus actual uniform estimate

Under full affine image the nonzero projective characters Theta_uv have degree n=q^2-1 and are irreducible: restriction to the normal translation group is the direct sum of distinct nonzero additive characters in one transitive GL2 orbit, so every invariant subspace is zero or the whole representation. The division-point orbit field has relative degree q^2 and is unramified outside q and a fixed finite set. The archived conductor bound gives L_chi(x)=O_F(q^2 log(qx)).

Formal substitution in Theorem 5.3 with m_chi=n, c_chi=1/n, r=1 would give O(sqrt(x) log(x) log(qx)). This is NOT a valid family-uniform conclusion from the strong PCC as stated, by Certificate 1. Substitution with c_chi=1 instead formally gives O(sqrt(x) q polylog(qx)); it would cover q<=X^(1/2-epsilon) but not the critical endpoint.

There is a separate proof-audit issue. The final displayed estimate on p. 414 includes terms of sizes sqrt(x) L_chi(x) and chi(1) [F:Q] sqrt(x) log x, and a factor x^(-1/(4 pi A m_chi [F:Q])) multiplying L_chi(x) inside the sqrt(x) bracket. These terms do not individually imply the advertised degree-saving bound uniformly when m_chi grows like q^2 and q grows as a power of x. This observation is about the displayed proof and the proposed growing-degree application; it is not a proof that the theorem's conclusion is false. A fresh uniform argument (possibly using smooth weights and explicit low-zero control) is needed. Do not assert even the ordinary PCC cutoff as an established application without resolving this issue.

## Certificate 3: sufficient conditional arithmetic estimate

Use the nonnegative joint-index majorant F_q from KUMMER_JOINT_CONDUCTOR_PROJECTIVE_2026-12-01.md. On unramified Frobenius it is the count of nonzero fixed covectors annihilating the two translation coordinates, divided by q-1. Its Haar mean is 1/(q^2(q-1)). Its exact decomposition is
F_q=Theta_00/[q^2(q-1)]+q^(-2) sum_{[u:v] in P^1(F_q)} Theta_uv.
For all sufficiently large q assume full local affine image over each fixed eligibility field. Assume GRH for zero-direction orbit zetas and, independently, the following uniform prime-power bound for nonzero directions:
|psi(x,Theta_uv)| <= C sqrt(x) q^(1-delta) log^C(qx), for some fixed 0<delta<1, uniformly for q in the required polynomial range. This bound is a hypothesis, not a consequence established here.

Sum over q in (Y,2Y] and projective directions; there are q+1 directions, so the total error is O(sqrt(X) Y^(1-delta) polylog(X)) for polynomial Y. The zero direction has ordinary degree cost O(q^2 sqrt(X) polylog(X)); after normalization and summing q it costs O(sqrt(X) polylog(X)). Its mean contributes O(X/Y^2), with fixed-field constants. Taking the difference of weighted prime-power sums at 2X and X, nonnegativity of F_q on every group element means that discarding higher powers and higher residue-degree primes gives an upper bound for degree-one prime sums. Divide by log X, and take the finite union of eligibility fields. Ignore the fixed bad primes and q=p (which is impossible in the near-critical range for large X).

In the residual near-critical band d_p>=sqrt(X)/log^A(X), d_p<=sqrt(X)log^A(X), the quotient order is O(sqrt(X)log^A(X)). Every residual cq or cqr has at least one rough prime q>X^(1/4-epsilon), where epsilon<1/12 as in the Smith note. Sum the above bound over dyadic Y between these limits. Multiply by log^(2A)(X)/X to majorize inverse-square weights. The main term gives O(X^(-1/2+2epsilon) polylog(X)), and the error gives O(X^(-delta/2) polylog(X)). Both are summable on dyadic X. Thus the assumed uniform character bound closes the near-critical rough-index contribution, including repeated rough factors, but does not close the intermediate/deep small-order region.

More generally for a fixed dyadic X with d>=X^gamma and q>=X^lambda, the same argument works if q<=O(X^(1-gamma)), gamma+lambda>1/2 and 1/2+(1-gamma)(1-delta)-2gamma<0. No stronger deep-region claim is made.

## Verification status

This is a mathematical proof certificate, not a computational verification of an analytic conjecture. The zero-frequency contradiction and conditional summability implication are self-contained modulo the standard zero-counting formula and the previously archived affine/conductor inputs. No executable numerical test can establish the uniform analytic bound. No PR83 change. Independent human review requested.
