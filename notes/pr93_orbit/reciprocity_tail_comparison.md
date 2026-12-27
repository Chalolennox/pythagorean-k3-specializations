# How reciprocity changes the two-interval sum

PR #93. AI-assisted with ChatGPT. Proof supplied, independent review pending. The finite calculation was run with the [standard-library verifier](../../code/verify/pr93_orbit/verify_reciprocity_tails.py). The results concern exact character products along the odd branch. The original eligible-prime parity beyond a cutoff remains open.

## A formula for any fixed cutoff

Use the notation of [boundary reciprocity](boundary_reciprocity.md), [the inert tail](uncorrected_tail_moving_cutoff.md) and [the fitted quadratic calculation](quadratic_model_interval_calibration.md). For a specified sign J with a specified prime product let B_J be its factors through Y and write T_J=J B_J for the remaining factors. Put

$$
S_Y(J)=\Pr(T_J=-1\mid I_+)+\Pr(T_J=-1\mid I_-).
$$

All probabilities below are limiting odd-index frequencies, with Y fixed. Equivalent rewritings of the same tail preserve the answer. Replacing the prime product or the support used to define the cutoff can change it.

Suppose $J=D(z_n)P(n)$, where $z_n=\{n\omega\}$, D is a piecewise constant sign with finitely many jumps, and P is periodic. Put $m_J=\operatorname{Mean}_{odd}(P B_J)$ and let $\bar D_\pm$ be the averages of D on the two intervals. Then

$$
\boxed{S_Y(J)=1-m_J(\bar D_++\bar D_-)/2.}
$$

Indeed $T_J=D(PB_J)$. The product $PB_J$ is approximable in density by periodic signs. On each progression the real rotation is equidistributed, so its average factors from D on either interval. Use $1_{T_J=-1}=(1-T_J)/2$. For the boundary factors below, finite valuation truncation is justified just as for F. The primitive forms U,V at any fixed odd prime are units at a pole of t, and on the other residue discs their zeros are finite on the curve. The closure of each index class in the formal group has non-atomic Haar measure since P on the driver is nontorsion. Thus the exceptional sets of large valuation shrink to measure zero. The same formula holds on any fixed odd progression with its own arithmetic mean.

## Which laws force equality?

Take the canonical $I_-$ around zero of length $\ell$ and $I_+=I_-+8\omega$. Write $\rho=1/2+(8\omega-2-q(1/2))/\ell=0.50076666547\ldots$ as in the quadratic calculation. Set $L=(-1)^{[3\mid n]}$, $N=|F_n|$, $U=v-2u$, $V=-v-u$. The signs of U,V on $I_-$ are both positive. On $I_+$, V is negative everywhere and U is negative on fraction $\rho$. All products below are on odd indices. In the middle column use the prime support of the displayed denominator. In particular the reverse symbols factor over U or V with characters $-7$ and $-6$ respectively. At a product of signs use the product of their individual prefixes.

| Sign J | $S_Y(J)$ | Empty prefix |
|---|---|---|
| $G=(-1/N)=-\operatorname{sgn}F_n$ | $1$ | $1$ |
| $L=(A/N)$ | $1-\operatorname{Mean}(L B_L)$ | $2/3$ |
| $R_U=(F_n/\lvert U\rvert)=L\operatorname{sgn}U$ | $1-(1-\rho)\operatorname{Mean}(L B_U)$ | $1-(1-\rho)/3$ |
| $R_V=(F_n/\lvert V\rvert)=-L\operatorname{sgn}V$ | $1$ | $1$ |
| $R_U R_V=\widehat C$ | $1+\rho\operatorname{Mean}(B_U B_V)$ | $1+\rho$ |
| $G R_V$ | $1-\operatorname{Mean}(L B_G B_V)$ | $2/3$ |

Here $B_U,B_V$ denote prefixes of the two reversed symbols. The forward expressions $(U/N),(V/N)$ have the same full sign as $(A/N)$ but can have different prefixes. The pair $G,R_V$ each has sum one at every fixed cutoff. Their product equals L throughout the two intervals before truncation. This shows why multiplying the separate sums or postulating independence gives an incorrect joint calculation.

**A nonempty cutoff.** At Y=89 the sole nontrivial reversed-boundary prime on the odd branch is 89 in U. The walk gives order 23 and residues 3,20, with depth one and unit derivative. Thus $B_V=1$ and $\Pr(B_U=-1)=(2/23)(89/90)$ by the geometric odd-valuation law. Its mean is $857/1035$. Since the clocks $23\cdot89^k$ are prime to 3, the mean of $L B_U$ is $857/3105$. Hence

$$
S_{89}(R_U)=1-(1-\rho)857/3105,\qquad
S_{89}(R_V)=1,\qquad
S_{89}(R_U R_V)=1+\rho\,857/1035.
$$

These are approximately 0.86220838, 1, and 1.41464448. The third product represents the fitted quadratic correction. Its identification with the actual C is unproved.

