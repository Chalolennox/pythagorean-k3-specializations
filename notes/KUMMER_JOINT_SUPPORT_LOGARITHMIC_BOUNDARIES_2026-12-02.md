# Joint support: explicit logarithmic boundary refinement

Proof given, human review pending. Complements KUMMER_JOINT_INDEX_MOMENTS_2026-12-01.md, KUMMER_JOINT_CONDUCTOR_PROJECTIVE_2026-12-01.md, KUMMER_COMPOSITE_INDEX_SIEVE_2026-12-02.md and KUMMER_ONE_SIDED_SMOOTH_EXPLICIT_FORMULA_2026-12-02.md. No new analytic assumption beyond the existing finite-index joint affine adelic hypothesis and orbit-field Dedekind zeta GRH; no full joint-support tightness, S2, (L), (PG), (M), or Problem H theorem. No power-exponent improvement is claimed.

## 1. Uniform smoothed orbit-zeta estimate

Fix an eligibility field F and independent points P,U over it. For sufficiently large odd primes q the local linear and translation images are full, under the finite-index adelic hypothesis (an open subgroup of the full adelic product contains all sufficiently large local factors). Define R_p=|J(k_p)/<Pbar,Ubar>| at a good prime of F, and let C_q count nonzero fixed covectors annihilating both affine translations. Then F_q=C_q/(q-1)>=1[q|R_p] at primes of residue characteristic different from q. The exact projective decomposition is
F_q=Theta_00/[q^2(q-1)]+q^(-2) sum_{[u:v] in P^1(F_q)} Theta_uv,
where Theta_00 is the permutation character on nonzero q-torsion (degree q^2-1), and each Theta_uv for a nonzero direction is a torsor permutation character minus the trivial character (degree q^2-1). Their means are 1 and 0 respectively. In particular E F_q=1/[q^2(q-1)].

Choose once and for all a real nonnegative smooth w supported in (1/2,3), with w>=1 on [1,2]. For a number field K let Psi_K(X)=sum_{prime ideals P,k>=1} log NP w((NP)^k/X), and M_w the Mellin transform. Under Dedekind GRH the uniform fixed-weight smoothed explicit formula gives
Psi_K(X)=X M_w(1)+O_w(sqrt(X)(log |d_K|+[K:Q])).
For completeness, Mellin inversion of -zeta'_K/zeta_K, initially on Re s=2, shifted to Re s=-1/2, yields the pole at 1, nontrivial zeros on Re s=1/2, possible zero at 0, and the left-line remainder. The standard unit-interval zero-count upper bound is O(log |d_K|+[K:Q] log(2+|t|)) with absolute constants, obtainable from the completed zeta logarithmic derivative on Re s=2 and the Euler product there. Rapid decay of M_w bounds the total absolute zero contribution by O_w(sqrt X(log |d_K|+[K:Q])). The zero at 0 has order at most [K:Q]; on the left line the functional equation and the Euler product at Re(1-s)=3/2 bound the log derivative by O(log |d_K|+[K:Q]log(2+|t|)), giving a smaller remainder. Contour shifts can be performed field by field; uniformity of the resulting bound comes from the displayed estimates, not uniform zero spacing. Thus there are no log X losses from truncation.

For any of our torsor or nonzero-torsion orbit fields K/F, [K:Q]=O_F(q^2) and log |d_K|=O_F(q^2 log q), by the archived conductor note (unramified outside q and a fixed bad set and the local different bound). Via the permutation-character identity the weighted base prime-power sum equals Psi_K, including ramified local factors with inertia invariants. For Theta_uv subtract Psi_F; the main terms cancel. Hence the weighted sum for each nonzero projective direction is O_F,w(sqrt X q^2 log q); that for Theta_00 is X M_w(1)+O_F,w(sqrt X q^2 log q). This proof requires GRH only for the orbit zetas, not additional Artin holomorphy.

Combining the exact decomposition, the full weighted prime-power sum for F_q is
X M_w(1)/[q^2(q-1)]+O_F,w(sqrt X q log q).
The prime-power weights are nonnegative: at ramified primes the character trace on inertia invariants is the average of F_q over the relevant inertia coset. Thus discarding higher prime powers, higher-degree base primes and ramified primes preserves an upper bound. No separate prime-power removal error is needed. For degree-one base primes of norm p in (X,2X], w>=1 and log p>=log X, so
#{degree-one primes p~X: q|R_p} <<_F X/(q^3 log X)+sqrt X q log q/log X.
Here q<X, so the residue-characteristic restriction is automatic. Constants are independent of q and X.

