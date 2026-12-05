# Joint parity recovery and signed coverage difference (2026-12-05)

AI-authored; independent human review pending. Follow-up to PARITY_CUTOFF_30M_2026-12-05.md and PARITY_TENSION_JACOBI_CONTROL_2026-12-05.md. Original nP orbit only. No claim of Problem H, H^- (eventual negative root numbers), or new arithmetic prime-average theorem. Both computations reuse the completed 30m scan; no larger prime bound or large integer factorization.

## 1. Recovery identities

Let E_B(n) be the sign from distinct eligible prime divisors p<=B of the primitive sextic F_n; J_B(n) the sign from ineligible divisors p<=B counted with multiplicity. Write A_B(n)=E_B(n-1)E_B(n+1), V_B(n)=J_B(n-1)J_B(n+1). Let T_E,T_J be analogous gap-two forcing signs from omitted primes. By F.53/F.56 the full Jacobi state eps_n (+ for n=0,1,5 mod6 and - otherwise) has K_n=eps_(n-1)eps_(n+1) equal to + iff 3|n. Thus T_J=K_n V_B for n>=3. Define Z_B=A_B V_B, Q_B=K_n Z_B, L_B=T_E T_J. The full root forcing equals Q_B L_B pointwise. Under H^- necessarily L_B=Q_B for all sufficiently late n. Infinitely many disagreements imply H, not conversely.

With U_n(B)=product_{p>B,p|F_n} p^v_p(F_n) and c_n(B)=number of omitted eligible primes having positive even valuation, primewise exponents give
    L_B(n)=lambda(U_(n-1)(B) U_(n+1)(B))*(-1)^(c_(n-1)(B)+c_(n+1)(B)).
The correction is essential: eligible factors are counted distinctly, ineligible with multiplicity. No squarefree or coprimality assumption is necessary.

Over any common finite window, E[Q_B L_B]<=1-|E[Q_B]-E[L_B]|, by the triangle inequality for E|Q_B-L_B|. A persistent positive discrepancy on growing windows suffices to disprove H^-. Q_B is computable; L_B is not.

## 2. Joint recovery replay

Use complete sorted hit-class chunks of the previous scan, with dependencies jacobi_parity_control.py and modular_parity_dynamics.py:
    python code/verify/parity_recovery_bridge.py --bound 30000000 --marks 200000,1000000,5000000,10000000,20000000,30000000 $(ls parity_hits_*.tsv | sort -V)

Output: notes/data/parity_recovery_bridge_output.txt. States 1000..1000000 (999001); centres 1000..999999 (999000). No assertion that H^- starts by 1000.

B | mean A_B V_B | mean Q_B | required Pr(T_E=T_J) under H^- throughout window
---:|---:|---:|---:
200000 | .006166166 | -.000420420 | .499789790
1000000 | .002578579 | .000228228 | .500114114
5000000 | .001653654 | .001945946 | .500972973
10000000 | .001769770 | .001089089 | .500544545
20000000 | .001461461 | .001553554 | .500776777
30000000 | .001509510 | .001389389 | .500694695

Full mod3-stratified values archived. At 30m the sample covariance of A_B,V_B is -.000098038 (prior checkpoint log). Similar mean decay does not imply pointwise agreement. In particular the observed signs agree at about 50.0755% of centres; under H^- the omitted forcing signs must agree at about 50.0695% on that same window. Near-zero cross-correlation of the observed signals is compatible with H^- because each signal need only be synchronized with its own omitted tail. Neither H^- nor the finite data imply mutual synchronization of the two tails. A theorem showing a persistent difference between mean L_B and mean Q_B would suffice; for example a fixed positive excess of tail agreement over 1/2 along a growing diagonal where mean Q_B tends to zero. If omitted forcing signs were identical throughout the final window, full root forcing flips would have frequency .499305305. That is a conditional illustration, not a claim that the two tails agree.

Final residual state counts (required odd eligible tail bit under H^-, actual odd ineligible valuation tail bit inferred from reciprocity): 00=194159, 01=177155, 10=328001, 11=299686. Conditional on H^- holding throughout this window, there must be at least 328001+177155+2*299686=1104528 distinct prime-index incidences above 30m. At 299686 indices both disjoint populations must be nonempty. Incidences are not globally distinct primes. No omitted factors were identified.

## 3. Signed coverage difference

