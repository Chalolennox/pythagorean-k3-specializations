# Relative support, Frobenius large sieve and division-point zeta functions

Proof given, human review pending. Complements KUMMER_ORDER_HEIGHT_BARRIERS_2026-11-29.md, KUMMER_ODD_SUPPORT_AVERAGE_CHEBOTAREV_2026-11-28.md and KUMMER_UNIVERSAL_MAJORANT_BARRIER_2026-11-29.md. No improved arithmetic cutoff claimed.

## Relative relation lattice
For good degree-one primes of the eligibility field F, let d=ord(P), D=|<P,U>|, j=D/d, I=#J(F_p)/d. The relation lattice of (P,U) has Hermite basis (d,0),(r,j), 0<=r<d. Thus q|j iff every relation has second coordinate divisible by q. A rectangular box of side lengths M,N has at least min(M,d)min(N,j) distinct reductions, with equality when N<=j. If N<q|j, every collision in the box is a relation in P alone. For N>=q the sum of quadratic heights over nonzero second coordinates divisible by q is O(MN(M²+N²)/q) for M>=1. This does not establish a saving in the union over q, nor cover zero second coordinates. If q does not divide d, q|j iff q|ord(U); merely excluding primes dividing B_d(U) is too weak.

## Divisor switching and trace information
q|j implies q|I, #J(F_p)=mq=p+1-a_p and d|m, hence p divides the denominator of x(mP). For p~X,q~Y, m=O(X/Y). For q>4 sqrt(p), at most one trace in the Hasse interval satisfies a_p=p+1 mod q. Ordinary Sato–Tate or symmetric-power L-functions do not provide trace distribution conditioned on denominator primes; multiplying unconditional trace probabilities by height bounds is invalid. Mixed symmetric-power/Artin estimates would require separate uniform analytic justification. No improved cutoff.

## Average error and large-sieve targets
Use F_q=C_q/(q-1), mu_q=1/[q(q-1)], Var(F_q)=mu_q in unrestricted affine Haar. Let E_q(X)=sum_{Np<=X} F_q-mu_q pi_F(X). A hypothetical bound sum_{Y<q<=2Y}|E_q|² << X Y^(gamma+epsilon) gives normalized signed error tending to zero for Y=X^beta, beta<1/(1+gamma). To overlap the height cutoff 2/3 requires gamma<1/2. All estimates require uniformity and strict margins.

Set psi_q=(F_q-mu_q)/sqrt(mu_q). Product Haar gives orthonormality, not arithmetic orthogonality. Let Delta(X,Y) be the largest eigenvalue of the arithmetic Gram matrix sum_p psi_q(p) conjugate(psi_r(p)). Duality with the constant prime sequence gives sum |E_q|² << Delta pi_F(X)/Y² and |sum E_q|/pi_F(X) << sqrt(Delta/(Y log Y pi_F(X))). For Y a fixed power of X, Delta=o(XY) suffices on a single dyadic band; a uniform power saving suffices for summation. A hypothetical Delta << (X+Y^A)(XY)^epsilon gives cutoff beta<1/(A-1), requiring A<5/2 for overlap. The existing degree costs L(psi_q)=O(q²), L(psi_q psi_r)=O(q²r²) give only crude row-sum Delta << pi_F(X)+Y^5 sqrt(X) polylog(X) under the standing Hecke GRH estimates (including diagonal via the same cost bound). This recovers 1/8, worse than direct 1/4. No applicable stronger large-sieve theorem verified.

## Exact zeta identities
For full odd affine image over F, let K_q=F(Q), qQ=P, and M_q=F(T), T a nonzero q-torsion point (one point, not full splitting fields). Degrees q² and q²-1 respectively. The permutation representation on the q² division points decomposes as 1+Theta_{1,0}: Fourier transform on the translation torsor identifies the nonconstant functions with the induced covector character representation of degree q²-1. The permutation representation on nonzero torsion vectors has the same character Pi as that on nonzero covectors, since fixed-space dimensions agree for g and its inverse transpose. Artin formalism therefore gives
L(s,Theta_{1,0})=zeta_{K_q}(s)/zeta_F(s), L(s,Pi)=zeta_{M_q}(s).
These identities include ramified factors with the usual inertia invariants. The completed quotient has functional-equation sign +1, since both completed Dedekind zeta functions do. This does not prove central nonvanishing. Monomiality gives the Hecke interpretation already used in prior notes.

F_q=Pi/[q(q-1)]+Theta_{1,0}/q. For smooth compactly supported w, the principal zero contribution to the weighted prime-power sum is -sqrt(X) Z(X,Y), where under GRH
Z(X,Y)=sum_{Y<q<=2Y} q^(-1) sum_{rho=1/2+i gamma} X^(i gamma) Mellin(w)(rho).
The absolute degree bound is O(Y² polylog(XY)) with uniform conductor bounds. A hypothetical Z=O(Y^(3/4-delta)) would overlap the height cutoff, provided the permutation contribution, ramification and prime-power corrections are controlled separately. In particular the permutation term's degree cost is O(1) per q, so its termwise bound alone only reaches 1/2; cancellation in Theta alone is NOT sufficient. For the full weighted prime-power sum the combined centered zeta expression is
sum_q [ -zeta'_{M_q}/(q(q-1) zeta_{M_q}) - zeta'_{K_q}/(q zeta_{K_q}) + zeta'_F/(q zeta_F) ],
with the trivial main term removed. This is a logarithmic derivative identity, not a new estimate.

Heuristic square-root cancellation within each zero family gives Y^(1+epsilon) for Z; further independent cancellation across q gives Y^(1/2+epsilon). Neither is proved. GRH alone does not imply these estimates; zero-density away from the critical line is not the missing input under GRH. Central zeros contribute coherently, and correlations among zeros and prime powers require explicit treatment. No numerical zero calculations or verified transferable zero-correlation theorem.

## Next steps and status
Study discriminants, local Euler factors, and uniform analytic estimates for K_q and M_q jointly. Literature leads: Zywina's large sieve and Galois representations, Kowalski's principle of the large sieve, and elliptic primitive-point literature; no theorem from these is asserted to close the window. (Supp) in the intermediate window, extreme weighted tail, and C_prime=C_Haar=1 remain open. No Problem H conclusion. No computational replay required for the algebraic identities; no new experiment performed.
