# Gap-two control and the correction error

PR #93. AI-assisted with ChatGPT (GPT-6). **Proof given, independent human review pending.** The finite word and progression results do not use Lang–Trotter. The occurrence of infinitely many successful tests for the unrestricted tail is open.

## The error recurrence

Use the [original odd orbit](README.md), $n=2j+1$. Put $g_j=\widetilde W_n$ and factor the common correction $C_n=K_j H_j$, with $K$ the product of the correction factors through $B$ and $H$ the product over larger primes. These include inert odd-valuation bits. They differ from the [eligible-prime factors](tail_recurrence.md). Put

$$
x_j=[g_j=-1],\quad k_j=[K_j=-1],\quad h_j=[H_j=-1],\quad
e_j=[W_n=+1].
$$

Use bits modulo two, with $\Delta a_j=a_j+a_{j+1}$. The target state $e=0$ means negative original sign. From $W_n=g_j K_j H_j$,

$$
e_j=1+x_j+k_j+h_j,\qquad
e_{j+1}=e_j+\underbrace{(\Delta x_j+\Delta k_j)}_{\text{required tail change}}+\underbrace{\Delta h_j}_{\text{actual tail change}}.
$$

Thus each mismatch toggles the state. A match preserves either state. A single absolute sign initializes the state. A nonzero mismatch already certifies both signs at the two endpoints. This is an exact error equation. It supplies no autonomous evolution law for the unknown input. The companion shares $K_jH_j$ so the vertical product removes that input.

## A shortest phase-independent separation test

Let $\mathcal D_m$ be the set of $m$ consecutive changes of the uncorrected original on odd indices. By the [gap-two exclusion](../uncorrected_gap_two.md) the ones of $x$ are isolated. The [rotation](../odd_negative_returns.md) gives the stronger restrictions below.

* Three edges permit every word except `010` and `101`. The word `111` has both vertex realizations `0101` and `1010`.
* Four edges uniquely determine the five reference bits. Complementary candidates could both have isolated ones only by alternating, and `10101` as a vertex word would give two successive step-two returns. Those returns cannot repeat since the interval of length $\ell$ cannot contain displacements $0,u,2u$ for $u=4\omega-1$.
* The five-edge set is

$$
\mathcal D_5=\{00000,00001,00011,00110,00111,01100,
01111,10000,10001,11000,11100,11110\}.
$$

Write $+$ for the set of pairwise XORs. The [verifier](../../code/verify/pr93_orbit/verify_gap_two_loop.py) gives

$$
\mathcal D_m+\mathcal D_m=\mathbb F_2^m\quad(1\le m\le4),
\qquad
\mathcal D_5+\mathcal D_5=\mathbb F_2^5\setminus\{10101\}.
$$

This establishes minimality for separating two arbitrary control words with one fixed XOR mask. In particular, on a six-position block with $\Delta k=10101$, the tail changes needed to keep the original sign constant belong to

$$
10101+\mathcal D_5=\{00100,00101,01001,01011,01101,10010,
10011,10100,10101,10110,11001,11010\}.
$$

This set is disjoint from $\mathcal D_5$. Hence any tail word in $\mathcal D_5$ forces a sign change regardless of real phase. The same is true for any word outside the displayed twelve. A tail word inside the twelve still has to match the specific phase. Infinitely many failures of that match give infinitely many original signs of each kind.

**Verification of the language.** Translate the negative arc to $[0,\ell)$ and let the step be $\alpha=2\omega$. For $m+1$ vertices sort the endpoints $-i\alpha,\ell-i\alpha\bmod1$ for $0\le i\le m$. Outward-rounded bounds for the integrals, using the substitution in the [earlier verifier](../../scripts/verify_odd_negative_returns.py), separate all endpoints used here. The finite words are constant on the intervening arcs and every arc is visited on every arithmetic progression. Evaluating at interior points and taking differences gives precisely the displayed sets. Individual samples do not establish the exclusions.

**Existing sample.** At indices $1,3,5,7,9$ the [archived data](../data/pr93_orbit_replay.txt), assuming the listed large primalities, give $x=00010$, positive-correction bits $10001$ and $e=10011$. The full correction changes `1001` pass both three-edge tests but fail the four-edge test. Their XOR with the reference changes `0011` is `1010`, correctly locating the sign changes at $1\to3$ and $5\to7$.

## Producing the mask with the first four active primes

Take $B=467$. For every nonnegative integer $s$ start at

$$
n=172831+19033609371972s.
$$