Let r_p=ord_p(P), e_p,j_p be accessible eligible and ineligible index-class counts (both signs of each point, no valuation weights). Set M_E(B)=sum e_p/r_p, M_J(B)=sum j_p/r_p, Delta(B)=M_J(B)-M_E(B).
    python code/verify/coverage_difference_analysis.py parity_cutoff_30m_archive.zip
Stdlib only. Output notes/data/coverage_difference_analysis_output.txt. Rechecks ZIP integrity, all 24 SHA256 manifest entries, uniqueness of 202601 active-prime rows, disjointness and negation symmetry of the classes. Integrity is not independent prime-scan completeness. Raw archive remains in the prior conversation attachment, not GitHub; regeneration and checksums in PARITY_CUTOFF_30M_2026-12-05.md.

B | M_E | M_J | Delta
---:|---:|---:|---:
100 | .102564102564 | .200000000000 | .097435897436
1000 | .238411106565 | .274829244151 | .036418137586
10000 | .348215958608 | .465937519785 | .117721561177
200000 | .498380843520 | .607506897282 | .109126053762
1000000 | .559159626385 | .670575209945 | .111415583560
5000000 | .613529723862 | .725492175511 | .111962451649
10000000 | .635668155629 | .747850919389 | .112182763760
20000000 | .656969048820 | .769683834616 | .112714785796
30000000 | .668820838139 | .781598177578 | .112777339439

Above 200k through 30m: increments E=.170439994619, J=.174091280296, signed difference=.003651285677, sum of absolute signed terms=.271241577354; accessible class counts 282716 vs 282718. The net difference is small relative to the absolute terms, not termwise equality. Half log(log(30m)/log(200k))=.171973359217. The combined coverage increment differs by about .17% from loglog growth. Individual p/r strata, mod8 strata and signed excursions archived. In particular 21 active primes with 200<=p/r<500 contribute net .001774928117 above 200k. Largest signed contributions come from small primes p=23 (+.2), 83 (-4/39), 547 (-2/51). p/r is a proxy for the actual index #J(F_p)/r_p.

Conjectural law: M_E(B)=.5 loglog B+k_E+o(1) and M_J(B)=.5 loglog B+k_J+o(1), hence Delta converges. Even Delta convergence alone is unproved. Equal leading coefficients do not suffice for convergence without control of smaller errors. The independent-prime model suggests similar decay because of this coverage balance, not common recovery or a full parity identity.

## 4. Conditional finite-level mechanism and actual analytic target

With I_p=#J(F_p)/r_p, the accessibility weight of a rational reduction U is I_p 1_{U in <P>}. Under the candidate-translation uniformity model its conditional expectation is one. Existing notes KUMMER_TWO_PRIMARY_WEIGHTED_CONSTANT_2026-11-28.md, KUMMER_INFINITE_HAAR_CANCELLATION_2026-11-28.md establish Haar statements subject to their inputs. For the comparison, if uniformity holds for both eligibility character cosets and the signed degree-one candidate counts have equal mean, then fixed-level weights |Q_p/mQ_p| 1_{U in mQ_p} (Q_p=J(F_p)/<P>) have equal mean for both populations. Fixed-field Chebotarev and partial summation would give a convergent signed harmonic sum for each such fixed level. The exact signed degree-one balance and the applicability of the documented Kummer inputs to both cosets must be checked before using this as an unconditional theorem. No growing-level error or uniform integrability over actual prime samples follows from Haar expectation.

A sufficient signed estimate directly for full weights is A(X)=sum_{p<=X} p(j_p-e_p)/r_p = O(X/(log X)^(1+eta)) for some eta>0. Partial summation gives Delta(B)=A(B)/B+integral_5^B A(x)/x² dx (with endpoint convention), hence convergence and tail O((log B)^(-eta)). This is a signed cancellation target, potentially weaker than separate absolute truncation estimates. It does not settle the full parity correlation even if proved.

## 5. Provenance and scope

Committed original source files and outputs. Git blob hashes verified against the actual local originals:
- parity_recovery_bridge.py: 6c093d4b70f206a1f8940ce1d103f935734f62d0
- parity_recovery_bridge_output.txt: d133a015be7107a9d38b27c9745649ddd8c084ed (initial transcription corrected to exact original)
- coverage_difference_analysis.py: 2a19a47cda23e2aae72bb0a53224bf9099bb1e3a
- coverage_difference_analysis_output.txt: 5b7f400e3f56a5ec53de57e5e389a84c25d68ad1

Original numerical outputs retained. No independent human review, CI verification or independent 30m rescan claimed. No canonical paper or PR83 changes.
