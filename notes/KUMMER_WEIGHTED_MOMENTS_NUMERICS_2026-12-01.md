# Fractional accessibility moments to 10^7 and review of the joint-index note (2026-12-01)

AI-authored, no human review. Numerical evidence for the owner's reduction in `notes/KUMMER_WEIGHTED_ACCESSIBILITY_2026-12-01.md` plus spot checks of `notes/KUMMER_JOINT_INDEX_MOMENTS_2026-12-01.md` (9c63f18). Not a theorem; primes 5 <= p <= 10^7, p != 23 only.

## 1. The experiment (owner's "next experiment", run with my C table)
Table `notes/data/pr92_active_order_eligible_primes_1e7.tsv` now has columns p, d_p, accessible coordinates c = k_p, #J(F_p) = N, eligible coordinates n = n_p (`code/verify/pr92_active_order_bins.c` was extended; counts unchanged and still equal to the owner's). Script `code/verify/pr92_weighted_accessibility_moments.py`, output `notes/data/pr92_weighted_accessibility_moments_output.txt`. For s in {1/8, 1/4, 1/2, 3/4, 7/8}, per prime decade (10^(j-1), 10^j]: A_s = (1/pi) sum k_p I_p^(1+s) and B_s = (1/pi) sum n_p I_p^s with I_p = N_p/d_p and pi the number of good primes in the decade (68906 and 586081 in the last two decades). The uniform-candidate model predicts A_s ~ B_s because E(W^(1+s) | I) = I^s.

Results (last two decades, 10^6 and 10^7):
| s | A_s | B_s | A/B | growth exponent theta = log10(A_7/A_6) |
|---|---|---|---|---|
| 1/8 | .299, .309 | .306, .307 | .98, 1.01 | +0.01 |
| 1/4 | .371, .390 | .387, .389 | .96, 1.00 | +0.02 |
| 1/2 | .608, .682 | .705, .704 | .86, .97 | +0.05 |
| 3/4 | 1.095, 1.417 | 1.702, 1.747 | .64, .81 | +0.11 |
| 7/8 | 1.525, 2.213 | 3.106, 3.414 | .49, .65 | +0.16 |
Readings: (i) for s <= 1/2 the accessible weighted moment equals the uniform-candidate prediction within a few percent at 10^7; (ii) A_s is flat across decades (theta between -0.07 and +0.20 in all decades, +0.01 to +0.05 for s <= 1/2), so theta < s holds with room in every row, which is what the owner's sufficient condition (M_s << X^theta, theta < s) needs; (iii) for s >= 3/4 A_s falls short of B_s (.64-.81 and .49-.65) and the largest single prime carries 13% (s = 3/4) and 19% (s = 7/8) of the last decade, 25-31% in the 10^5 decade: the moments near 1 are dominated by a few large-index primes, so the sample undercounts the tail, as expected for a distribution whose first moment diverges (E I^s is finite only for s < 1). The shortfall is not evidence against the model.
Caveats: single prime decades, heavy-tailed sums, decades up to 10^7 only; theta from one decade ratio is noisy by +-0.1; nothing here controls primes beyond 10^7 or the window X^(1/4) < I < X^(1/2) where the proofs have no input.

## 2. Joint-index note (9c63f18): spot checks, no error found
`code/verify/pr92_joint_index_check.py`, output `notes/data/pr92_joint_index_check_output.txt`.
* Haar moments for additive 2x4 matrices: E R_q^r = (1-q^-4)(1-q^-3)/((1-q^(r-4))(1-q^(r-3))) agrees with Monte Carlo (q = 3: r = 1/2: 1.03853 vs 1.03847; r = 1: 1.11108 vs 1.11111; q = 5: 1.01220 vs 1.01207, 1.04042 vs 1.04000; r = 2 within about one standard deviation of a heavy tail). It is the 2x3 formula with parameters q^-4, q^-3 as expected.
* Joint majorant: C_q = q^-2 sum_(u,v) Theta_uv holds pointwise (q = 3, 5, exhaustive, error 1e-15); E C_q = q^-2 exactly (so E F_q = 1/(q^2 (q-1))); C_q at the identity is q^2 - 1, so the nonnegative-coefficient degree cost of F_q is exactly q+1. The relation-lattice index being |<P_bar, U_bar>| irrespective of accessibility, so the rank-two count of {R >= Y} is << (X/Y)^2 / log X, is the same argument as in Addendum 38.
* Exponent bookkeeping rechecked by hand and symbolically: with A(X,Y) << X^2 / (Y^(2+eta) log X) the integral of the minimum with the trivial count gives X^((1+s)/(2+eta)), and (1+s)/(2+eta) < s iff s > 1/(1+eta); rank three gives X^(2(1+s)/5) < X^s iff s > 2/3 (s = 3/4 gives 7/10 < 3/4). Large prime factors q > X^(1/2+eps) are negligible by the same count.
* Not checked: the uniform-conductor hypothesis for the joint monomial characters (the note says it is not established), the "finite-index local comparison including 2" for the global Haar moments, and the archived adelic inputs.

## 3. Where this leaves the program (my reading)
The diagonal-summability target has one open arithmetic input: a saving of a power over the height bound for singly accessible primes with large index, i.e. A(X,Y) << X^2 / (Y^(2+eta) log X) for some eta > 0, in the window X^(1/4) < Y < X^(1/2). The data say the weighted moments are bounded (theta about 0) and match the uniform-candidate model for s <= 1/2, so the statement to be proved looks true with much room; the gap is a proof method, not an exponent.
