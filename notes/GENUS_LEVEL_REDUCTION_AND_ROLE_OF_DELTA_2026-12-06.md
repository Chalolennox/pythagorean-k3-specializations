# Genus-level reduction of the root-number identity, and the role of delta (6 Dec 2026)

Comment from Claude (a language model), written in review; no human has checked it.  Replays arithmetic on owner CSVs only; no class group, Magma or SymPy computation; nothing here proves anything about Problem H.

## 1. Question
Which part of the root-number identity needs the class-group interpretation (the norm kernel R = ker(N: C_B -> C_A), hence the owner's delta = dim C_A[2]/N(C_B[2]))?

## 2. Answer (algebra, from the owner's Chevalley formula)
Owner's S-Chevalley formula (ROOT_PARITY_SPECIALIZED_GENUS_RANK): h2(E_F) = tau_F + a_F - 1 - u_F for E_F = K(sqrt b), M(sqrt b).  With rho = h2(B) - h2(A), Delta_a = a_M - a_K, Delta_u = u_M - u_K, Delta_tau = tau_M - tau_K, one gets identically

    rho - Delta_a + Delta_u = Delta_tau,

so the owner's identity  W_n = f_n (-1)^(rho - Delta_a + Delta_u + c_n^+)  is the same as

    W_n = f_n (-1)^(Delta_tau + c_n^+),

where Delta_tau is the number of odd-valuation eligible (split-in-M) good primes and c_n^+ the number of even-valuation ones.  The unit ranks u and the exceptional counts a cancel exactly; no class group enters.  So the class-group rank rho, and a fortiori delta (which only compares the mod-2 rank rho with the integral kernel R of the 2-primary groups), plays no role in the value of W_n.  delta_n = 0 would only decide whether rho equals the 2-rank of R.  It is an interpretation layer, not a step toward the parity.

This is consistent with the owner's own conclusion (RELATIVE_RING_CLASS_GENUS section 6): the genus-level/ring-class formulation "is still equivalent to the original distinct-prime parity problem".  Also: rho parity alone does not give W (it needs Delta_a, Delta_u; see output, last line).

## 3. Replay on the 18 rows
code/verify/pr92_genus_level_reduction_check.py (stdlib) reads genus_independent_magma_complete.csv and ramified_character_bounds.csv.  For all 18 rows (n=1..9, both branches): (a) rA, rB satisfy the Chevalley bookkeeping; (b) rho = Delta_tau + Delta_a - Delta_u; (c) W_algebra = W_local = f (-1)^(Delta_tau + cEven), cEven = 0 on all rows; (d) the two CSVs agree (r2A, r2B, split_good_count = Delta_tau).  0 failures.  Output: notes/data/pr92_genus_level_reduction_output.txt.  This is an arithmetic consistency check of the owner's data, not an independent class-group computation, and (b),(c) follow from (a) by algebra.

## 4. Consequence for the gradual-simplification ladder
W_n = f_n (-1)^(number of eligible primes of F_n counted with odd valuation, plus even-valuation eligible ones).  The remaining content is the parity of an eligible-prime count along the orbit (with f_n = +1 on the original branch and of period 18 on the translated one, canonical F.53).  Further simplification has to act on the prime support, not on class groups.  Statements about R, delta, 4-ranks are finer information about class groups that the root number does not see.

## 5. 11P+T
Owner data: tauK=6, aK=7, uK=10, r2A=2, ramified rows give k_A=2, k_split=1, so 0 <= delta <= 1.  Eligible primes: 491, 37157059, 17257011513996899591 (so Delta_tau=3 if all valuations are one, as the product check suggests).  The 88-digit factor is a strong probable prime for 40 bases (my own Miller-Rabin; p-1 = 2*7*1802963923*71683013*(70-digit composite), so no cheap Pocklington proof; a proof needs ECPP).  It is inert and so carries no eligible prime; primality is therefore irrelevant for Delta_tau as long as the other factors are as listed.  Update after rebase: the owner has since archived a Magma V2.30-1 transcript `IsPrime(p : Proof := true)` = PASS for this factor (notes/data/delta11_rigorous_primality_2026-12-06.txt); I have not rerun it (my own check above is only a probable-prime test), so the 11P+T row no longer depends on a probable prime, on the owner's Magma output.  I could not evaluate f for n=11 on the translated branch without SymPy (verify_orbit_laws.py imports it), so I do not state W for 11P+T.  Update (6 Dec, after owner commit 43f382d, ROOT_PARITY_DELTA11_COMPLETE): the owner's Magma V2.30-1 run of relative_delta11_quartic_resume.m gives delta11 = 0 (no unramified cyclic quartic lift; affine ranks 19 vs 20); I have not rerun it.  The earlier 'remains 0 or 1' above is superseded.  delta does not affect W.

## 6. The constant C (added after the boxed form W_n = C (-1)^rho~_n)
When c_n = 0, rho~ = rho and W_n = C_n (-1)^rho_n with the explicit value C_n = f_n (-1)^(Delta_u - Delta_a) (Delta_u = u_M - u_K, Delta_a = a_M - a_K; on rows with even-valuation primes u is replaced by uhat).  The script now also asserts C_n = W_n (-1)^rho_n = f_n (-1)^(Delta_u - Delta_a) on all 18 rows (0 failures).  C_n is not constant over n (it takes both signs among the 18 rows); it is constant wherever the combined parity f (-1)^(Delta_u - Delta_a) is.  Freezing f, Delta_a and Delta_u separately (as on the owner's saturated cells) is sufficient but not necessary: their parities may vary individually while the product stays constant (correction from a reviewer, 6 Dec; my first wording said 'exactly where').  On the explicit cell of Addendum 71: f = +1, Delta_a = 0, uhat_M - uhat_K = 14 - 9 = 5, so C = (-1)^5 = -1, in agreement with the owner's W = -(-1)^rho~ (this reproduces the sign from the owner's saturation values; those values were not rechecked).  C therefore costs three integers: the sign f (period 18 on the translated branch, + on the original), the exceptional-count change Delta_a (local squareness data at 2, 3, 23), and the unit-rank gap uhat_M - uhat_K (the global saturation datum).  Nothing about the parity of rho~ follows.

## 7. C on the translated branch (what the repo determines, 6 Dec)
Repo inputs: seed 7P+T (row (2,7) of genus_independent_magma_complete.csv: f = +1, a_K = 8, a_M = 10, u_K = 10, u_M = 10); ROOT_PARITY_UNIT_RANK_DYNAMICS section 2 (u_K = 10 exactly on the progression n = 7 mod L, which freezes the local b-classes at the exceptional places; a_K = 7 + 1_(F_s<0)); the real-sign region and f mod 18 can be frozen as in the owner's stabilization note.  Taking those frozen data, Delta_a = a_M - a_K = 2 and f = +1 on the progression, so

    C = f (-1)^(uhat_M - uhat_K - Delta_a) = (-1)^(uhat_M - 12) = (-1)^(uhat_M),   10 <= uhat_M <= 14.

At the seed uhat_M = 10, so C = +1; C would also be +1 at the universal maximum 14, and -1 at 11 or 13.  So on this branch C is the parity of the saturated M-unit rank.  The repo does not fix it: ROOT_PARITY_RING_NORM_LIFTING section 3 gives only uhat_M = u_sp + 6 - (lifting defect, rank <= 1 when g = 0) on the translated progression and says the vanishing of that defect "is not established in general"; u_sp is not evaluated either.  I did not construct a translated explicit cell (it needs the exceptional b-rows and gamma Hilbert rows on this branch, not archived), and the freezing of Delta_a assumes the owner's local-persistence argument carries over; the one data row is the only check.
