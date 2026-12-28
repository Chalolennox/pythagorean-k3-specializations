# Five odd positions beyond a prime cutoff

PR #93. AI-assisted with ChatGPT (GPT-6). Proof given, independent human review pending. The congruences and parity reductions are unconditional given the linked original sign law. Eventual negativity is a hypothesis only where indicated. No all-prime recurrence or rank claim.

## What is forced

For **every fixed $Y\ge5519$** there is an infinite arithmetic progression of starts $n\equiv1\bmod12$ on the original $nP$ branch with the following properties at $n,n+2,n+4,n+6,n+8$.

* The correction through $Y$ is `01110` in negative-sign bits.
* At every position an odd number of primes above $Y$ have odd valuation and $(69/p)=-1$.
* At every position the actual root number is $(-1)^d$, where $d$ counts the primes above $Y$ of odd valuation with $(69/p)=+1$, together with the eligible primes above $Y$ of positive even valuation.

These two populations are disjoint. If all five original signs are negative, every position must therefore have at least two distinct primes above $Y$, one in each population. This counts at least ten prime-position incidences. For all sufficiently large $Y$ they are ten distinct primes, by the four nonzero lag resultants in [gap-two returns](gap_two_returns.md). A sufficient explicit threshold for ten distinct primes is $Y\ge 2^{2970}$, since the [gap-two verifier](../../code/verify/pr93_orbit/verify_gap_two_returns.py) bounds the bit lengths of the four absolute resultants by 263, 817, 1715 and 2970 respectively. This deliberately coarse bound requires no factorization.

**Separate starting classes.** The aligned construction above has $n\equiv1\bmod12$. The worked cutoffs 1483 and 3541 below use the [sparse progression](../original_sparse_cutoff_largest_prime_compensation.md) with $n\equiv11\bmod12$. For $Y\ge5519$ the construction also gives the three stated properties on a refinement of this second class. The two phase conditions are alternatives.

## Notation and the two bits needed for a positive sign

Use the [original normalization](../original_sextic_symmetric_difference_parity_carrier.md). At an odd index $m$, put $e_p=v_p(F_m)$ for the primitive homogeneous sextic. Count only primes $p\ge5$ with $e_p>0$. The orbit avoids 23 at odd indices. Eligibility means $(2uv(v^2-u^2)/p)=+1$ for $t_m=u/v$. Use bits in $\mathbb F_2$, with 1 for a negative sign. Define

* $A$ as the parity of the distinct eligible primes,
* $I$ as the parity of primes $p\equiv3\bmod4$ with $e_p$ odd,
* $N$ as the parity of the ineligible primes with $e_p$ odd,
* $B$ as the parity of primes with $(69/p)=-1$ and $e_p$ odd.

A subscript $\le Y$ or $>Y$ restricts the count. Thus $W_m=(-1)^A$, $G_m=(-1)^I$ and $c=A+I$ is the full correction bit. Write $c_{\le Y}=A_{\le Y}+I_{\le Y}$. On the [five-bit pattern](period_six_match.md), **only the two outer zero bits are needed**. The negative arc for $G$ has length $\ell<\|8\omega\|$, so the two outer $G$ signs cannot both be negative. Whenever $c_{\le Y}$ is `01110`, it suffices for the two outer $c_{>Y}$ bits to vanish. The middle three bits of the full correction may be arbitrary.

The distinction between $A_{>Y}$ and $c_{>Y}$ matters. The sparse cutoff proof counts $A_{>Y}$, while $c_{>Y}=A_{>Y}+I+I_{\le Y}$. This is the conversion used below.

## A single progression at 1483 and 3541

Take $M=65079936171330232152$ and $n=23+Mk$ with $k\equiv215\bmod761$. This is the first seed of the sparse proof. It has $n\equiv11\bmod12$, so we are reproducing the five-bit word here without imposing the initial oscillator phase. The [verifier](../../code/verify/pr93_orbit/verify_five_cutoff.py) constructs a subprogression with the following complete prime powers through 3541. Superscripts are exact valuations.

