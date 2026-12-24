# Prime cancellation with a fixed ruler phase

PR #93. AI-assisted with ChatGPT (GPT-6). **Proof given, independent human review pending.** The finite certificates are unconditional. The arbitrary-window and mean-count results assume the [Lang–Trotter primitive-point density prediction](ruler_isogeny.md) for $J':Y^2=X^3+4X^2-4X$ and $R=(2,4)$. The full sign problem remains open.

For the [odd orbit](README.md) let $W_D(n)=(-1)^{|\mathcal A_n\cap D|}$ for a prime set $D$, where $\mathcal A_n$ is the set of distinct eligible primes. Every prime used below is $5\bmod8$. Such a prime contributes the same factor to $W$ and the correction $C$, independently of valuation. Its contribution cancels in the vertical product $WV$. The question here is cancellation among primes in a single sign or its horizontal change.

## Exact gap-two law for two extra primes

On the [twelve-position progression](ruler_extension.md) $n_j=A+4Uj$, fix **any** phase $j\bmod4096$. This fixes the signs from the old set $S$ at every position. Take $D=\{49109,52973\}$. The exact frequencies for $(W_D(n_j),W_D(n_j+2))$ within that phase are the following counts divided by $40\,669\,637$.

| Pair | Count |
|---|---:|
| $++$ | 40,644,119 |
| $-+$ | 12,758 |
| $+-$ | 12,758 |
| $--$ | 2 |

Indeed the two periods of $P$ are $4u,4v$ with $u=6163$, $v=6599$. For the first prime the odd eligible indices modulo $4u$ are $\pm3063$, and for the second they are $\pm6943$ modulo $4v$. Each prime individually has one class for a hit at each position and no simultaneous hit. Its counts are $(u-2,1,1,0)$ or $(v-2,1,1,0)$. The two odd moduli are coprime to each other and to $4096U$. Multiplying signs by the Chinese remainder theorem gives the four counts $((u-2)(v-2)+2,u+v-4,u+v-4,2)$ above. In particular the horizontal sign of these two primes is negative with frequency $25516/40669637$.

For example, if $W_n$ were eventually negative, the product over all primes outside $S\cup D$ would have to equal $-W_S W_D$ at each position. After multiplying that residual pair by the fixed pair $-W_S$, it would have exactly the displayed distribution and would have to match the designated pair **class by class**. Agreement of the frequencies alone is weaker.

## All added words at each of the 4096 phases

Use the twelve offsets in the previous table of [ruler witnesses](ruler_extension.md), in order. Assign them the following new primes in the same order.

$$
49109,\ 52973,\ 58477,\ 61949,\ 77029,\ 82373,\ 
107741,\ 110261,\ 117413,\ 126173,\ 134989,\ 207869.
$$

The [verifier](../../code/verify/pr93_orbit/verify_prime_cancellation.py) walks each complete orbit modulo its prime. For each period $4u_i$ it finds two classes of $j\bmod u_i$. One has no sextic hit at any of the twelve positions. The other has one eligible hit at the assigned position and no other hit. The $u_i$ are odd, pairwise coprime and coprime to $U$. The [transcript](../data/pr93_orbit_replay.txt) gives the actual classes. The code checks every combined mask against the complete hit tables. Each of the 4096 constructed residues modulo $\prod u_i$ lifts uniquely to each phase modulo 4096, giving **16,777,216 distinct joint classes**. These are witnesses, without a claim that they exhaust all classes.

At each phase the additional signs can therefore equal the old vector, giving twelve positive combined signs, or its negative, giving twelve negative combined signs, or any other vector. This is true for both truncated products $W$ and $C$. There are 4096 added words per phase. The old phase itself has only 13 different ruler outputs.

## A family avoiding any prescribed period factors

Assume $\operatorname{dens}(\mathcal P)=\inf_T\operatorname{dens}(\mathcal P_T)$ with the primitive and finite-test sets of the [isogeny argument](ruler_isogeny.md). For **every** positive integer $M$ there is a family of positive prime density $\eta_M$ with

$$
p\equiv5\pmod8,\qquad r_p=\operatorname{ord}_p(P)=4u_p,\qquad
u_p\ \text{odd},\quad (u_p,M)=1,
$$

and an odd eligible hit. In particular there are eligible hits in both odd classes modulo four by negation.

**Proof.** Use a different starting prime from the high-level construction. The finite check gives

$$
p_0=4637,\quad N=\#J'(\mathbb F_{p_0})=4568=8\cdot571,\quad
\operatorname{ord}(R)=N,\quad \operatorname{ord}(P)=2284,
$$

$$
543P=(1948,3794),\qquad t=2690.
$$

