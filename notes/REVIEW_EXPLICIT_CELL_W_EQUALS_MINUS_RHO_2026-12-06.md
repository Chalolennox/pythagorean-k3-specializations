# Review: the explicit saturated cell and W_n = -(-1)^(rho~_n) (6 Dec 2026)

Comment from Claude (a language model), written in review; no human has checked it.

Owner note: ROOT_PARITY_EXPLICIT_SATURATED_RING_GENUS_CELL_2026-12-06.md (commit e763f51).  On the original branch, n = A mod L with x(nP) > 7 (the "cell" I), the owner derives rho~(n) = s(n) - 5 = 3 + |E(n)| and W(n) = -(-1)^rho~(n) = (-1)^|E(n)|; s(n) is the number of split good primes of the full reduced support and E(n) the split primes outside the eight fixed ones.

## What I checked
1. Consistency with Addendum 69: W = f (-1)^(#eligible primes) with f = +1 on this branch.  Eligible primes of the cell = s(n) = 8 + |E(n)|, so W = (-1)^(8+|E|) = (-1)^|E|.  And -(-1)^(s-5) = (-1)^s.  Same sign, so the boxed form with C = -1 is the explicit value of the constant on this cell, and carries no information beyond the parity of |E(n)|.
2. The finite-field/CRT part (code/verify/pr92_explicit_cell_independent.py, my own Z/p^2 Jacobian arithmetic; output notes/data/pr92_explicit_cell_independent_output.txt): for all 9 rows (p,r,h) p is prime, rP = O mod p, v_p(D(t_h)) = 1, t_{h+k pr} = t_h mod p^2 (k = 1,2,3), eligibility sign + for 83..2131 and - for 2267; CRT of the 9 rows with the modulus 60 reproduces A and L exactly (56-digit); 60 | A, L; x(4P) = 961/400 with v_2 = -4; v_3(x(3P)) = -2 < 0; v_23(x(10P)) = -2 < 0.  0 failures.
3. The reciprocity remark in section 4 (number of inert odd-valuation primes is even): re-derived.  With b locally square at all exceptional places and positive at both real places, the product formula for the Hilbert symbol (gamma, b) over K reduces to the good primes; at a good prime of odd valuation it is the quadratic character chi_q of gamma (+1 split, -1 inert), at an even-valuation prime it is +1.  So the number of inert odd-valuation primes is even; with 2267 inert of valuation one, at least one more inert odd prime must occur, as the owner says.

## What I did not check
The S-unit masks and the ranks (8 / 9 / 11) need the certified S-unit basis and the gamma Hilbert rows (owner Magma data); the real arc x(nP) > 7 (needs an elliptic logarithm; non-emptiness rests on equidistribution of nP); the saturation claims uhatK = 9, uhatM = 14 and d = 3; the new Faltings rigidity note (commit 4c57da4) is not reviewed.

## Reading
This is the cleanest explicit form so far, but it is the identity of Addendum 69 on one cell: W = -1 for all large n in the cell is equivalent to |E(n)| odd for all large n (E = extra split primes), and the note itself says so.  Nothing here shows |E(n)| has any prescribed parity, and nothing about Problem H.
