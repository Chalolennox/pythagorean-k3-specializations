# Review follow-up, 2026-12-17

Scope: PR93 reviews 7755017264, 7786870679, 7788336380 and 7789642521 in particular; reviewed head fcebcdd. These are AI reviews, not human certification. Problem H and full joint-positive infinitude remain open. Main and PR83 unchanged. The draft remains a draft. This is a targeted resolution, not closure of all historical review requests.

## Mathematics

* Section 27: the local root formula F.28 includes p=23 at every positive valuation. Direct enumeration of its two rational D roots gives matching split/eligibility characters. The seed values for Greaves's fixed-congruence squarefree binary-form theorem are squarefree by trial division. No fixed square divisor in either class. The full-circle statement remains restricted to unrestricted rational parameters, not the elliptic orbit. Section 27 amended directly.
* Gap two: G(x)=N(1-x) and the addition biquadratic use x(nP), so the two nonsquare roots modulo p3 are candidate x-coordinates, not t. Independent exact SymPy gcd and Euler checks reproduced. The formal-log normalization and derivative argument now justify the two ternary simple-root discs. For each of the four unresolved n mod81 classes, a new stdlib replay over 243 next digits confirms counts 162,54,18,6,2,1 at valuations 5,6,7,8,9,>=10. These are finite checks of the proof given, not a replacement for its Hensel argument.
* High-order valuation bound: supplied discriminant and nonzero-ordinate proof, and the invariant-differential justification of unit first coefficient. The bound remains a logarithmic mass estimate, not a parity estimate.
* Compensation budget: regenerated all data and supplied missing opposite/both-positive/both-negative counts, verifying the formula opposite+2*both-positive. The earlier numerical totals were right. Finite model only.
* Two-translation inclusion: independence for fixed periodic predictors follows from equidistribution on each residue class (not a hypothesis about full signs). Explicitly distinguish practical T=4,6 from T>=26 construction and display the large asymmetry between assigned E and V success rates.
* Balanced and split-cubic notes now flag the finite-model caveat at the headline. The exact full-sign audit differs at four of nine complete cases.

## Reproduction

From repository root, with Python 3, NumPy, pandas and g++ (C++17):
```sh
python code/verify/pr93_rebuild_cutoff_inputs.py /tmp/pr93-replay
python code/verify/pr93_private_tail_order_split.py /tmp/pr93-replay
python code/verify/pr93_fine169_common_compensation.py /tmp/pr93-replay
python code/verify/pr93_fine169_zero_interference.py /tmp/pr93-replay
python code/verify/pr93_sign_set_translation_inclusion.py /tmp/pr93-replay
python code/verify/pr93_balanced_translation_blocks.py /tmp/pr93-replay
python code/verify/pr93_split_cubic_clock.py /tmp/pr93-replay
python code/verify/pr93_review_local_checks.py
```

The generator reconstructs all three previously missing inputs without a prime cutoff increase. The historical shell_2m.csv filename is retained for compatibility but contains only primes <=999983. In a fresh local replay with the earlier scan_fast.cpp from the supplied reproduction bundle, the generator ran in 14.0 seconds including compilation and CSV write, and its one million rows (eight fields each) and all 11894 hit rows matched the prior CSVs exactly. The archived scanner is standard C++17, not GMP; the separate denominator-order C++ certificates do require GMP. Generated data are deliberately not duplicated in git (the earlier compressed million-row file is about 3.15 MB and the full 2M-shell file about 457 KB). The scripts listed after the generator are now supplied their expected input schema; they have NOT all been rerun from a clean checkout in this turn. Local p23/ternary check executed separately, with raw output archived. Existing proof-specific SymPy scripts need SymPy; separate GMP certificates need gmpxx and gmp. None of these new replay commands is default CI-wired. No full CI run on this follow-up claimed.

Outstanding: older unarchived scripts/logs and input generators outside the fixed-cutoff pipeline; old claim labels in the very long zeta note; all-prime targeted order certificates should be independently rebuilt and checked; full-tail incidence/covariance bounds. Independent human review remains pending. This note and the targeted edits address the specific review objections above without promoting any finite observation into a theorem about full parity.