This point passes the sextic and eligibility tests, and the square tests on $x,x-1-i,x-1+i$ are $+,-,-$. Match the Frobenius class of $p_0$ in the compositum of the field $K$ from the isogeny argument and the field of $J'[16]$. This gives a positive-density finite condition, preserving the target and $p\bmod8$. It fixes $N\bmod16$ through $\det(I-\mathrm{Frob}_p)$, so $v_2(N)=3$. The odd primes in $S_0=\{2,3,5,7,11,13,23\}$ do not divide $N$, since the class fixes $N$ modulo each of them. The 2-primary test passes as in the isogeny argument.

For every $\ell\mid M$ outside $S_0$ require that the linear action on $J'[\ell]$ have no eigenvalue 1. This excludes $\ell\mid N$ and has positive proportion, as witnessed by $-I$. These finitely many conditions are independent of the fixed field and of one another by the disjointness argument there. They replace finitely many factors in the positive product of [finite primitivity proportions](primitive_window.md) by positive factors. Thus the finite-test limit inside our conditions is positive. The difference between any finite primitivity test and actual primitivity inside these fixed conditions is bounded by the corresponding global difference. The assumed density equality therefore gives the same positive density for actual primitive primes inside the conditions.

At these primes $\langle P\rangle=\psi J'(\mathbb F_p)$ has order $N/2$, and the target is an odd multiple of $P$ by the square tests. Hence $u_p=N/8$ has all the asserted properties. In particular it grows without bound by Hasse's estimate. This uses the density equality for one pair, with no separate conjecture about independence of the signs.

## Arbitrary finite windows under the same hypothesis

Fix distinct even offsets $h_1,\ldots,h_k$, a progression of odd starts and any bound on primes already considered. One can choose **one fixed set of $k$ further primes** above the bound whose eligible sign vector at $n+h_i$ takes all $2^k$ values on subprogressions. The same holds for their correction vector. Any fixed finite earlier eligible signs can be held constant first by refining the progression modulo their periods. To fix finitely many valuation-dependent corrections as well, take a valid start and preserve each finite valuation by reduction modulo a sufficiently high power of the prime. These are finite congruences on the orbit. A prescribed nonempty open real phase interval can still be visited with positive density in each resulting progression by irrational rotation.

**Proof.** Refine the progression to fix $n\bmod4$ and call its modulus $M$. Discard the finite set of [possible common divisors at distinct translates](reused_prime_patterns.md). Choose the primes successively from the family above, adjoining previously chosen odd period parts to $M$ in the coprimality requirement and taking $u_p>12k$. For a hit at slot $i$, choose the sign of an odd eligible residue $a$ so $n+h_i\equiv\pm a\bmod4u_p$ is compatible modulo four. No other slot can then have a sextic hit at this prime. For no hit, at most $12k$ of the $u_p$ available residues are forbidden, since a sextic root gives at most two points. Combine the choices by the Chinese remainder theorem on the odd parts. Each word occurs on a progression of relative density at least $1/\prod_i u_{p_i}$ inside the refined progression. One can repeat with any finite number of fresh primes per slot. This is freedom to prescribe the finite signs, with no equal-frequency assertion.

## A divergent mean and the remaining parity question

For starts $n=a+Mj$ with $4\mid M$ and $a$ odd, consider the first $H$ positive starts. In the family above each prime hits a given slot at least $\lfloor H/u_p\rfloor$ times. For distinct slots we may again discard the finitely many possible common divisors. Write $D_H$ for the remaining family primes through $H$. Then

$$
\frac1H\sum_{j=1}^H|\mathcal A_{a+Mj+h_i}\cap D_H|
\ \ge\ \sum_{p\in D_H}\frac1{u_p}-\frac{\pi(H)}{H}
=(8\eta_M+o(1))\log\log H .
$$

Here choose the representative $a$ and the initial index so the slots are positive, or shift the start by a fixed amount. The last step follows by partial summation from prime density and $u_p=(p+1+O(\sqrt p))/8$. In particular the mean number of distinct eligible primes in the gap-two symmetric difference diverges, with twice this lower bound for its two disjoint contributions. Any fixed finite exclusions leave the conclusion unchanged.

Write $W=A B E$ positionwise for the fixed old signs, the chosen new signs and the remaining product. Eventual negativity would require $E=-AB$ on every sufficiently late member of every constructed class. Thus even after fixing any earlier finite observations, the remaining product after also removing the selected primes would have to supply all $2^k$ words in their prescribed places. The selected set depends on the window. Neither this statement nor the divergent count controls the parity of the full product. A proof of infinitely many failures of that required equality is still missing.
