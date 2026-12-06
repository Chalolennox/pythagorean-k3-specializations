# Common arithmetic-geometric parent: support rank versus Frobenius determinant (2026-12-06)

AI-authored elementary reformulation, independent review pending. Owner requested a higher abstraction from which to investigate the global root-number mechanism, separately from local decay and synchronization. Follows JACOBI_LOCAL_GLOBAL_SEPARATION_2026-12-06.md and JOINT_BRIDGE_IDEAL_RECIPROCAL_MECHANISM_2026-12-05.md. Original nP branch only. No new parity distribution theorem or rank-two specialization result.

Let K=Q(theta), D(theta)=0, gamma=2theta(1-theta^2), M=K(sqrt(gamma)). This is a nontrivial quadratic extension: at the two real embeddings theta=+/-sqrt(s_+), gamma has opposite signs. Let X=Spec O_K[1/138] and Y=Spec O_M[1/138] (138=2*3*23). The morphism Y->X is finite etale quadratic: gamma is a unit away from 2,3 by the norms of theta and 1+/-theta, and 2 is inverted. For alpha_n=u_n-v_n theta let Z_n be the reduced closed subscheme of X cut out by alpha_n and let Z'_n=Y times_X Z_n. The degree-one support and unique prime over each good rational prime dividing F_n were established in the cubic norm note. At any such prime q the fibre has two closed points when chi_q=(gamma/q)=+1, one closed point otherwise. The prime 23 is ineligible on the orbit's hit classes, and 2,3 do not divide F_n. Thus the established root-number formula gives the exact identity
    W_n=(-1)^(#|Z'_n|-#|Z_n|).
Here #|Z| counts closed points, not geometric points or points over a common finite field. Both sides depend on reduced support, not multiplicity.

## A common sheaf, different invariants

Use the sign local system L over F_3 on X attached to the quadratic cover (3 is inverted, and +/-1 remain distinct in F_3). At q its Frobenius scalar is chi_q. H^0_et(Z_n,L) is the direct sum of the invariant stalk subspaces at the closed points: dimension 1 at a split prime, 0 at an inert prime. Therefore
    W_n=(-1)^dim_F3 H^0_et(Z_n,L).
Equivalently the pushforward of the constant sheaf under the double cover decomposes as constant plus sign sheaf, and the difference of H^0 dimensions counts the split support. Etale topology is insensitive to nilpotent thickenings, naturally consistent with distinct prime counting. The Jacobi character instead takes the product of local Frobenius determinants with the divisor multiplicities v_q(alpha_n). The p=23 factor is to be included separately for the full Jacobi law (equals (-1)^v23(F_n) on the hit classes). The same quadratic character underlies both, but invariants of reduced support and multiplicity-weighted determinant are genuinely different operations. Local accessibility and fibre balance are a third operation, involving the larger simultaneous division fields. This is a precise common framework, not a claimed categorical derivation of the previous all-level balance theorem from a single rank-one sheaf.

## Concrete S-unit rank reformulation

Let T_n be the finite set of closed points of Z_n, and T'_n the primes above them in M. Write U_{K,T}=O_{K,T}^* and similarly for M. By Dirichlet's S-unit theorem, rank U_{K,T}=rank O_K^*+|T|. Hence
    (rank U_{M,T'_n}-rank U_{K,T_n}) - (rank O_M^*-rank O_K^*) = |T'_n|-|T_n| = #split(T_n).
The norm U_{M,T'_n}->U_{K,T_n} has image of full rank because every base unit u has norm u^2 upon embedding in M. Thus defining R_n^unit=ker Norm on these S-units and R_empty^unit analogously on ordinary units,
    W_n=(-1)^(rank R_n^unit-rank R_empty^unit).
Here R_n^unit is notation distinct from the earlier reciprocity sign R_n. K has signature (2,2), M signature (2,5) (one real place splits, one becomes complex, and each of two complex places has two extensions). Ordinary unit ranks are 3 and 6, so rank R_empty^unit=3. In this specific case W_n=(-1)^(rank R_n^unit-3). These are exact rank formulas, not a proof that the rank can be computed without factoring F_n.

## Why this is a new research branch but not a solution

Arithmetic schemes, finite etale covers, divisors and their cohomological invariants give a common framework above the quadratic characters. A candidate third branch is reduced-support cohomology/relative S-unit rank. The next meaningful question is whether the shared norm witnesses or elliptic addition law constrain the parity of this relative rank without first enumerating the primes in T_n. Merely applying the S-unit theorem or counting H^0 reproduces the original split-prime count; no new evaluation, finite period, or independence claim. A localization sequence or relative unit lattice may organize an investigation of additional identities, but no such identity is proved here. No claim of novelty in general number theory.

Standard background: Stacks Project, Kummer theory https://stacks.math.columbia.edu/tag/03PK; Dirichlet S-unit theorem and valuation lattice, https://openmaths.org/courses/NT-ANT/dirichlets-unit-theorem.html. No numerical work needed. Canonical paper, main and PR83 unchanged.
