# How the designated correction changes under translation

**Proof given, independent human review pending.** AI-assisted with ChatGPT (GPT-6). The finite calculations below are observations verified by enumeration. The conclusion about the remaining primes assumes eventual negativity.

Use the [transfer notation](README.md) and the fifteen positions $m+jD+i$ from [the repeated-prime construction](reused_prime_patterns.md), in row order $j=0,1,2$ and column order $i=-3,-1,1,3,5$. Bits encode negative signs by 1. Split and inert in this note refer to $\mathbb Q(i)$.

## What survives in the correction

At an eligible prime of valuation one, the original sign changes locally. If the prime is inert it also contributes to the uncorrected sign, cancelling from $C$. Of the fifteen initial choices thirteen are inert. Their differences are independent since all fifteen eligible differences are independent. The two split choices are 20873 and 22993. Hence the ranks of the designated eligible, inert and correction differences are respectively **15, 13 and 2**. Anchor 307 cancels on these classes and 12281 adds the fixed correction bit in column five of each row. A change for 22993 from two to three occurrences changes total correction parity.

Hold the thirteen inert choices fixed and add the thirteen split choices in `extra` of [orbit_local.py](../../code/verify/pr93_orbit/orbit_local.py). Define $b(k)$ at every odd index as the eligible parity at the fifteen split choices plus 12281. Set

$$
C_{\rm des}(k)=(-1)^{b(k)},\qquad C_{\rm rem}(k)=C_k C_{\rm des}(k).
$$

This partition uses the same sixteen primes everywhere. Inert primes are in the remainder, including at indices outside the construction.

[verify_correction_transfer.py](../../code/verify/pr93_orbit/verify_correction_transfer.py) combines the two start residues for each split prime, verifying individual congruences and distinct outputs after each choice. The first fourteen choices, with 22993 last, give all odd-weight words including the three anchor bits. The last choice gives both parities, hence all $2^{15}$ words. With the anchors included, odd total weight corresponds to start 3940 modulo $22993\cdot5749$.

## Keeping the two controls fixed simultaneously

Write $L$ for the common modulus printed by the replay. Orient the choices at the all-negative designated word and let $S$ be its start residue. For each input bit let $h_i$ be the difference of start residues on toggling just that bit. CRT gives the start of every vertex as

$$
S+\sum_{i=1}^{15}e_i h_i\pmod L,\qquad e_i\in\{0,1\}.
$$

The [single-position check](../../code/verify/pr93_orbit/verify_single_flip.py) verifies the entire equality table. At center zero the five reference parameters are $-40/9,0,0,-40/9,34440/34969$. The two control rows are `+++++` and `++++-`, with strict inequalities. Choose positive lifts of $D$ and each $h_i$ modulo $L$ with real phases sufficiently close to zero that all sums remain inside the same continuity neighborhoods. This works by irrationality of $L\omega$, since only finitely many sums occur. Take $D>8$ and each lift $h_i$ larger than the sum of the preceding lifts plus $2D+8$ to separate blocks. Infinitely many starts $m\equiv S\bmod L$ have phase sufficiently close to zero. The same controls then hold at all vertices and in all three rows simultaneously. Printed residues alone need not meet these real conditions.

**Conditional.** If $W$ is eventually negative, then on all sufficiently late such configurations $C_{\rm rem}=-C_{\rm des}$ pointwise, since $\widetilde W=+1$. Every remaining word is required at its specified vertex. Equivalently a single mismatch gives a positive original sign. No mismatch at arbitrarily late starts has been proved.

## A single changed position

The invertible binary matrix of differences determines a unique input change for each one-position output change. The respective Hamming weights, in row order, are

$$
(7,11,7,9,5,\quad6,11,9,7,9,\quad6,10,6,12,8).
$$

The unique minimum within this construction changes $m+5$, using 22993, 41057, 47657, 49697 and 131561. Let $H$ be the sum of the five corresponding lifted shifts. Holding these input bits at zero and varying the other ten gives 1,024 parallel pairs of blocks with that same displacement. At the changed position $k$,

$$
W_k W_{k+H}=V_k V_{k+H}=-C_{\rm rem}(k)C_{\rm rem}(k+H).
$$

At the other fourteen positions the minus becomes a plus. These are unconditional identities on the constructed real returns. The equalities follow by multiplying the two fixed-control decompositions.

## Translation by 2P

Now use the designated bit alone, without real restrictions. Put $\delta(n)=b(n)\oplus b(n+H)$ for odd $n$. For each split prime with eligible residues $E_p$ modulo $r_p$, its change residues are $E_p\mathbin{\triangle}(E_p-H)$. Exactly five components survive. The [translation verifier](../../code/verify/pr93_orbit/verify_orbit_translation.py) computes them and compares every residue with the table used by the 64-bit replay.

| Prime | Period | Number of change residues |
|---:|---:|---:|
| 22993 | 5749 | 8 |
| 41057 | 10273 | 2 |
| 47657 | 11927 | 2 |
| 49697 | 12473 | 2 |
| 131561 | 32999 | 4 |

Each component is nonconstant of prime period, and stepping by two permutes the residues. A period of the XOR, multiplied by the four other periods, must preserve the remaining component. Hence every component period divides the XOR period. The least period in steps of two is their product **289929574115403092333**. Distinguishing all phases of this particular periodic word takes 68 bits, since two identical infinite continuations would give a shorter period.

Sample $\delta$ on the fifteen positions, moving the center by $2P$ per step. From $S$ the sole bit in the first row moves from column five to column one at steps 0 through 4. All bits vanish at steps 5 through 1224. At step 1225 only row two, column five is set. From center zero, steps 0 through 741 vanish and step 742 sets just row two, column five. Thus shifting a finite window discards information about later entries.

**Observed on the archived sample**, subject to the factor assumptions in the [index](README.md), the words at $1,3,5,7,9$ are

| Sign | Word |
|---|---|
| $\widetilde W$ | `+++-+` |
| $\widetilde V$ | `++--+` |
| $W$ | `+--++` |
| $V$ | `+-+++` |
| $C$ | `+---+` |
| $C_{\rm des}$ | `++-++` |
| $C_{\rm rem}$ | `+-+-+` |

The period calculation concerns $\delta$ only. It imposes no period on $C_{\rm rem}$ or the full root numbers.