| Offset | Eligible | Ineligible |
|---:|---|---|
| 0 | $83,1483$ | $307^2,2477$ |
| 2 | none | $467$ |
| 4 | $83^2,2131$ | none |
| 6 | none | $1283$ |
| 8 | none | $2089$ |

The verifier enumerates the reduction orbit at every prime from 5 through 3541. It starts by imposing $n$ congruent to $50,92,306,142,384,1167$ modulo $761,227,635,527,1031,1192$ respectively, and then freezes all hit classes. For exact valuation $e$ it checks the homogeneous sextic modulo $p^{e+1}$ and includes $r_p p^e$ in the step, where $r_p$ is the reduction order of $P$. Translation by this step preserves the point modulo $p^{e+1}$ by the formal group. The [replay](../data/pr93_orbit_replay.txt) prints the full start and step. No large orbit factorization is used.

| $Y$ | $A_{\le Y}$ | $I_{\le Y}$ | $N_{\le Y}$ | $c_{\le Y}$ | $A_{>Y}$ required for five negative signs |
|---:|---|---|---|---|---|
| 1483 | 00100 | 01010 | 01010 | 01110 | 11011 |
| 3541 | 00000 | 01110 | 11011 | 01110 | 11111 |

The eligible inert prime 2131 at offset four flips $A$ and $I$ together. The other added primes 2477 and 2089 are ineligible and split modulo four. All three leave the correction unchanged. The last column follows from $A=11111$. **Any departure from the indicated eligible tail word gives an actual positive sign.** The two requirements are equivalent on this progression after including the intervening primes.

The [Jacobi identity](gap_two_returns.md) gives $(-1)^N=(3/|F_m|)$, so $N=[3\mid m]$ on odd indices. Indeed $F_m\equiv-1\bmod4$, and $F_m\equiv1\bmod3$ at multiples of three and $-1\bmod3$ otherwise. Reciprocity gives $(3/|F_m|)=-(F_m/3)$. Here $N=00100$, hence $N_{>3541}=11111$ unconditionally. Five negative signs would require an eligible prime as well as an odd-valuation ineligible prime beyond 3541 at each position.

There is also an exact real restriction. For $0.31<\{n\omega\}<0.32$ the five $I$ bits are $01010$, as checked by rational enclosures. This interval occurs with relative density $1/100$ on the progression by irrational rotation. On it $I_{>1483}=00000$ and $I_{>3541}=00100$. Thus at either cutoff the two outer correction tails are precisely the two outer eligible tails. The [odd negative arc](../odd_negative_returns.md) misses both endpoints here. Even one even eligible count above the cutoff at an endpoint gives a positive original sign on this interval.


## Simultaneous control for an arbitrary finite cutoff

Keep $Y\ge5519$ fixed. The three quantities we can prescribe independently at each position are

$$
\left(c_{\le Y},\quad A_{\le Y}+N_{\le Y},\quad B_{\le Y}\right).
$$

First fix $n\equiv1\bmod 5M$ for the aligned version, or $n\equiv23\bmod 5M$ for the sparse version. Both $N$ and $B$ are then fixed at each slot. For $B$, quadratic reciprocity gives $(-1)^B=(69/|F_m|)=(F_m/3)(F_m/23)$. The sextic is a unit at 3 and 23 along the odd branch. The orders of $P$ at these primes are 3 and 10, and changing primitive local coordinates scales the sextic by a sixth power. The two characters are therefore fixed modulo 30.

The following entries give $(p,h)$ at each offset $i$. Prescribe $n+i\equiv h\bmod r_p$. Each selected prime hits only its assigned position, as verified by the complete walk.