The only primes through 467 hitting the odd sextic are the four below, by exhaustive modular walks. In the six positions $n+2j$, $0\le j\le5$, the following holds.

| Prime | Order | Offset from $n$ | Eligibility | Correction |
|---:|---:|---:|---|---|
| 83 | 39 | none | — | none |
| 197 | 92 | 4 | eligible | negative |
| 307 | 163 | 2 | ineligible, valuation one | negative |
| 467 | 227 | 10 | ineligible, valuation one | negative |

Indeed at $s=0$ the modular checks give exactly these hits. The step is the lcm of $39,92,163\cdot307,227\cdot467$. The last two factors preserve reduction modulo the corresponding prime squares, since the kernel of reduction from $p^2$ to $p$ has exponent $p$. Thus $k=011001$ and $\Delta k=10101$ throughout. The remaining product $H$ includes every correction prime above 467.

More generally an explicit subset of these starts has density among odd indices

$$
\frac{3213}{39\cdot83}\cdot 2\cdot6\cdot\frac2{46}
\cdot\frac{4\cdot306}{163\cdot307}
\cdot\frac{2\cdot466}{227\cdot467}
=\frac{14661150336}{131649131489473}>0.000111.
$$

At 83 the verifier counts classes with all hits absent or of valuation one and eligible, hence no correction. Choose either complementary vertex mask with three ones and assign the three remaining primes bijectively to those slots. The possible residues at each prime have no other hit within five steps on either side. At each ineligible residue used for 307 and 467 exactly one lift has valuation at least two. The other lifts give the desired correction. The four moduli in the odd-index variable are pairwise coprime, and the assignments are disjoint. This is a lower bound on the frequency of the test, not its success rate.

## The larger ordinary cutoffs

For $238373\le B\le316188$ the [fifteen-prime construction](tail_recurrence.md) also works for **correction** bits on a suitable progression inside every ruler phase. Two checks are needed because an inert prime can enter through an ineligible hit and its valuation.

1. Repeating the Hasse scan with all inert hits included leaves the same fifteen unique period factors $u$. In particular all other relevant reduction orders are coprime to the product of the $u$.
2. A valuation modulus may also involve powers of the prime itself. Of the fifteen selected $u$, the only inert $u$ having any odd hit is $16931$, of order $8499$ and with two hit residues. In each fixed ruler phase the number of reachable residues modulo 8499 exceeds $30\cdot2$. Refine the phase to avoid this prime at all thirty positions. This imposes no condition on the fifteen independent coordinates. At the other inert primes freeze the finite valuations by sufficiently high powers, which are now coprime to all selected coordinates.

Thus all 29-edge words occur for $\Delta k$ with these cutoffs. There are only 60 possible reference words of this length, with weights from 10 to 14. In particular on an all-one $\Delta k$ block a constant original sign requires between 15 and 19 changes of $H$. Even 14 or fewer changes suffice to force both original signs in the block.

## A quantitative bound for the error input

For every fixed finite $B$, $\Delta k$ is independent of the real rotation phase in natural density. To justify this for inert valuations, reduce the orbit at each relevant prime modulo its order and increasing powers of the prime. On a fixed order class the formal logarithm parameterizes the remaining orbit by an affine function of a $p$-adic integer with nonzero slope, since $P$ is nontorsion. Each of the finitely many sextic targets has at most one preimage on that class. Thus the unresolved neighborhoods of exact zeros have density tending to zero. Off those neighborhoods the bits are locally constant, and finite congruence data are independent of the real phase by irrational rotation on each progression. This argument also works after fixing a ruler phase.

Let $b$ be the density of ones of $\Delta k$, and let $d_N(f)$ count the fraction of ones of $f$ among the first $N$ starts. The reference change density is $2\ell$ by exclusion. Therefore

$$
\liminf_N\big(d_N(\Delta e)+d_N(\Delta h)\big)
\ge 2\ell+(1-4\ell)b.
$$

This is the frequency of the required input, using $\Delta e+\Delta h=\Delta x+\Delta k$. In the larger cutoff range, omit the coordinate $u=16931$ from the independent choices and absorb its prime into the background. The other fourteen are independent of that entire background by the preceding verification and finite approximation. The same conditional sign calculation as for the eligible cutoff gives $b\ge0.00283969$. Using the stated arc enclosure yields a lower bound **strictly above 0.40823** for the displayed lower limit.

Thus an upper limit below 0.40823 for changes of the actual omitted correction on any one such cutoff would give positive lower density of both original signs. No such estimate has been proved. The 467 test instead needs only infinitely many individual violations, without estimating a mean.
