# Odd unweighted window X^(1/4) < l < X^(2/3): honest attempt (2026-11-28)

AI-authored, no human review. CORRECTION (after rebasing onto owner commit 3e6253f, `notes/KUMMER_ODD_SUPPORT_AVERAGE_CHEBOTAREV_2026-11-28.md`): for the UNWEIGHTED support, 1[l | I_p] <= C_l/(l-1) and the Hecke error l^2 sqrt X / (l-1), summed over l <= Y, gives Y^2 X^(-1/2) normalised, so the unweighted cutoff is X^(1/4-eps), not X^(1/6) (1/6 is the weighted L1 cutoff). The open window is therefore X^(1/4) < l < X^(2/3); every 'X^(1/6)' below that refers to the unweighted support should be read as X^(1/4). The owner's note also contains the Case N integer count and the unique-annihilator criterion for Case C. Status: PARTIAL. One sub-case is reduced to a standard GRH hypothesis; the other sub-case is NOT proved and an obstruction is stated. (Supp) is not proved here.

## Target
(Supp) lim_(L->inf) limsup_X (1/pi_F(X)) #{p <= X : some prime l > L divides I_p} = 0, with I_p = |J(F_p)/<P>|. Known: l <= X^(1/4-eps) (Hecke GRH via C_l/(l-1), owner commit 3e6253f; 1/6 was my weighted-L1 figure misapplied); l > X^(2/3) (height count #{p : ord_p P <= D} << D^3/log X with D <= 2X/l).

## Step 0: exact case split (elementary)
For l odd, l | I_p iff the l-Sylow S_l of J(F_p) is nontrivial and <P>_l != S_l. Since <P> is cyclic:
* Case N: S_l not cyclic, i.e. J[l] in J(F_p) (S_l has rank 2); then l | I_p automatically.
* Case C: S_l cyclic nontrivial and P in l J(F_p); then l | N_p and ord_p(P) | N_p / l.

## Case N (proved under GRH for zeta_(F(J[l])), unconditional for l >> X^(1/4) sqrt(log X); the owner's note 3e6253f has the same integer count, and for l <= X^(1/4-eps) Case N is already inside the Hecke bound)
J[l] in J(F_p) implies p = 1 (l) (Weil pairing) and l^2 | N_p, N_p = l^2 t with |p + 1 - l^2 t| <= 2 sqrt p. 
* Large l: for each (l, t) the prime p lies in an interval of length <= 4 sqrt X and in one class mod l, so at most 4 sqrt X / l + 1 <= 8 sqrt X / l candidates when l <= 4 sqrt X; t <= 2X/l^2. Total over l > Y: << X^(3/2) Y^(-2), which is o(X/log X) once Y >> X^(1/4) sqrt(log X). No primality, no GRH. (Finite sanity check of the integer count: `code/verify/pr92_noncyclic_sylow_count_check.py`, PASS; it checks only the necessary condition p = 1 (l), l^2 | N_p against the bound.)
* Middle l <= X^(1/4): the set is the Frobenius class {1} in F(J[l])/F, |G| <= [F:Q]-bounded multiple of |GL_2(F_l)| ~ l^4. Under GRH for the Dedekind zeta of F(J[l]) the Lagarias-Odlyzko/Serre estimate (form as used by Murty-Murty-Saradha for cyclicity; I cite the shape from memory, constants not rechecked) gives count <= Li(X)/|G| + O(sqrt X log(l X)); summed over l <= X^(1/4) the error is << X^(3/4) log X and the main terms sum to << Li(X) L^(-4) after l > L.
Conclusion: Case N of (Supp) holds under GRH for these Dedekind zeta functions (no Artin, no Hecke).

## Case C (NOT proved): the obstruction
Need #{p <= X : l | N_p, P in l J(F_p)} summed over l in (X^(1/4), X^(2/3)) to be o(pi(X)); heuristic density 1/(l phi(l)), tail ~1/L.
1. Chebotarev in the Kummer field K_l = F(J[l], l^(-1)P), degree ~ l^6. Dedekind zeta GRH: error ~ l^4 sqrt X (range l <= X^(1/8), Akbary Prop 5.3; X^(1/4) with AHC in his normalisation of the error m^2 ...); Hecke monomial route (Addendum 27) applied to C_l/(l-1): l^2 sqrt X, unweighted range X^(1/4-eps) (3e6253f; X^(1/6) only for the weighted L1 mean). Both are bounded by the l^2 = dim of every constituent (Clifford, Addendum 27 section 4a); this is a method limit, not a gap in bookkeeping.
2. Heights: ord_p(P) | N_p / l <= 2X/l, count << (X/l)^3 / log X, nontrivial only for l > X^(2/3). Sufficient for the window: #{p <= X : ord_p(P) <= 2 X^(3/4)} = o(pi(X)) (index i_p <= X^(1/4) for almost all p); heuristic density of the exceptional set is X^(-1/4). No published theorem found: Akbary's Prop 5.4 (unconditional, #{p : |Gamma-bar| < z} = O(z^(1+2/r)/log z)) is for the reduced rank-r subgroup, and in rank 1 it is the same D^3 bound; his Theorem 1.2 (|Gamma-bar| >= p/f(p) for almost all p) needs rank r > 18 (r > 10 with AHC) and GRH, so it does not apply to <P> (rank 1) nor to M (rank 7, and M controls J/Gamma-bar, not I_p).
3. Missing congruence. Multiplicative case (Hooley, Erdos-Murty): l | index forces l | p - 1, so Brun-Titchmarsh gives X/(l log) for the middle range and Kummer degree is only l^2. Elliptic case: l | i_p forces only l | N_p, and N_p ranges over a Hasse window of length ~ sqrt X, so the count of p with l | N_p alone is ~ X/(l log X) (sum diverges like log log) and the Kummer condition is what supplies the extra 1/l; no unconditional equidistribution for it exists in this range. A Bombieri-Vinogradov-type average over l would need zero-density estimates for Hecke L-functions of fields of degree ~ l^2 uniform in l; none is known.
4. Frobenius large sieves bound avoidance sets, not unions of bad classes over l, so they do not apply as stated.

## Side finding (finite check only; no bearing on the window)
Theorem A of Addendum 27 holds verbatim for a reduction subgroup <P_1..P_r> (weight |Q/mQ| 1[U in mQ] equals (1/m^r) #{(k, V): (g-1)V = b + sum k_i a_i} equals the character sum over z with (g-1)^T z = 0, z.a_i = 0): `code/verify/pr92_rank_r_kummer_identity_check.py`, PASS (m = 3,4,5; r = 2,3). Not used anywhere.

## What would close it
(i) GRH-conditional Chebotarev for K_l with error exponent < the l^(-2) density cost, i.e. a monomial large sieve beating dim = l^2; or (ii) an unconditional or GRH bound #{p <= X : ord_p(P) <= X^(5/6)} = o(pi(X)); or (iii) an elliptic Erdos-Murty argument using a congruence that forces l | i_p into a thin set of primes. I found none.
