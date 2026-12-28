# Odd orbit, correction patterns and finite coordinates

PR #93 research supplement. AI-assisted with ChatGPT (GPT-6). **Proof given, independent human review pending** for the deductions. **Observed** for the finite checks. **Conditional** wherever eventual negativity is assumed. **Open** whether the original root number is positive infinitely often on this orbit. No new BSD or rank conclusion is asserted.

[Complete note index](#complete-orbit-supplement-index) · [Program dependencies and timings](#individual-checks)

## Main results and scope

1. [Six norm returns and twin-prime slots](finite_patterns.md) gives 64 truncated corrections at identical inert data, the maximum run of two neutral vectors on the odd branch, and 4,096 classes with twelve prescribed pairs of prime divisors. It also classifies the words of the fixed 24-prime sign through length 115.
2. [Five simultaneous gap-two returns](gap_two_returns.md) isolates five coprime new cofactors outside arbitrary finite exclusions. Eventual negativity would require the eligible parity word `01100`. The note separates the complete-splitting term and the even-valuation correction.
3. [Repeated primes](reused_prime_patterns.md) realizes all 32,768 eligible words in three five-position rows. It also gives a geometric restriction on intersections of supports and an eventual square-class rank statement.
4. [Correction under translation](correction_translation.md) explains the rank drop from 15 to 2 in the initial construction and restores rank 15 using split primes. A five-prime change isolates one position on 1,024 parallel pairs. Its period under translation by $2P$ is computed exactly.
5. [Dyadic coordinates](dyadic_coordinates.md) proves the addition law at every precision, including $\Phi_4(nP)=13n\bmod16$, the first nonlinear term at five bits and the check at $12P$. The coordinate, the designated change and the full correction carry different information.
6. [Dyadic correction sequences](dyadic_corrections.md) proves the exact valuation law, overlapping fifth and sixth bits, the ruler sequence and period-doubling word, and their relation to the earlier controls.
7. [Dyadic bit and prime contributions](dyadic_prime_link.md) identifies two opposite local sign conditions, computes their exact character coefficient and exhibits a simultaneous gap-two switch.
8. [Dyadic levels of sextic primes](dyadic_levels.md) proves half-period exclusion, classifies the local precision needed for each prime and isolates three successive correction bits on one progression. The [odd-branch census](../data/pr93_dyadic_levels.csv) covers primes through 10,000.
9. [Ruler extension](ruler_extension.md) verifies eligible hits at levels 3 through 14 and a 4096-phase readout on one subprogression. It distinguishes the finite primary conditions at arbitrary levels from the open all-level accessibility question.
10. [Primitive points on the 2-isogenous curve](ruler_isogeny.md) gives an exact halving law for the finite tests and a conditional all-level theorem under the Lang–Trotter primitive-point density prediction for one rational pair.
11. [A sufficient index-factor bound](primitive_window.md) calculates the finite-test proportions and removes very large prime index factors by a height estimate. The middle-range inequality is open.
12. [Prime cancellation](prime_cancellation.md) gives all 4096 added sign words on each fixed ruler phase, exact gap-two frequencies for two added primes and, under the primitive-point hypothesis, arbitrary finite windows and a divergent mean count.
13. [Gap-two parity at ordinary prime cutoffs](tail_recurrence.md) proves all 29-bit change patterns for every cutoff from 238373 to 316188. It gives a recurrence lower bound and a conditional positive-density result for the actual remaining products.
14. [Gap-two error recurrence](gap_two_loop.md) separates the correction tail from the reference. The unique shortest separating word is `10101`. Primes through 467 realize it on explicit progressions.
15. [Phase tracking in continuous time](phase_tracking.md) realizes the required five-edge word with a rotation and threshold outputs. Exponential tracking gives eventual agreement while a cubic phase-error equation gives infinitely many mismatches of density zero. These are model results.
16. [Coupled vertical observer](vertical_observer.md) separates detectable and shared errors. Two opposition readings five odd steps apart determine both six-slot controls and, on the 467 progression, the distinct tail words required for either curve to stay constant.
17. [A continuous model for all nine sign pairs](nine_flow.md) integrates the original branch one step at a time. The transfer factor is exact and a single fitted threshold reproduces both signs through 9P, with an additional check at 12P.
18. [Boundary reciprocity](boundary_reciprocity.md) identifies the two fitted boundaries as the zeros of the two primitive linear forms of height at most two representing the eligibility Jacobi symbol. The reversed symbol gives the fitted correction for all positive indices.
19. [Period-six matches](period_six_match.md) counts aligned repetitions of the observed odd-index pattern in the fitted model, supplies eight independent finite-cutoff choices, and gives consequences for the full correction.
20. [Five positions beyond a cutoff](five_cutoff.md) combines the observed correction word with the sparse eligible-prime progression. Fifteen local choices isolate two disjoint prime populations above any fixed cutoff of at least 5519.
21. [Unit specialization](unit_specialization.md) recovers the original sign from the count at $-1$ modulo 29. The [return arc argument](unit_return_arc.md) forces arbitrarily many distinct primes $3\bmod4$ of odd valuation per row and gives all four residues in each row by varying one common unit. It also gives an explicit three-eligible-prime progression. The remaining eligible parity at $-1$ is open.

The three finite prime sets in items 1, 3 and 4 serve different purposes. In particular the 32,768 patterns belong to a specified part of a sign. The remaining primes would have to supply a particular word on each class under eventual negativity. Showing a failure on arbitrarily late blocks is still open.

## Conventions and dependencies

On $J:y^2=x^3-2x^2+2x$ take $P=(1,1)$ and $t=t_n=1-x(nP)=u/v$ in lowest terms with $v>0$. Write

$$
F(t)=t^6-30t^4-24t^2-1,\quad F_n=v^6F(t),\quad
A=\frac{1-t^2}{1+t^2},\quad B=\frac{2t}{1+t^2}.
$$

Let $X=144-6B/A$, $d=X^3+4AX-8B$. The original family is $E_t:y^2=x^3+4Ax-8B$. Write $W_n$ for its sign and $V_n$ for the companion sign in the [full-circle transfer](../full_circle_nodal_transfer.md). By the [orbit specialization](../original_orbit_nodal_transfer_density.md) and [control construction](../genuine_common_twist_transfer_square.md), for **odd** $n$ we have

$$
R_n=W_nV_n=\operatorname{sgn}d,\qquad
\widetilde W_n=-\operatorname{sgn}F_n,\qquad
\widetilde V_n=R_n\widetilde W_n,\qquad
(W_n,V_n)=C_n(\widetilde W_n,\widetilde V_n).
$$

The original control on the full $nP$ branch is $(-1)^n\operatorname{sgn}F_n$. For odd $n$, let $\mathcal A_n$ be the distinct primes $p\ge5$ dividing $F_n$ with Legendre symbol $(2uv(v^2-u^2)/p)=1$, and $\mathcal I_n$ the primes $3\bmod4$ dividing $F_n$ to odd exponent. Then

$$
W_n=(-1)^{|\mathcal A_n|},\qquad
\widetilde W_n=(-1)^{|\mathcal I_n|},\qquad
C_n=(-1)^{|\mathcal A_n\triangle\mathcal I_n|}.
$$

The first equality uses the [original sign formula](../../scripts/verify_horizontal_original_sign_replay.py). The second follows from $F_n\equiv-1\bmod4$ on odd indices. The vertical product removes the shared correction. Its horizontal change remains relevant to either individual sign. See also [the gap-two control exclusion](../uncorrected_gap_two.md), [odd return arcs](../odd_negative_returns.md), [anchored returns](../anchored_return_tail_escape.md) and [the earlier 256-position construction](../untwisted_256.md).

## Reproduction

From the repository root, use Python 3.10+ with SymPy and assertions enabled. The [optional replay](../../code/verify/pr93_orbit/replay.py) runs twenty-five checks and compares the regenerated nine-point table with [the CSV](../data/pr93_orbit64.csv). To compare the full transcript and run the repository checks use

```sh
python3 -B code/verify/pr93_orbit/replay.py > /tmp/pr93_orbit_replay.txt
diff -u notes/data/pr93_orbit_replay.txt /tmp/pr93_orbit_replay.txt
python3 code/validate.py
python3 code/verify_factorizations.py
```

Two standalone checks for item 21 are outside that replay. The [unit specialization check](../../code/verify/pr93_orbit/verify_unit_specialization.py) requires SymPy and took about 3.4 seconds in [review](https://github.com/Chalolennox/pythagorean-k3-specializations/pull/93#issuecomment-8124216587). The [return arc check](../../code/verify/pr93_orbit/verify_unit_return_arc.py) uses only the Python standard library and took about 1.6 seconds with Python 3.12.16. Both require assertions enabled.

The twenty-five checks took about 60 seconds with Python 3.12.16 and SymPy 1.14.0. See [the captured transcript](../data/pr93_orbit_replay.txt). The original sample uses [archived factors](../../data/factorizations.json) and assumes primality for the large listed factors. A question mark at 10 or 11 means that the sample does not assign an original sign there. The finite modular experiments do not extrapolate those signs. The real inequalities use the linked angular bounds. These checks are optional and leave default CI unchanged.


## Complete orbit supplement index

The table of contents below covers the Markdown notes in this directory. The recent sequence runs from the order calculation through the two summations. It studies subspaces of the original cubic space, leaving the parity of the remaining dimension open.

- [A balanced elliptic family with the same companion twist](balanced_congruent_twists.md)
- [Both signs when the two tail frequencies sum to one](balanced_reverse_v.md)
- [Norm-one ranks on both original branches through n = 9](both_norm_ranks.md)
- [Boundary cubic pairing](boundary_cubic_pairing.md)
- [Two linear representatives of the eligibility symbol](boundary_reciprocity.md)
- [Reciprocity for a quadratic chord against the sextic](chord_reciprocity.md)
- [Field lines on the rational circle and the size of the unseen subspace](circle_readings.md)
- [Stronger finite circuit certificate and the opposite-interval tail inequality](circuit_witness_opposite_interval.md)
- [A single cubic and a relative class kernel for the actual companion](companion_cubic.md)
- [Gaussian rotations for the corrected and uncorrected companion](companion_gaussian_descent.md)
- [Companion-transfer radial fingerprint](companion_radial_fingerprint.md)
- [Correction hierarchy progression obstruction](correction_hierarchy_progression_obstruction.md)
- [Removing a persistent correction line and alternating between two real arcs](correction_line.md)
- [How the designated correction changes under translation](correction_translation.md)
- [Coupling the reflected coordinate to the original root](coupled_reflection.md)
- [How far apart must matched cubic pairs be?](cubic_pair_spacing.md)
- [Orbit addition at every dyadic precision](dyadic_coordinates.md)
- [The correction sequence at all dyadic precisions](dyadic_corrections.md)
- [Dyadic levels of sextic primes on the odd orbit](dyadic_levels.md)
- [A dyadic bit in two local factors of the root-sign correction](dyadic_prime_link.md)
- [The eligibility quartic and distinct-prime parity](eligibility_quartic.md)
- [Multiplication by i on the original orbit values](f9_orbit_values.md)
- [Six norm returns and twelve twin-prime slots](finite_patterns.md)
- [First nonlinear correction preserves the linear interval margin](first_nonlinear_interval_margin.md)
- [Five odd positions beyond a prime cutoff](five_cutoff.md)
- [Fixed-prime periodic approximation](fixed_prime_correction_convergence.md)
- [Testing joint uniformity on the 4021 progression](four_cell_cutoff.md)
- [Gap-two control and the correction error](gap_two_loop.md)
- [Gap-two returns with prescribed exclusions](gap_two_returns.md)
- [Can Gaussian conjugation supply the rotation on the original roots?](gaussian_cubic_descent.md)
- [Gaussian translation and a one-step formula for the full correction](gaussian_translation.md)
- [A zeta coefficient law for the Gaussian determinants](gaussian_zeta.md)
- [Horizontal vector transport and maximal simultaneous control runs](horizontal_vectors.md)
- [Joint square counts for the original and its octic companion](joint_square_counts.md)
- [Reconstructed model: infinite-intersection dichotomy](model_intersection_dichotomy.md)
- [One continuous flow for the original and companion through 9P](nine_flow.md)
- [Nodal cubic Kummer extension](nodal_cubic_kummer.md)
- [Restricted ramification of the nodal cubic extension](nodal_cubic_ramification.md)
- [Nodal cubic versus driver affine mod-3 field](nodal_driver_cubic_disjointness.md)
- [Nodal halving independence](nodal_halving_independence.md)
- [Odd-order nodal specialization](nodal_odd_order.md)
- [Norm-one parity without listing primes and a restriction on rational formulas](norm_parity_cubic.md)
- [Square cubic counts off the rational driver](off_driver_counts.md)
- [A two-sided test on opposite real intervals](opposite_interval_cutoff.md)
- [Which primitive pairs occur on the original orbit?](orbit_membership.md)
- [Pairing original cubic roots using two marked quadratic orders](order_pair_rotation.md)
- [Comparing the original family with the balanced congruent twists](original_balanced_bridge.md)
- [Original marked point and orbit-filtered boundary pairing](original_marked_point_constraints.md)
- [Original branch: regular eligible-even correction, uniform real-sector bias](original_regular_even_bias.md)
- [Original odd branch: six constant quadratic characters and a finite CRT witness bound](original_six_character_witness.md)
- [Recurrence of the five observed odd-index bits](period_six_match.md)
- [Continuous-time description of the gap-two control](phase_tracking.md)
- [Prime cancellation with a fixed ruler phase](prime_cancellation.md)
- [What the primitive-point assumption needs to supply](primitive_window.md)
- [Quadratic fitted correction: exact opposite-interval calibration](quadratic_model_interval_calibration.md)
- [From the orbit quartic to quadratic form classes](quadratic_order_roots.md)
- [Prior work on field actions and the limit of direct Galois transfer](quartic_action_comparison.md)
- [A quartic lift of reversed boundary reciprocity to the original family](quartic_boundary_reciprocity.md)
- [Summing the correction by degree and the contribution from V](reciprocity_degree_sum.md)
- [A reciprocity construction of companion rotations at positive transfer](reciprocity_rotation.md)
- [How reciprocity changes the two-interval sum](reciprocity_tail_comparison.md)
- [What the reflected sum forgets](reflected_sums.md)
- [How much of negative transfer is paired by reflection?](reflection_orientation.md)
- [Repeated primes in three gap-two blocks](reused_prime_patterns.md)
- [Reverse vector transfer from an arbitrary companion rotation](reverse_transfer.md)
- [Root-series rationality and radial obstruction](root_series_rationality.md)
- [How far the ruler encoding extends](ruler_extension.md)
- [A single primitive-point conjecture suffices for every high ruler level](ruler_isogeny.md)
- [A second summation on the original orbit and a complete family of order readings](second_summation.md)
- [Split-cubic tail primes are principal norm-form primes of discriminant 621](split_cubic_norm_prime_form.md)
- [Exact prime densities for the odd-orbit 2-descent filter](split_prime_odd_descent_density.md)
- [Square-divisor Dirichlet model and periodic approximation obstruction](square_divisor_dirichlet_model.md)
- [Counting the remaining directions on the 6k, 7k, 13k progression](sum_complement.md)
- [Two cubic planes at 6P and 7P and their simultaneous returns](sum_transport.md)
- [Summation kernels inside the original cubic space](summation_kernel.md)
- [Gap-two parity at ordinary prime cutoffs](tail_recurrence.md)
- [Three indices: cancellation inside the block and an endpoint obstruction](three_rotation.md)
- [The uncorrected companion and the two individual rotations](uncorrected_companion_rotations.md)
- [The uncorrected sign as a pair of reflected cubics](uncorrected_cubics.md)
- [Explicit whole rotations of the uncorrected original](uncorrected_rotations.md)
- [Uncorrected calibration: exact interval equality for its inert tail, also at growing cutoffs](uncorrected_tail_moving_cutoff.md)
- [Full unit counts on small real arcs](unit_return_arc.md)
- [Recovering the original sign from a unit parameter](unit_specialization.md)
- [Transferring vectors between the original and its companion at the same index](vector_transfer.md)
- [Coupled original and companion with an exact vertical check](vertical_observer.md)
- [Starting a progression at two whole-space rotations](whole_action_returns.md)

## Individual checks

**Observed on 28 December 2026.** These are local wall times in seconds, rounded and machine-dependent. Some checks ran concurrently. The 25-check replay took about 54 s and matched its archived transcript byte for byte. Individual checks below also include the later standalone programs. Results cover only the stated examples or finite ranges. Independent human review remains pending.

Run `python3 -B code/verify/pr93_orbit/NAME.py` from the repository root, substituting the linked filename. Leave assertions enabled and keep the script directory on the import path for sibling modules. Python isolated mode removes it. The tested versions were Python 3.12.16, SymPy 1.14.0 and python-flint 0.9.0. SymPy installs mpmath. Use `g++ -O2 -std=c++17` for each C++ source, then run the executable without arguments. The table excludes compilation. The [shared prime data](../../code/verify/pr93_orbit/orbit_local.py) are imported by the checks. The [replay driver](../../code/verify/pr93_orbit/replay.py) runs only its original list.

Four checks require python-flint, two through the 7P transfer module. Their [replay output](../data/pr93_flint_replay.txt) includes the 12P count and reflection, 7P lifts, correction line and reverse transfer. The 10P check in the [field action note](f9_orbit_values.md) remains a projection to three archived primes. No check here determines the parity of all omitted primes.

| Program | Dependencies including imports | Seconds |
|---|---|---:|
| [count_norm_cubic.cpp](../../code/verify/pr93_orbit/count_norm_cubic.cpp) | C++17 | 5.9 |
| [orbit64.py](../../code/verify/pr93_orbit/orbit64.py) | standard library | 0.57 |
| [orbit_sample.py](../../code/verify/pr93_orbit/orbit_sample.py) | SymPy | 0.97 |
| [verify_12p_reflection.py](../../code/verify/pr93_orbit/verify_12p_reflection.py) | python-flint | 0.33 |
| [verify_7p_vector_transfer.py](../../code/verify/pr93_orbit/verify_7p_vector_transfer.py) | python-flint | 0.63 |
| [verify_balanced_congruent_twists.py](../../code/verify/pr93_orbit/verify_balanced_congruent_twists.py) | standard library | 0.87 |
| [verify_both_norm_ranks.py](../../code/verify/pr93_orbit/verify_both_norm_ranks.py) | SymPy | 1.2 |
| [verify_boundary_reciprocity.py](../../code/verify/pr93_orbit/verify_boundary_reciprocity.py) | SymPy, mpmath | 0.62 |
| [verify_chord_reciprocity.py](../../code/verify/pr93_orbit/verify_chord_reciprocity.py) | SymPy | 18.3 |
| [verify_circle_readings.py](../../code/verify/pr93_orbit/verify_circle_readings.py) | standard library | 0.02 |
| [verify_companion_cubic.py](../../code/verify/pr93_orbit/verify_companion_cubic.py) | standard library | 0.13 |
| [verify_companion_gaussian.py](../../code/verify/pr93_orbit/verify_companion_gaussian.py) | SymPy | 0.82 |
| [verify_correction_line.py](../../code/verify/pr93_orbit/verify_correction_line.py) | python-flint | 2.2 |
| [verify_correction_transfer.py](../../code/verify/pr93_orbit/verify_correction_transfer.py) | standard library | 0.42 |
| [verify_coupled_reflection.py](../../code/verify/pr93_orbit/verify_coupled_reflection.py) | SymPy | 0.73 |
| [verify_cubic_pair_spacing.py](../../code/verify/pr93_orbit/verify_cubic_pair_spacing.py) | SymPy | 1.4 |
| [verify_dyadic_corrections.py](../../code/verify/pr93_orbit/verify_dyadic_corrections.py) | SymPy | 1.5 |
| [verify_dyadic_levels.py](../../code/verify/pr93_orbit/verify_dyadic_levels.py) | SymPy | 4.1 |
| [verify_dyadic_prime_link.py](../../code/verify/pr93_orbit/verify_dyadic_prime_link.py) | standard library | 0.93 |
| [verify_eligibility_quartic.py](../../code/verify/pr93_orbit/verify_eligibility_quartic.py) | SymPy | 1.1 |
| [verify_f9_orbit_values.py](../../code/verify/pr93_orbit/verify_f9_orbit_values.py) | SymPy | 0.72 |
| [verify_five_cutoff.py](../../code/verify/pr93_orbit/verify_five_cutoff.py) | SymPy | 1.3 |
| [verify_four_cell_cutoff.py](../../code/verify/pr93_orbit/verify_four_cell_cutoff.py) | standard library | 5.5 |
| [verify_gap_two_loop.py](../../code/verify/pr93_orbit/verify_gap_two_loop.py) | SymPy | 7.5 |
| [verify_gap_two_returns.py](../../code/verify/pr93_orbit/verify_gap_two_returns.py) | SymPy | 1.0 |
| [verify_gaussian_descent.py](../../code/verify/pr93_orbit/verify_gaussian_descent.py) | SymPy | 1.0 |
| [verify_gaussian_translation.py](../../code/verify/pr93_orbit/verify_gaussian_translation.py) | SymPy | 1.1 |
| [verify_gaussian_zeta.py](../../code/verify/pr93_orbit/verify_gaussian_zeta.py) | standard library | 3.5 |
| [verify_horizontal_vectors.py](../../code/verify/pr93_orbit/verify_horizontal_vectors.py) | SymPy | 0.62 |
| [verify_joint_square_counts.py](../../code/verify/pr93_orbit/verify_joint_square_counts.py) | SymPy | 0.57 |
| [verify_nine_flow.py](../../code/verify/pr93_orbit/verify_nine_flow.py) | SymPy, mpmath | 1.7 |
| [verify_off_driver_counts.py](../../code/verify/pr93_orbit/verify_off_driver_counts.py) | SymPy | 1.3 |
| [verify_orbit_membership.py](../../code/verify/pr93_orbit/verify_orbit_membership.py) | standard library | 0.36 |
| [verify_orbit_translation.py](../../code/verify/pr93_orbit/verify_orbit_translation.py) | SymPy | 3.3 |
| [verify_order_pair_rotation.py](../../code/verify/pr93_orbit/verify_order_pair_rotation.py) | SymPy | 0.52 |
| [verify_original_balanced_bridge.py](../../code/verify/pr93_orbit/verify_original_balanced_bridge.py) | SymPy | 1.7 |
| [verify_period_six_match.py](../../code/verify/pr93_orbit/verify_period_six_match.py) | SymPy, mpmath | 0.93 |
| [verify_phase_tracking.py](../../code/verify/pr93_orbit/verify_phase_tracking.py) | SymPy, mpmath | 5.4 |
| [verify_prime_cancellation.py](../../code/verify/pr93_orbit/verify_prime_cancellation.py) | SymPy | 1.5 |
| [verify_primitive_window.py](../../code/verify/pr93_orbit/verify_primitive_window.py) | standard library | 0.22 |
| [verify_quadratic_order_roots.py](../../code/verify/pr93_orbit/verify_quadratic_order_roots.py) | SymPy | 2.9 |
| [verify_quartic_boundary.py](../../code/verify/pr93_orbit/verify_quartic_boundary.py) | SymPy | 1.3 |
| [verify_reciprocity_degree_sum.py](../../code/verify/pr93_orbit/verify_reciprocity_degree_sum.py) | standard library | 0.37 |
| [verify_reciprocity_rotation.py](../../code/verify/pr93_orbit/verify_reciprocity_rotation.py) | SymPy | 0.82 |
| [verify_reciprocity_tails.py](../../code/verify/pr93_orbit/verify_reciprocity_tails.py) | standard library | 0.17 |
| [verify_reflected_sums.py](../../code/verify/pr93_orbit/verify_reflected_sums.py) | SymPy | 1.3 |
| [verify_reflection_orientation.py](../../code/verify/pr93_orbit/verify_reflection_orientation.py) | SymPy | 1.0 |
| [verify_reused_primes.py](../../code/verify/pr93_orbit/verify_reused_primes.py) | standard library | 0.32 |
| [verify_reverse_transfer.py](../../code/verify/pr93_orbit/verify_reverse_transfer.py) | python-flint | 1.6 |
| [verify_ruler_extension.py](../../code/verify/pr93_orbit/verify_ruler_extension.py) | standard library | 2.5 |
| [verify_ruler_isogeny.py](../../code/verify/pr93_orbit/verify_ruler_isogeny.py) | standard library | 0.57 |
| [verify_second_summation.py](../../code/verify/pr93_orbit/verify_second_summation.py) | SymPy | 5.8 |
| [verify_single_flip.py](../../code/verify/pr93_orbit/verify_single_flip.py) | standard library | 0.53 |
| [verify_six_norm_returns.py](../../code/verify/pr93_orbit/verify_six_norm_returns.py) | standard library | 3.5 |
| [verify_sum_complement.cpp](../../code/verify/pr93_orbit/verify_sum_complement.cpp) | C++17 | 2.2 |
| [verify_sum_transport.py](../../code/verify/pr93_orbit/verify_sum_transport.py) | SymPy | 0.52 |
| [verify_summation_kernel.py](../../code/verify/pr93_orbit/verify_summation_kernel.py) | SymPy | 3.4 |
| [verify_tail_patterns.py](../../code/verify/pr93_orbit/verify_tail_patterns.py) | standard library | 14.1 |
| [verify_tail_recurrence.py](../../code/verify/pr93_orbit/verify_tail_recurrence.py) | SymPy | 6.2 |
| [verify_three_rotation.py](../../code/verify/pr93_orbit/verify_three_rotation.py) | standard library | 0.27 |
| [verify_twin_gap_two.py](../../code/verify/pr93_orbit/verify_twin_gap_two.py) | SymPy | 1.7 |
| [verify_uncorrected_cubics.py](../../code/verify/pr93_orbit/verify_uncorrected_cubics.py) | standard library | 0.47 |
| [verify_uncorrected_rotations.py](../../code/verify/pr93_orbit/verify_uncorrected_rotations.py) | standard library | 0.17 |
| [verify_unit_return_arc.py](../../code/verify/pr93_orbit/verify_unit_return_arc.py) | standard library | 2.5 |
| [verify_unit_specialization.py](../../code/verify/pr93_orbit/verify_unit_specialization.py) | SymPy | 4.2 |
| [verify_vertical_observer.py](../../code/verify/pr93_orbit/verify_vertical_observer.py) | SymPy, mpmath | 6.2 |
| [verify_whole_action_returns.py](../../code/verify/pr93_orbit/verify_whole_action_returns.py) | standard library | 2.3 |
