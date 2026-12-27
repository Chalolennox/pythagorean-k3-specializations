# Odd orbit, correction patterns and finite coordinates

PR #93 research supplement. AI-assisted with ChatGPT (GPT-6). **Proof given, independent human review pending** for the deductions. **Observed** for the finite checks. **Conditional** wherever eventual negativity is assumed. **Open** whether the original root number is positive infinitely often on this orbit. No new BSD or rank conclusion is asserted.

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