## Joint realization of 25 tail bits

Fix **any finite $Y\ge14879$**. Use the five signs

$$
G,\quad L=(A/N),\quad J_{69}=(69/N),\quad R_U,\quad R_V
$$

at the five odd indices $m_i=n+2i$, $0\le i<5$, with the prime products specified above. On every nonempty open interval of starting phases, **all $2^{25}$ assignments of the five tails at the five positions occur with positive lower density among odd starts**. One can keep the whole ordered list of eligible prime sets through Y the same across these assignments. The construction uses different progression classes for different assignments. The lower densities need not be equal or uniform in Y.

Proof. Shrink the starting interval to a nonempty open subinterval avoiding all translated boundaries of the displayed real signs. Take $n=1\bmod240$. This fixes L and $J_{69}$ at each slot, the latter by $(69/N)=(F_n/3)(F_n/23)$ and the orders 3,10 as in [five_cutoff.md](five_cutoff.md). Thus all 25 complete signs are fixed. Prescribing the 25 prefix bits now prescribes the tails by an invertible translation over $\mathbb F_2$.

At each slot use the three F primes from the five-cutoff proof and two additional boundary primes. Each entry $(p,h)$ imposes $m_i=h\bmod r_p$, where $r_p$ is the order of P modulo p.

| Offset | F witnesses | U | V |
|---|---|---|---|
| 0 | (1483,50), (2267,59), (467,94) | (89,3) | (191,25) |
| 2 | (1747,229), (2339,567), (1811,77) | (769,6) | (4127,507) |
| 4 | (2131,388), (3083,665), (4003,995) | (2791,81) | (4799,585) |
| 6 | (2851,48), (3907,132), (5227,393) | (1151,7) | (14879,1831) |
| 8 | (4463,18), (3539,340), (5519,85) | (1951,409) | (7103,301) |

The verifier walks the complete subgroup for each prime. Each order's power of two divides 240 and the indicated residue agrees with $n=1\bmod240$ on that part. The numbers $p\,\operatorname{odd}(r_p)$ are pairwise coprime and prime to 240, with $p\nmid r_p$. Thus CRT leaves all selected p-adic digits free. In each case $x((r_p-1)P)-1$ is a nonzero multiple of p modulo $p^2$ and the ordinate reduces to $-1$. Adding P therefore gives formal depth one for $r_pP$. The hit ordinates and local derivatives are units. On each hit class the valuation is the distance valuation to a unique p-adic zero, up to the additive depth one in the free digit coordinate, by the formal translation argument in the inert-tail note. Either parity can be chosen arbitrarily close to the zero.

The three F switches at each position change the first three bits by
$$
([p\equiv3\bmod4], [p\text{ ineligible}], [(69/p)=-1]).
$$
These are 101,111,110 at the first four positions and 101,100,110 at the last. Each triple has rank three. Each U prime has $(-7/p)=-1$ and toggles only its own U bit. All V primes have $(-6/p)=-1$. For each V witness the hit at h is followed by another at $h+2$, and these valuations change together. Indeed $(r_p/2)P$ reduces to $T=(0,0)$ and $h=r_p/2-1$. The two exact lifts at the common zero are $T-P$ and $T+P$, which both have abscissa 2 and unit ordinate. In the formal neighborhood of $T-P$, the functions $x(Q)-2$ and $x(Q+2P)-2$ have the same simple zero, hence equal valuations. The five V columns are therefore $e_i+e_{i+1}$ for $i<4$ and $e_4$ for the last. This triangular matrix is invertible. The walk checks that no other F,U,V hits occur at the five slots for each chosen prime. The entire rank is 25.

Finally impose these 25 p-adic zeros provisionally in the profinite index space as in the finite-set argument of the five-cutoff note. For each other retained prime q and each slot, the exact zeros of F,U,V have empty interior in the remaining coordinates. One can vary the q coordinate arbitrarily deeply within its order class, moving through infinitely many distinct local points. Avoid the finite union of these closed zero sets, then freeze all other retained signs and eligibility data on a small cylinder. Move the 25 selected digits sufficiently deeply to choose their finite valuation parities. The selected F primes remain divisors with fixed eligibility, and the selected boundary primes remain absent from F. All these choices hold on ordinary progressions. Irrational rotation on each progression gives the required positive-density real returns. This proves the claim.

In particular, even after fixing the three sextic character tail words and the eligible sets through Y, both boundary words can still vary over all $2^{10}$ assignments. Equivalently the reversed boundary characters alone impose no deterministic restriction on those five-slot sextic character words. The unknown eligible parity **above** Y can still be correlated with any of them. No bound on the original correction sum follows solely from this joint support result.

Reproduction from the repository root with Python 3.10 or newer and assertions enabled: `python3 -B code/verify/pr93_orbit/verify_reciprocity_tails.py`. The exact run passed, including the Y=89 support check, 25 prime witnesses and binary rank. Full CI and independent review pending.