## 2. Explicit joint-support window

Sum the preceding estimate over primes L<q<=Y<X with L beyond the fixed local exceptional primes. Chebyshev and partial summation give sum_{q>L} q^-3 <<1/(L^2 log L) and sum_{q<=Y} q log q <<Y^2. Thus
#{degree-one p~X: exists L<q<=Y, q|R_p} <<_F X/(L^2 log L log X)+sqrt X Y^2/log X.
Finite union over eligibility fields gives the corresponding rational-prime upper bound for the actual candidates, by the same lifting to degree-one primes as in the composite note.

Normalize by the number of rational primes in (X,2X], comparable to X/log X. For any fixed delta>0, take Y=X^(1/4)/(log X)^delta. Then the normalized contribution is O_F(1/(L^2 log L)+(log X)^(-2delta)). In particular its limit superior as X tends to infinity and then L tends to infinity is zero. This moves the conditional lower cutoff from a stated fixed power margin to any fixed positive logarithmic margin; equivalently any Y=o(X^1/4) is allowed (subject to L<Y). It does not reach or cross X^1/4 itself.

At the other end use independent P,U and the rank-two relation-lattice height argument, valid with D=|<Pbar,Ubar>| whether or not U is accessible. For q|R_p and q>=Y, D<=N_p/Y<<X/Y. The height count is #{degree-one p~X: D<=T}<<T^2/log X, hence
#{p~X: exists q>=Y, q|R_p} << X^2/(Y^2 log X).
Taking Y=sqrt X (log X)^delta gives normalized O((log X)^(-2delta)); equivalently Y/sqrt X tending to infinity suffices. This uses no GRH but does rely on characteristic-zero independence, as in the archived certificate. The upper logarithmic refinement is a direct consequence of the old height bound, not a new height theorem.

Together the general residual joint-support window, on dyadic p~X and with any fixed delta>0, can be stated as
X^(1/4)/(log X)^delta < q < sqrt X (log X)^delta.
The lower-tail assertion uses the iterated limit L->infinity after X->infinity; this does not mean the small fixed q events have density zero. The same support conclusion over p<=X follows by discarding p<=X/C using PNT and then summing finitely many dyadic bands (or by geometric summation), adjusting fixed constants/logarithmic margins. No fixed positive power has been gained at either endpoint. Density-zero bounds are not inverse-square summability bounds.

## 3. Weighted consequence near the critical order

For active primes with d_p>=sqrt X/(log X)^A, fixed A>=0, R_p=N_p/d_p. Choose L=(log X)^B and Y=X^(1/4)/(log X)^D with fixed B>A, D>A (both positive). Multiplying the counting estimate of section 2 by (log X)^(2A)/X bounds the dyadic inverse-square mass of the subclass with some prime divisor q in (L,Y] by
O((log X)^(2A-2B-1)/log log X + (log X)^(2A-2D-1)).
Both terms are summable over X=2^j for the strict inequalities B>A and D>A. This improves the unspecified-logarithm margin in the prior prime-level near-critical sieve. It is a prime-divisor result, not a composite-modulus result.

For example, in the archived residual R_p=cqr with q<=r and c polylogarithmic, q,r>X^(1/4-epsilon), the lower bound q>X^(1/4)/(log X)^(A+eta) may be imposed outside a summable subclass, for any fixed eta>0, by taking D=A+eta. Hasse then gives r<<X^(1/4)(log X)^(2A+eta) and c<< (log X)^(3A+2eta), using d_p>=sqrt X/log^A X and R_p=cqr. This includes repeated primes. It does not control the remaining q,r in that narrow band or the single-rough-prime cq case.

## Scope

The new improvement is removal of unnecessary log X losses in the prime-level GRH sieve, with an explicit logarithmic margin for both support and a weighted near-critical subclass. The power window (1/4,1/2) remains open. No uniform arithmetic cancellation of the projective zero sums has been established. This is an analytic proof certificate; no numerical experiment required or claimed. No PR83 change. Independent human review pending.
