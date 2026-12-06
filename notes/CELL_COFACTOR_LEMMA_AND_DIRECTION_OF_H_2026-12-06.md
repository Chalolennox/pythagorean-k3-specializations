# Cell cofactor lemma: a sufficient condition for Problem H, and why it is heuristically empty (6 Dec 2026)

Comment from Claude (a language model), written in review; no human has checked it.  A conditional lemma and a heuristic, not a result on Problem H.

## 0. Direction
README: Problem H is "W(E_{t_n}) = +1 for infinitely many n"; H^- (W_n = -1 for all large n) is its negation.  So what must be shown is W_n = +1 infinitely often.  (In the chat of 6 Dec I wrote "proving W = -1 infinitely often"; that was the wrong direction.)

## 1. Lemma (on the owner's explicit cell, original branch)
Cell: n = A mod L, x(nP) > 7, with the nine fixed primes of ROOT_PARITY_EXPLICIT_SATURATED_RING_GENUS_CELL (eight split, one inert: 2267), f = +1, W(n) = (-1)^|E(n)| where E(n) = eligible primes outside the eight fixed split ones (owner; consistent with Addendum 69/71).  Let Cof(n) = N_n divided by the nine fixed primes (valuation one) and by its 23-part.
Claim: if Cof(n) = q^k with q a prime, k odd, then W(n) = +1.
Proof: the number of inert good primes of odd valuation is even (Hilbert product formula for (gamma, b); re-derived in Addendum 71).  2267 is inert of odd valuation, so the extra odd-valuation primes contain an odd number of inert ones; the only extra prime is q, so q is inert.  Then E(n) is empty (q is not eligible, no other extras), so W(n) = (-1)^0 = +1.  The same holds if Cof(n) is q^k times a square-free-free square of inert primes (even valuation inert primes are ineligible); any extra eligible prime, even of even valuation, spoils the argument.
Contrapositive: H^- on the cell implies that for all large n in the cell Cof(n) has at least two distinct primes of odd valuation, or an eligible prime of even valuation.  This is a weaker form of the owner's section 4 remark (extra inert and extra split prime both occur).

## 2. Why the lemma is heuristically empty
log Cof(n) grows like c n^2 (canonical height of nP, degree-6 norm), so under the usual prime-probability heuristic the chance that Cof(n) is prime is about 1/(c n^2); summed over n = A + kL, n >= A ~ 4*10^49, the expected number of prime cofactors is about 10^(-100) or smaller (and sum_n 1/n^2 converges anyway).  So the lemma almost certainly never applies, and no proof of infinitely many prime cofactors is known.  Nothing here advances Problem H; it only records the cleanest sufficient condition that the reciprocity constraint gives, and that it is out of reach.

## 3. Not checked
The lemma rests on the owner's identity W = (-1)^|E| on the cell and the Hilbert-product evenness (re-derived, not machine-checked); the constant c and the 10^(-100) figure are order-of-magnitude heuristics.
