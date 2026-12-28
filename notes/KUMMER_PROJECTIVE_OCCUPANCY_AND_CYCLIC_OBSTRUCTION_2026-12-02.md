# Projective occupancy and cyclic zero-functional obstruction

AI-authored consolidation, 2 December 2026. Human review pending. Owner Magma runs V2–V4, not independently rerun by assistant. No unconditional closure of the odd window, weighted tail, S2, or Problem H. This supplements the logarithmic projective moment note and response; the earlier PCC application must be read with KUMMER_PCC_UNIFORMITY_OBSTRUCTION (the growing-degree uniform PCC specialization is not justified). No PR83 changes.

## Exact prime-side decomposition

J: y^2=x^3-2x^2+2x, P=(1,1), T=(0,0), h=x^6-6x^5-15x^4+100x^3-189x^2+162x-54. Eligible U has h(x)=0 and 2(1-x)x(2-x) and y^2 nonzero squares. Both signs are counted. Fix q odd and p good, p != q. In the cyclic q-primary stratum, q|N_p, the quotient J(F_p)/qJ(F_p) has dimension one. The linear functional (u,v) -> uP+vU mod qJ is either zero (Z weight) or has unique projective kernel xi (S_xi weight). The projection [N_p/q] has kernel qJ in this stratum even when q^2 divides N_p. With S=sum S_xi and logarithmic weights, the projective character sums restricted to these incidences are E_xi=q S_xi-S+(q-1)Z. Exactly

sum E_xi^2 = q^2 sum (S_xi-S/(q+1))^2 + (q+1)((q-1)Z-S/(q+1))^2.

The absolute-character sum at each direction is A_xi=S+(q-1)Z+(q-2)S_xi, hence sum A_xi^2 << q S^2+q^2 sum S_xi^2+q^3 Z^2. This is for degree-one candidate incidences, not a complete fixed-field analytic moment. All coefficients are nonnegative in A. For a prime-local weight a_{p,xi}, define D2=sum_{p,xi} a_{p,xi}^2, D3 similarly directionwise. Ordered distinct-prime pair and triple sums are F2=sum_xi(S_xi^2-sum_p a_{p,xi}^2), F3=sum_xi(S_xi^3-3 S_xi sum_p a_{p,xi}^2+2 sum_p a_{p,xi}^3). At most 12 eligible points per p, so D2<=12 log(2X) S for exact unrounded log weights. Under S<<X/q and F2<<X^2/q^3, sum S_xi^2 << X^2/q^3+X log X/q. Normalized by X q log X this is O(1/log X+1/q^2) for q>=X^(1/4). This does NOT bound Z; a sufficient separate input is Z<<sqrt(X log X). Rank-two and higher-degree terms would also need separate treatment for the full analytic moment.

## Owner numerical evidence (selected transcription, not raw logs)

All runs use dyadic p in (X,2X], prime q>X^(1/4), q<=sqrt(2X), rounded integer weights round(1000 log p) converted back by dividing by 1000. These are aggregate rational-prime candidate-incidence statistics, not independent prime samples, and both signs of U are included. V2 checks cyclic dispersion, absolute majorant and joint majorant; V3 checks axis/collision decomposition and exact BSGS; V4 checks moment inequalities and distinct-prime factorial identities. No rank-two candidate incidence exercised. V2 owner Magma v2.30-1 wall 25.8s; V3 17.5s; V4 14.3s (V4 seed 1779524095).

V2 selected maxima: X, normalized signed moment, absolute moment, signed/incident-diagonal ratio, order multiplicity collision ratio:
1000, .02803460, .22226672, .86327479, 1.25185185
10000, .00523435, .08384938, 1.07284495, 1.31752178
100000, .00111592, .10849962, 1.03324695, 1.24142040
1000000, .0004769274, .04129447, 1.00417474, 1.21605736

V3 selected maxima: X, C/(X q log X), excess/(X q log X), Z^2/(X log X), mass qS/X, order weight qA_q/X:
10000, .02713028318, .00505188740, 0, 1.07841760, 1.21194980
100000, .02556853040, .00111269308, .00048680787, 1.22331592, 1.49081952
1000000, .01020675732, .00045481212, .00005589174, .972031584, 1.346643972
Generic-direction shares .87767843, .91567849, .95468144; distinct-prime pair shares .52255418, .71709839, .82667990. Same-prime offdiagonal shares .07075900, .01696530, .00590638. Exact collision normalization and excess maxima need not occur at same q. Large distinct-prime fraction is compatible with uniform occupancy and is not evidence of abnormal concentration.

