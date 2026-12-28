# One-sided smoothed explicit formula for the rough-index sieve

Proof given, human review pending. Complements KUMMER_PCC_UNIFORMITY_OBSTRUCTION_2026-12-02.md. Removes the archimedean remainder obstruction for the upper-bound sieve, but does not prove the required nontrivial-zero estimate, (PG), (L), (M), full S2 or Problem H. No numerical computation.

## Assumptions and notation

Fix an eligibility field F and the two independent points P,U. For sufficiently large q use the full odd affine image from the finite-index joint adelic hypothesis. Write Theta_uv for a nonzero projective direction of the rank-two affine character, with degree n=q^2-1. It is the augmentation character of the transitive division-torsor permutation representation. It is irreducible by the translation-character argument in the conductor note and monomial: the action on the one-dimensional translation weight spaces is transitive, so the character is induced from a nontrivial one-dimensional character of its stabilizer. Thus its Artin L-function is an entire Hecke L-function of a finite extension (Artin induction for a monomial representation and Hecke holomorphy). It is self-dual since the permutation augmentation character is real-valued. We assume GRH for these L-functions (also implied by GRH for the torsor orbit zetas using the zeta quotient identity). Use the archived intrinsic conductor bound log A_chi=O_F(n log q), including the fixed base discriminant factor.

Choose w real, nonnegative, smooth and compactly supported in (1/2,3), with w>=1 on [1,2]. Set M(s)=integral w(t)t^(s-1)dt. Thus M(s) is entire, rapidly decreasing vertically on each fixed strip, and nonnegative for real s. Define Psi_chi(X)=sum_{prime ideals p,k>=1} tr(Frob_p^k|V_chi^{I_p}) log Np w((Np)^k/X); include all local factors with inertia invariants.

## Certificate 1: uniform one-sided formula

For X>2, Mellin inversion on Re(s)=2 gives Psi_chi(X)=(1/2pi i) integral (-L'/L)(s) X^s M(s) ds. Move the line to Re(s)=-1/2. All nontrivial zeros lie on Re(s)=1/2 by GRH. The only possible trivial zero crossed is at s=0, with multiplicity m0>=0. There are no poles of the nontrivial monomial L-function. The contour shift follows by standard finite-order log-derivative bounds along a sequence of horizontal contours avoiding zeros and rapid decay of M; first perform it for each fixed representation, so no uniform zero-spacing assumption is needed.

The completed functional equation uses gamma_R(s)^a gamma_R(s+1)^b, where a+b=[F:Q]n, with a,b nonnegative. On the left line Re(s)=-1/2 these gamma logarithmic derivatives and their reflected counterparts are O(log(2+|Im(s)|)) per factor. The reflected Euler-product logarithmic derivative on Re(s)=3/2 is O_F(n), since local eigenvalues have absolute value at most one. Differentiating the functional equation consequently gives, uniformly on the entire left line, |L'/L| <= C_F(log A_chi+n log(2+|Im(s)|)). Hence
Psi_chi(X) = -sqrt(X) Z_chi(log X) - m0 M(0) + O_{F,w}(X^(-1/2)(log A_chi+n)),
where Z_chi(t)=sum_gamma exp(it gamma) M(1/2+i gamma), counting multiplicity. The sum is absolutely convergent by rapid vertical decay and the zero-counting bound. It is real by self-duality and reality of w.

Since m0 M(0)>=0, drop that term for the upper bound. After the projective weights q^(-2), sum over q+1 directions and primes q~Y. The total left-line error is O_{F,w}(X^(-1/2) Y^2) (using prime count O(Y/log Y) and log A=O(q^2 log q)). In the critical range Y<=sqrt(X) log^A(X), this is O(sqrt(X) log^(2A)(X)), harmless. No need to make any assertion about uniform constants in the sharp-cutoff PCC theorem.

Equivalently, one may move to lines Re(s)=-R-1/2 with R integer tending to infinity for each fixed chi and X>2. The reflected Euler product remains bounded, gamma logarithmic derivatives are O(log(2+R+|t|)) by reflection away from the poles, and integration by parts in log t bounds the Mellin integral by a polynomial in R times (X/2)^(-R-1/2). Thus the exact formula has the additional sum -sum_{j>=0} m_j X^(-j) M(-j), all terms nonpositive. The single left-line argument above suffices and avoids requiring the infinite shift.

## Certificate 2: central and very low zeros are favorable

Pair ordinates gamma and -gamma, retaining multiplicity. Their contribution to Z_chi(log X) is
2 integral w(t)t^(-1/2) cos(gamma log(Xt)) dt.
If |gamma| <= pi/(2 log(3X)) and X>2, then 0<log(Xt)<log(3X) on the support of w; the cosine is nonnegative. A central zero contributes M(1/2)>=0. Consequently all these low zeros may be omitted in a lower bound for Z_chi. This does NOT bound the contributions of the other zeros, or prove any variance estimate. The central zeros cannot obstruct the one-sided upper sieve in this formula.

## Certificate 3: sufficient one-sided aggregate hypothesis

Let Z_Y^*(X) be the real sum over primes q in (Y,2Y], nonzero projective directions [u:v], and ordinates |gamma|>pi/(2 log(3X)) of q^(-2) exp(i gamma log X) M(1/2+i gamma). A sufficient hypothesis is
Z_Y^*(X) >= -C Y^(1-delta) log^C(X), delta in (0,1),
uniformly over the near-critical modulus range and fixed eligibility fields. This is strictly a one-sided requirement; no individual character bounds, upper bound on Z_Y^*, or cancellation of central zeros are required. No deduction of this hypothesis from a published pair-correlation conjecture has been established.

The exact majorant F_q=Theta_00/[q^2(q-1)]+q^(-2) sum_projective Theta_uv is nonnegative on the finite Galois group; its ramified prime-power value is the average over the appropriate inertia coset by the projector onto inertia invariants, also nonnegative. Its Haar mean is 1/[q^2(q-1)]. The zero direction is the nonzero-torsion permutation character of degree q^2-1. Ordinary GRH for its orbit zeta, with the archived conductor bound, gives normalized aggregate main term O(X/Y^2) and error O(sqrt(X) polylog(X)). Apply Certificate 1 to the projective terms and Certificate 2 to discard the low zeros. Positivity and w>=1 on [1,2] allow discarding all ramified terms, higher prime powers and higher residue-degree primes without introducing a prime-power removal error. The sum over unramified degree-one primes in (X,2X] and q~Y is at most
O((X/Y^2 + sqrt(X) Y^(1-delta) polylog(X) + sqrt(X) polylog(X) + X^(-1/2)Y^2)/log X).
All constants depend only on the fixed inputs and w, and on the assumed uniform zero bound.

For active primes with sqrt(X)/log^A(X)<=d_p<=sqrt(X)log^A(X), the rough quotient order is O(sqrt(X)log^A(X)). The residual cq,cqr cases have a rough prime q>X^(1/4-epsilon) (epsilon<1/12). Sum over dyadic Y covering that range, multiply by log^(2A)(X)/X and use a finite union over eligibility fields. Main term O(X^(-1/2+2epsilon) polylog X), zero-bound term O(X^(-delta/2) polylog X), other errors O(X^(-1/2) polylog X). These are summable on dyadic X. Thus the stated one-sided hypothesis suffices for the near-critical rough contribution. No deep-order assertion.

## Status

The uniform smoothed remainder estimate and sign of the low-zero terms are analytic proof certificates, not numerical claims. The remaining one-sided aggregate zero hypothesis is open; GRH, Haar orthogonality and the formal diagonal variance do not imply it. No PR83 modification. Human review pending.
