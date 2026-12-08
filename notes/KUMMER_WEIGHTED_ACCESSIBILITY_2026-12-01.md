# Weighted accessibility control population (2026-12-01)

Owner Magma V2.30-1, seed 2498818888, CPU 98.850 s, wall 100.1 s, memory 32.09 MB. Source code/magma/problem_h_intermediate_order_exceptions.m (6879f99). ALL EXCEPTION CHECKS PASSED: exceptions=136. The supplied individual exception listing ends at p=9511171; the complete 136-row list is not claimed archived from this run. Independent C table and review: notes/KUMMER_ACTIVE_ORDER_CROSSCHECK_2026-12-01.md and PR83 comment 7320446129.

## Owner output (selected numerical transcription)

CONTROL: bin,eligible_primes,active_primes,eligible_coords,accessible_coords,uniform_expected_coords,observed_expected_ratio
1,3,0,4,0,4.2184894E-5,0.00000000
2,16,0,24,0,0.0031310286,0.00000000
3,204,0,272,0,0.32643018,0.00000000
4,7194,136,9337,136,130.24924,1.0441520
5,124164,43557,156229,50934,50967.459,0.99934353

MIN d/sqrt(p): p=547 ratio=2.1806026
MIN log(d)/log(p): p=3357457 rho=0.55891433
ALL EXCEPTION CHECKS PASSED: exceptions=136 CPU=98.850

Bins are d<p^(1/4), p^(1/4)<=d<p^(1/3), p^(1/3)<=d<sqrt(p), sqrt(p)<=d<p^(3/4), and d>=p^(3/4). All 136 intermediate exceptions have one accessible coordinate. The C review reports index min 10, median 56, max 756, all index prime factors below 100. Uniform-group expected accessible coordinates in the first three bins total 0.329603393494; zero observed is consistent with rarity (illustrative Poisson zero probability 0.7192, not a validated probability model). Even without independence, in a hypothetical model with these marginal probabilities, Markov gives probability of zero at least 1-0.329604. No arithmetic exclusion inferred. The expectation is conditional on treating eligible candidates as uniform in J(F_p), not a proved prime distribution.

## Fractional-moment reduction

Proof given, human review pending; conditional sufficient target, not an arithmetic moment theorem. Write N_p=#J(F_p), I_p=N_p/d_p, k_p accessible coordinates, n_p eligible coordinates. For an individual candidate in the established Haar model W=I*1_accessible, E(W^(1+s)|I)=I^s. Existing fractional moment note proves finite Haar E I^s for 0<s<1; first moment diverges. No transfer to arithmetic averages established.

Define M_s(X)=(log X)/X sum_{X<p<=2X} k_p I_p^(1+s). Since I_p<=N_p<<X and N_p asymp X, sum k_p/d_p² << X^(-s) M_s(X)/log X. Since |A_p|=2k_p and k_p<=6, D_m(X,2X)<=24 phi(m) sum k_p/d_p². Thus M_s(X)<<X^theta with theta<s suffices for polynomial fixed-frequency diagonal decay and summability. A bounded moment is more than sufficient.

Existing rank-two height bound gives count of active primes with I_p>=Y << min(X,X²/Y²)/log X. Integrating against (1+s)Y^s gives M_s(X)<<X^((1+s)/2) for 0<s<1, insufficient since (1+s)/2>s. No new unconditional saving.

Next experiment: s=1/8,1/4,1/2,3/4,7/8; compare sum k_p I_p^(1+s) against sum n_p I_p^s, normalized by all good primes in each decade. Existing eligible-prime C table may lack n_p, so check schema before using; otherwise rerun Magma. No new experiment executed. No full Fourier tail, Supp, extreme tail, C_prime equality or Problem H claim.