V4 lower band X^(1/4)<q<=X^(1/3), maxima of K=q^2 max S_xi/X, V=q^3 sum S_xi^2/X^2, H=q^5 sum S_xi^3/X^3, fourth=q^7 sum S_xi^4/X^4, VF=q^3 F2/X^2, HF=q^5 F3/X^3:
| X | q count | K | V | H | fourth | VF | HF |
|---|---:|---:|---:|---:|---:|---:|---:|
| 10000 | 4 | 1.38577070 | .51674451 | .63219527 | .82202120 | .30236953 | .15686885 |
| 100000 | 7 | 1.25475848 | .42323375 | .34593084 | .31737119 | .35032491 | .20921999 |
| 1000000 | 14 | 1.20311001 | .37021422 | .29764126 | .26533274 | .29570405 | .16608788 |
At X=10^6 the corresponding three higher-band V maxima are .76336880, 11.55939844, 23.75038141. Sparse occupancy makes raw moment normalization inappropriate at the upper endpoint; factorial moments help but do not prove uniform bounds. V3/V4 screened prime counts 118,843,6605, candidate points 296,2144,16530, tested pairs 159,1208,9441, joint incidences 0,2,2, rank-two incidences 0,0,0. V4 exact BSGS checks 384,3006,23428. Finite evidence only.

## Averaged pair-collision target and its limitation

C(X,Q)=sum_{Q<q<=2Q} F2(q); expected upper scale X^2/(Q^2 log Q). Exchange sums over q and distinct primes p,r: necessary q|gcd(N_p,N_r), plus matching projective kernels. Put A_q=sum_{p~X,q|N_p} log p. Then F2<=144 A_q^2 and sum_{Q<q<=2Q} A_q<<X for Q>=X^(1/4)/2 since each N_p=O(X) has boundedly many such prime divisors. Even assuming uniform A_q<<X/q, summing individual squares gives only O(X^2/(Q log Q)), losing Q. The unconditional first-moment bound alone gives no directional saving. No proof of averaged collision estimate. Max occupancy sufficient condition under S<<X/q is max S_xi<<q^2 log X; small integer representatives of each projective direction exist by Minkowski but [N_p/q](uP+vU) has height O(X^2/q), not a useful bound. Higher moment cutoffs via maximum occupancy were only sufficient conditions, not new theorems; second moment directly suffices.

## Exact cancellation, noncyclic exclusion and residual problem

For the joint-index majorant F_q=Theta_00/[q^2(q-1)]+q^-2 sum_xi Theta_xi, in the cyclic stratum Theta_00=q-1. A nonzero functional has Theta=q-1 on one direction and -1 on q others, so F_q=0. A zero functional has all Theta=q-1, so F_q=1. Thus ordinary direction collisions cancel exactly in the signed first moment. It is unnecessary to prove their strong second-moment bound if direct support control is the goal.

The noncyclic support bound derived in chat is already covered (with stronger logarithmic margin) by KUMMER_JOINT_SUPPORT_VALUATION_ENDPOINT_SIEVE_2026-12-02: full rational q-torsion forces q^2|N_p and p=1 mod q. Hasse and short-interval Brun–Titchmarsh give O(X^(3/2)/(Q^2 log^2 X)) pairs in bands up to X^(3/8); above that use integer counting O(X^(3/2)/(Q^2 log X)). Summing for Q>=X^(1/4)/2 gives O(X/log^2 X). This is unweighted support, not the weighted projective moment. The smaller generated-subgroup Smith invariant saving O(T^2/(A log X)) for D<=T and a>=A is already in KUMMER_JOINT_SUPPORT_RELATION_CONTENT_SIEVE, and is not a new theorem. For accessible U in <P,T>, a<=2, hence it does not help our principal case. The isolated large factor and bounded-cofactor reductions are already archived. The restricted GCD and Sidon arguments did not yield new bounds; local sparsity among orbit coordinates does not bound the number of primitive denominator primes. A common-annihilator GCD with m=N_p/q is a necessary condition only. No new cutoff.

Research priority: cyclic P,U in qJ(F_p) with actual accessibility on either orbit branch, not generic directional collisions. Problem H already asks for infinitude of positive signs, not full distribution. Do not reopen multisections, previous base changes, denominator-height, GCD, angular/content lattice or same-cost character majorants absent a new mechanism. No implication from finite numerical stability to asymptotic support. See separate horizontal-cycle note for a new negative certificate.
