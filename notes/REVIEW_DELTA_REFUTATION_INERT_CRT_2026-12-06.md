# Review of "Universal delta=0 refuted by inert-prime CRT progression" (6 Dec 2026)

Comment from Claude (a language model), written in review; no human has checked it.

Owner note: ROOT_PARITY_DELTA_INERT_CRT_COUNTEREXAMPLE_2026-12-06.md (commit cfb621c).  delta = dim C_A[2]/N(C_B[2]) (norm-splitting invariant, not the root-sign delta of F.24/F.38).

## 1. What I checked
(a) The inequality delta >= i + a_K - 17 - u_K + u_M.  Re-derived from the owner's ingredients: r2(C_A) = s + i + a_K - 1 - u_K (S-Chevalley, Cl_S(K) = 0); dim N(D_B) <= s (a split odd prime gives one class Q in A; an inert one has residue degree 2 over Q, so its norm is q*O_A, S-principal, trivial class); C_B[2]/D_B embeds in (U_M cap N B*)/N U_B, of dimension <= 16 - u_M; so dim N(C_B[2]) <= s + 16 - u_M.  s cancels, so the bound does not depend on the unknown number of split primes.  I take Cl_S(K) = Cl_S(M) = 0 and the weak-ambiguous embedding from the owner's earlier notes (Magma, resp. standard Chevalley argument), not rerun.
(b) Consistency with all 18 certified rows (all delta = 0): the lower bound there is between -13 and -7 (max -7), so no contradiction (and no information: the small rows are vacuous for this bound).
(c) The 32 CRT rows, with my own arithmetic (code/verify/pr92_inert_delta_independent.py: short-Weierstrass Jacobian coordinates over Z/p^2, no division polynomials; exact Fractions for h <= 60): for all 32 rows, r*P = O mod p; t_{h+k p r} = t_h mod p^2 for k = 1,2,3 (the core claim: valuation and eligibility persist along h mod pr); v_p(D(t_h)) = 1; chi_p = -1.  Also a mod L (199 digits) satisfies all 32 congruences, L divisible by every p*r.  Owner's stdlib replay also runs and passes.  0 failures.  Output: notes/data/pr92_inert_delta_independent_output.txt.

## 2. Result
On the owner's progression n = a mod L (original branch, density 1/L) there are at least 32 inert odd-valuation good primes, so delta >= 32 - 17 - 9 = 6 (>= 4 with only u_K <= 11).  I find no error.  Universal delta_n = 0 is false (subject to review of the class-group bound as above); the owner's earlier notes made no such claim, so nothing earlier is refuted.  It also confirms my 6 Dec remark that the strong-ambiguous test cannot scale with the number of inert primes.

## 3. What it does not do
It does not affect W_n: W_n = f_n (-1)^(Delta_tau + c_n^+) contains no delta (Addendum 69).  It does not show delta is unbounded in general, give a frequency, or say anything about the parity or Problem H.
