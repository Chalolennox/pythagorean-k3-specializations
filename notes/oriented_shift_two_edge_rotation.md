# Two-edge oriented transfer: actual lag-five reversal and lag-two candidate

2026-12-20. AI-derived proof given, independent review pending. Original nP branch, ordinary companion; no eventual sign-infinitude claim. Corrects the suggestion that the four lag-five pairs exhibit a uniform successive rotation. Archive reference: vertical_zero_multiplicity_both_branches_samples.md gives original n=1..9 and n=12, and exact scalar R sample gives R12=-1. Companion signs here are reconstructed by V=W R rather than independent root-number calculations.

## 1. Orientation law and exact finite counterexample

On an exclusive-flip edge T_n(s)=R_n R_{n+s}=-1 define o_n(s)=V_n W_{n+s}. Then W_n V_{n+s}=-o_n(s), hence
    (W_{n+s},V_{n+s})=o_n(s)*(V_n,-W_n).
On two consecutive exclusive-flip edges,
    (W_{n+2s},V_{n+2s})=-o_n(s)o_{n+s}(s)*(W_n,V_n).
Equal orientations imply both signs flip across the two steps; opposite orientations imply the vector returns to its initial state. Under eventual original negativity, every late exclusive-flip edge has o_n(s)=R_n, so adjacent orientations on any exclusive chain MUST be opposite.

Lag five chain 2P,7P,12P is (-,+),(+,+),(-,+); its orientations are +,-, not two same-direction rotations. All three points have complete archived sextic multiplicities respectively 1,2,3. This is an exact counterexample to unrestricted propagation of the observed oriented lag-five law, not a counterexample to recurrence on a restricted region.

Other verified same-direction chains using the same archive and exact transfer:
    start n   lag s   orientation
       1         1          -
       3         2          +
       3         3          -
       6         1          -
       6         3          -
In particular 3P,5P,7P has vectors (-,-),(-,+),(+,+), and transfers +,-,+, so two positive quarter-turns. Unknown n10,11,13 onward not filled speculatively.

## 2. Recurrent exclusive triple and the exact compensation it would require

The lag-two triple at 3P,5P,7P can be repeated in the scalar transfer by the finite-congruence / real-neighborhood construction of lag17_recurrent_exclusive_flip_blocks.md. The three anchors avoid the exceptional residue and the real twist boundaries. For any prescribed finite prime set S containing all three fully factored sextic supports, take L divisible by the moduli freezing the sextic divisibility and eligibility at every p in S on all three shifted indices (3,5,7), with parity and exceptional residue preserved. On n=3 mod L, restricting the real shift nP-3P to a common open neighborhood of zero preserves the three anchor transfer signs. This restricted progression contains infinitely many indices, with positive relative density, by irrational rotation. The two exclusive edges therefore recur INDEPENDENTLY of original signs.

If eventual original negativity is assumed, the new eligible populations OUTSIDE S on the three indices n,n+2,n+4 must have parities even, even, odd, respectively; the anchor frozen contributions are odd, odd, even. Hence the final endpoint must acquire an odd nonempty fresh eligible population, and the second oriented edge changes direction relative to the anchor. Enlarging S by all newly obtained prime divisors of the three sextic values at each construction makes these fresh populations disjoint across successive sampled blocks. If desired, include the finite fixed-shift resultant exception sets for shifts 2 and 4, as in original_euclidean_accumulation_cubic_parity.md, to make the populations disjoint within a triple as well. The construction requires no factorization to STATE the exclusions by products; actual discovery of eligible primes is not claimed without factoring the new data. There is no contradiction from these packet parities alone.

Equivalently, reproducing the same-sign orientations infinitely often would finish the original sign problem, whereas recurring scalar exclusive edges alone cannot. No estimate or assumption of independence is used.

## 3. Obstruction to a direct shifted quadratic-twist conjugacy

A direct geometric quadratic-twist relation between E_{t_n} and E_{t_{n+s}} for infinitely many n at any fixed s!=0 would imply equality of their j invariants. As a rational function on J, j=1728*4A^3/(4A^3+27B^2) has a finite nonempty pole divisor (at the sextic zeros); it is nonconstant. Infinitely many distinct orbit equalities j(Q+sP)=j(Q) force equality of rational functions on J. Translation by the nontorsion sP would then preserve this nonempty finite pole set, impossible. The same applies to the ordinary companion, which is a twist with the same j. Thus the existing nodal twist construction cannot become an oriented identity simply by making the original curve at the next index a quadratic twist of the earlier ordinary companion. This does not rule out new arithmetic relations between their signs.

No independent review, original sign infinitude, or changes to main or PR83.