| $i$ | First | Second | Third |
|---:|---|---|---|
| 0 | $(1483,50)$ | $(2267,59)$ | $(467,94)$ |
| 2 | $(1747,229)$ | $(2339,567)$ | $(1811,77)$ |
| 4 | $(2131,388)$ | $(3083,665)$ | $(4003,995)$ |
| 6 | $(2851,48)$ | $(3907,132)$ | $(5227,393)$ |
| 8 | $(4463,18)$ | $(3539,340)$ | $(5519,85)$ |

The integers $p r_p$ are pairwise coprime, prime to $5M$, and $p\nmid r_p$ for each selected prime. In the sparse version $n\equiv50\bmod761$ gives $k\equiv215\bmod761$ as required. At each hit, $F(t_h)$ and $F(t_{h+r_p})$ differ modulo $p^2$. Thus the [formal lifting argument](../horizontal_regular_square_lift_tail.md) gives one simple zero in the free $p$-adic digit coordinate and allows either valuation parity arbitrarily close to that zero. Eligibility stays fixed.

For clarity, the [finite-set argument](../untwisted_256.md) permits imposing these choices even if additional primes through $Y$ have orders involving the selected primes. In the profinite integers put the fifteen selected coordinates at their respective zeros and hold the indicated order classes fixed. For any other retained prime $q$, each exact zero condition has empty interior in the remaining coordinates. Indeed one can still vary the $q$-coordinate arbitrarily deeply, preserving the order class modulo $r_q$, through infinitely many distinct points by the nontorsion formal translation. There are only finitely many sextic zeros. Within any open cylinder satisfying the earlier requirements, the free q-coordinate still contains an open ball. Shrink it to avoid this finite zero set, preserving previously imposed conditions. Repeat for the finitely many other primes, then freeze the other retained factors on a small cylinder. Now vary the selected digits more deeply to choose finite valuations. All conditions are then realized on ordinary arithmetic progressions.

Changing valuation parity at a selected hit changes our triple by
$$
\left([p\equiv3\bmod4],\ [p\text{ ineligible}],\ [(69/p)=-1]\right).
$$
At each of the first four positions the three vectors are $101,111,110$. At the last they are $101,100,110$. Both triples span $\mathbb F_2^3$, so the fifteen choices give all $2^{15}$ specifications. This argument does not prescribe $A_{\le Y}$ individually.

Choose $c_{\le Y}=01110$ and, at every position, prescribe
$$
A_{\le Y}+N_{\le Y}=1+N,\qquad B_{\le Y}=1+B .
$$
This forces $A_{\le Y}+N_{>Y}=1$ and $B_{>Y}=1$. Define $d$ modulo two by counting

1. primes $p>Y$ with $e_p$ odd and $(69/p)=+1$,
2. primes $p>Y$ with $e_p>0$ even and eligibility $+1$.

The first group is the completely split cubic population at odd valuation, since the cubic has a root and discriminant $3^9\cdot23$. The second group retains the even-valuation correction. Counting each distinct eligible prime once gives the identity
$$
A_{>Y}+N_{>Y}=B_{>Y}+d,\qquad
A=A_{\le Y}+N_{>Y}+B_{>Y}+d=d.
$$
This gives the three properties on each choice of starting class. On the same real interval as before, the full correction word is exactly $01110$ if and only if the five $d$ bits are $00100$. More generally, any $d$ bit equal to zero suffices for a positive sign.

## Quantifiers and remaining issue

For any fixed cutoff in the theorem one can force the first population to have odd size on an entire progression. The proof gives no control of the parity of the second population above that cutoff. The progression depends on $Y$. Taking $Y$ larger than every divisor of a previously chosen block changes the block where the proof applies.

One can nevertheless iterate the result. Choose each new cutoff larger than the previous sextic supports and the absolute nonzero resultants for lags 2, 4, 6 and 8. Then choose a later block on the new progression, with the real interval restriction if desired. The above-cutoff supports are disjoint across positions and across the chosen blocks. Under eventual negativity every sufficiently late block must supply at least ten distinct new primes, five from each population. Arbitrarily late failure of that second odd parity at even one position would prove positive-sign infinitude. Disjointness alone gives no such failure.
