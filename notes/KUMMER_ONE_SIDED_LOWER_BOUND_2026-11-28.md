# One-sided weighted lower bound without the extreme tail (2026-11-28)

AI-authored, no human review. Status: proof given modulo the listed dependencies. No GRH, no extreme-tail input. This is the "R1" route of Addendum 28, written as a standalone statement. It is a LOWER bound only; no upper bound and no limit is claimed.

## Setting
F eligible field, p a degree-one prime of F not dividing 2 and the fixed bad primes, Q_p = J(F_p)/<P>, I_p = |Q_p|, W_p = I_p 1[U = 0 in Q_p], W_p = prod_l W_l over primes l (l-primary parts; W_l >= 1 whenever positive). For a finite set S of primes containing 2 write W^S = prod_(l in S) W_l. pi_F(X) counts degree-one primes of F of norm <= X. "Haar" is the mean over the Galois image on the Kummer data (Addenda 22-29 for l = 2, Addendum 26 and the direct L1 note for odd l).

## Theorem
Let S be a finite set of primes with 2 in S, and g >= 0 a bounded class function of finite level on primes not in S (e.g. a product of truncated odd local weights). Then
liminf_(X->infty) (1/pi_F(X)) sum_(Np <= X) W^S(p) g(p) >= E_Haar[ W^S g ].
In particular (S = {2}, g = 1) the liminf of the 2-primary weighted mean is at least E_Haar[W_2] = C_2 = 1.

## Proof
Let n >= 0 and put W_2^(n) = W_2 1[exp Q_2 <= 2^n].
1. If exp Q_2 <= 2^n then 2^n Q_2 = 0, so B_(2^n) = |Q_2| 1[U_2 = 0] = W_2. Also exp Q_2 > 2^n iff there is a character of Q of exact order 2^(n+1), iff c_(2^(n+1)) = n_(n+1) - n_n > 0 with n_k = |Q/2^k Q|. Hence W_2^(n) = B_(2^n) 1[n_(n+1) = n_n]: a bounded (<= 2^(2n)) non-negative class function of level 2^(n+1) (Theorem A of Addendum 27: B_m is a permutation-character quotient on a finite Galois extension of F). Exact finite check: `code/verify/pr92_one_sided_truncation_check.py` (PASS), including monotonicity in n.
2. W_2^(n) <= W_2 pointwise, and W^S = W_2 W^(S minus 2) >= W_2^(n) W^(S minus 2) with all factors >= 0 and the truncated odd factors bounded and of finite level (for the odd factors of S use the same truncation at level l^(n+1)). So the arithmetic sum is at least the sum of a bounded non-negative finite-level class function h_n.
3. Chebotarev (unconditional, fixed finite Galois extension of F): (1/pi_F(X)) sum h_n(Frob_p) -> E_Haar[h_n] as X -> infty.
4. h_n increases pointwise to W^S g as n -> infty (finite check above for the 2-part; same for odd l), so E_Haar[h_n] increases to E_Haar[W^S g] by monotone convergence. Take n -> infty after liminf_X. QED.

## Corollary (positive lower density, unconditional)
With h_n as above and E_Haar[h_n] >= 1/2 for n large (C_2 = 1 and conditional odd independence, so E_Haar[W_2 g] = 1 for g a product of odd local weights), Cauchy-Schwarz on the finite-level function h_n gives
liminf_X #{Np <= X : W^S(p) g(p) > 0} / pi_F(X) >= (E h_n)^2 / E[h_n^2] > 0.
Here the support {W^S g > 0} contains {U = 0 in Q_l for all l in S} intersect {g > 0}. For S = {2} this is a positive lower density of primes at which U lies in <P> modulo the 2-primary parts, from fixed-level Chebotarev alone.

## What the full product over all primes needs
W = W^S prod_(l not in S) W_l >= W^S 1[U = 0 in Q_l for all l not in S]. Dropping the primes outside S therefore costs the set Bad_S = {p : exists l not in S, U not 0 in Q_l} contained in {p : some l not in S divides I_p}. With sup of h_n bounded by K(n, g), the full lower bound follows from
(Supp) lim_(L->infty) limsup_X (1/pi_F(X)) #{p <= X : some prime l > L divides I_p} = 0,
an UNWEIGHTED support estimate. Known ranges: l <= X^(1/4-eps) (Hecke GRH applied to C_l/(l-1), owner commit 3e6253f; my earlier 1/6 was the weighted L1 cutoff) and l > X^(2/3) (heights: ord_p(P) <= 2X/l, count << (X/l)^3/log X). The window X^(1/4) < l < X^(2/3) is open. (Supp) is much weaker than uniform integrability but it is not proved here.

## Dependencies
(D1) exact 2-adic Kummer lattice and stabilisation at level 512/1024 (Addenda 22-24, 29). (D2) eligibility-field uniformity giving C_2 = 1 (Addendum 25). (D3) odd adelic image, supported SL_2 and full translations at composite odd level (Addendum 26, direct L1 note). (D4) Chebotarev for finite Galois extensions of F (unconditional). Not used: GRH, uniform conductors, any extreme-tail or large-prime estimate (except (Supp) for the full product).

## Not claimed
No upper bound, hence no value of lim; no statement about the extreme two-primary tail, Problem H, or C_prime = C_Haar = 1 (which would need the matching limsup).

## Refinement (Addendum 33)
Bad_S may be replaced by {p : some prime l not in S divides j_p}, j_p = ord(U in Q_p), since W_l = 0 exactly when l | j_p and W_l >= 1 otherwise. (Supp) can then be weakened to (Supp_U) with j_p in place of I_p; j_p divides the exponent of Q_p and I_p, so all known ranges still apply and the window X^(1/4) < l < X^(2/3) is unchanged.
