# Case tree for W_n on the original branch: every case ends at a Liouville-rigidity statement (6 Dec 2026)

Comment from Claude (a language model), written in review; no human has checked it.  Nothing here proves a statement about Problem H.

## 1. Identity used (owner's F.53/F.56, replayed)
W_n = (-1)^(#distinct eligible primes of N_n) = eps_n * lambda(N_n) * (-1)^(c_n), n >= 2, original branch nP.  N_n = |F_n| prime to 6, lambda = Liouville function, c_n = number of eligible primes (chi_p = +1) of even valuation, eps_n = +1 for n = 0,1,5 mod 6 and -1 otherwise (Jacobi period-six law).
Replay (code/verify/pr92_liouville_cases_check.py, stdlib; data/factorizations.json, exact rational orbit points, own Legendre symbols; output notes/data/pr92_liouville_cases_output.txt): for the 9 completely factored members n = 2..9 and 12 the two expressions agree (0 mismatches), and for n = 2..9 they agree with W_algebra of genus_independent_magma_complete.csv.  The factored data show c_n = 0 on all nine rows.  Signs W_n for n = 2..9: -,-,-,-,+,+,-,+ (n=12: -).

## 2. Cases
Write Z_n = lambda(N_n)(-1)^(c_n).  Then W_n = eps_n Z_n and the eventual hypothesis H^- (W_n = -1 for all large n) reads Z_n = -eps_n.
- By residue of n mod 6: n = 0,1,5: Z_n = -1;  n = 2,3,4: Z_n = +1.
- Case c_n = 0 (no eligible prime of even valuation; for example N_n squarefree): H^- says lambda(N_n) is a fixed sign on each class mod 6.
- Case c_n > 0: H^- ties the parity of the number of square-divisible eligible primes to lambda(N_n).
- Neighbour products (owner's isogenous-neighbour note): H^- forces the corrected Liouville sign of |G_n| to have period 3.
- On the explicit cell of Addendum 71 the same statement is the parity of |E(n)| (extra split primes), because the inert odd-valuation count is forced even by the Hilbert product formula.

## 3. What the cases show
Each case ends at the same shape: a Liouville-type sign of a value of the orbit sequence (growth ~ exp(c n^2)) must be eventually periodic.  Nothing known proves or disproves this: sign-change results for lambda are for integers in intervals or polynomial sequences, not for this thin sequence.  The usual random-sign heuristic points the other way (lambda(N_n) has no reason to be eventually constant on residue classes), and the small-n data already show both signs of W_n (n = 6,7,9 positive).  Both are heuristics, not theorems.  No case reduces to a finite computation, and none uses delta.

## 4. Scope
Replay covers the nine factored members only; c_n = 0 on all of them, so the c_n > 0 branch of the formula is not tested by this data (its correctness rests on the owner's F.53/F.56).  The translated branch has f of period 18 and is not covered.
