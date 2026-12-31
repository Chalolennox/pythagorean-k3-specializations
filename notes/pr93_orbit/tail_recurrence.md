# Gap-two parity at ordinary prime cutoffs

PR #93. AI-assisted with ChatGPT (GPT-6). **Proof given, independent human review pending.** The finite calculation and the two-cutoff inequalities are unconditional. The positive-density assertion uses the primitive-point conjecture. Infinitude of positive original signs remains open.

On the [odd orbit](README.md) write $n=2j+1$. Let $b_B(j)$ count distinct eligible primes through $B$ in $F_n$, modulo two. Let $t_B(j)$ count **all** remaining eligible primes modulo two, and let $w=b_B+t_B$ over $\mathbb F_2$. Then $W_{2j+1}=(-1)^{w(j)}$. Write $\Delta f(j)=f(j)+f(j+1)$ for the change bit at gap two. Thus $\Delta w$ is the parity of the eligible symmetric difference, and

$$
\Delta t_B=\Delta w+\Delta b_B.
$$

This note concerns the original eligible sign. Inert valuation bits in the [correction cutoff](../untwisted_256.md) behave differently.

## What holds throughout a whole interval of cutoffs

For every integer $238373\le B\le316188$ the following results hold.

* The complete product through $B$ realizes all $2^{29}=536870912$ possible length-29 words of $\Delta b_B$ on arithmetic progressions. Each word occurs even within **each fixed phase** of the [4096-phase ruler](ruler_extension.md).
* The density of ones of $\Delta b_B$ lies between $\rho$ and $1-\rho$, where $\rho=0.00307460712794\ldots$. The same bounds hold at each ruler phase.
* On the full odd sequence, indexed by $j$, the least period of $\Delta b_B$ is a multiple of $2U_*$, where $2U_*>5.02\cdot10^{62}$. Its eventual binary linear recurrence order is at least 498812.

If the original sign is eventually constant, of either sign, all three conclusions apply to the actual remaining bits $\Delta t_B$, since they must then equal $\Delta b_B$ eventually. More generally, if $d_H(f)$ is the fraction of ones over the first $H$ indices, then

$$
\liminf_{H\to\infty}\left(d_H(\Delta w)+d_H(\Delta t_B)\right)\ge \rho.
$$

This follows from the bit identity. An upper limit below $\rho$ for the tail change frequency at just one such cutoff would give positive lower density of both original signs, since each change touches a vertex of each sign and each vertex belongs to at most two edges.

### Certifying the period factors

For the fifteen rows $(p,u)$ of the [verifier](../../code/verify/pr93_orbit/verify_tail_recurrence.py), $u$ is a distinct odd prime and $r_p=\operatorname{ord}_p(P)=4u$. Set $U_*=\prod u$. For every row, $p$ is the **only** prime through 316188 with an odd eligible hit and order divisible by $u$. The [transcript](../data/pr93_orbit_replay.txt) records the periods via $u$ and the eligible hits.

Here is why the scan is exhaustive. If $u\mid r_q$ for a prime $q\ge5$, the rational point of order two implies $2u\mid\#J(\mathbb F_q)$. The Hasse interval contains at most one such multiple $2um$ throughout this scan. Discard $q$ when none exists, when $[2um]P\ne O$, or when $[2m]P=O$ since $m<u$. Walk the remaining finite orbits completely and test every odd sextic hit for eligibility. No assumptions about unsampled primes or the large integer factorizations of $F_n$ enter this verification.

### From fifteen independent choices to twenty-nine edges

Fix either start modulo four. For each selected prime the verifier enumerates the possible incidences in the 30 slots $n,n+2,\ldots,n+58$ as $n$ varies by multiples of four modulo $4u$. There is a class hitting none and, for each slot, a class hitting only that slot. Each slot is hit in exactly $|H_p|/2$ classes, where $H_p$ denotes the eligible residues modulo $4u$.

First fix all other active contributions through $B$ by congruences on $n$ modulo their orders. The common modulus, including four, is coprime to $U_*$. The same holds after fixing a ruler phase since the verifier checks $\gcd(U_*,68877947 L)=1$ with $L$ from the ruler construction. Start in the desired phase before freezing the other contributions. The Chinese remainder theorem now allows all fifteen choices independently.

Any prescribed 29 edge bits have two complementary solutions on 30 vertices. From the frozen background, one solution requires at most fifteen vertex flips. Assign those flips to distinct selected primes and leave the others inactive. This proves the word assertion with a fixed ordinary cutoff. It also gives a lower density of at least $1/U_*$ per word within each phase, by conditioning on each possible background separately.

For the first edge, prime $p$ changes its bit in $|H_p|$ of the $u$ classes by the same disjointness. Its mean sign is $1-2|H_p|/u$. The fifteen signs are independent under uniform sampling of the CRT classes. The fixed background may reverse their product, so the smaller of the two conditional edge frequencies is exactly

$$
\rho=\frac{1-\prod_{(p,u)}(1-2|H_p|/u)}2.
$$

The lower bound survives averaging over the background. The computation gives a rational value in the transcript.

### Binary recurrences and the actual tails at two cutoffs

Let $\mathcal L(f)$ be the least order of an eventual homogeneous linear recurrence over $\mathbb F_2$, with infinity allowed. Equivalently this is the degree of the reduced denominator of the generating series if rational. A finite prefix has no effect. Adding two sequences adds their rational series when both exist, so $\mathcal L(f+g)\le\mathcal L(f)+\mathcal L(g)$.

For one selected prime put $A_p(X)=\sum_{h\in H_p}X^{(h-1)/2}$. Its periodic vertex series is $A_p(X)/(1+X^{2u})$. Passing to edges multiplies the numerator by $1+X$ up to a cyclic shift, which is a unit modulo $1+X^{2u}$. The verifier uses binary polynomial arithmetic to check

$$
\gcd((1+X)A_p(X),1+X^{2u})=1+X^2.
$$

The reduced denominator is $\Phi_u(X)^2$ over $\mathbb F_2$, where $\Phi_u=1+X+\cdots+X^{u-1}$. Its roots all have order $u$. Every other active prime through 316188 has odd-index period dividing its own reduction order, prime to this $u$. Its series has no pole at those roots. Thus every indicated square survives in the sum, giving degree at least $\sum 2(u-1)=498812$. The double roots also force any eventual period to be divisible by $2u$ for each row. This proof concerns linear recurrences. It gives no general memory lower bound for arbitrary nonlinear encodings.

The same reasoning works for the band $49108<p\le B$. The actual tails satisfy $\Delta t_{49108}+\Delta t_B=\Delta b_{49108}+\Delta b_B$. Consequently, **without any assumption about the full sign**,

$$
\mathcal L(\Delta t_{49108})+\mathcal L(\Delta t_B)\ge498812.
$$

At least one of these two true tails has order at least 249406. The argument does not identify which. Equally, the sum of their empirical change frequencies has lower limit at least $\rho$, by the same band calculation.

## Arbitrarily high ordinary cutoffs under the primitive-point prediction

Assume the [one-pair Lang–Trotter density equality](ruler_isogeny.md) for $(J',R)$. For every $\varepsilon>0$ a positive lower proportion of cutoffs among prime values $B$ satisfy

$$
\mathcal L(\Delta t_B)\ \ge\ (1/8-\varepsilon) B .
$$

These are actual remaining-prime parities, irrespective of the behavior of the full sign.

**Proof.** Use the [period avoidance argument](prime_cancellation.md) with seed $p_0=49109$ in place of 4637. Here $N=8\cdot6163$, $R$ has order $N$, and $6163$ avoids every odd member of $S_0$. The sextic has just two rational roots, 21796 and 27313. Only the first lifts to the orbit curve over the residue field. It is eligible and has the square tests $+,-,-$. These checks are in the verifier. The conjugacy class in the same finite field $K(J'[16])$ preserves these conditions, including the number of roots with lifts. By the earlier density argument this gives a positive-density family of primitive primes with $r_p=4u$, $u=N/8$ odd, and exactly two odd eligible residues $\pm a$ modulo $4u$.

Write $g=\gcd(a,u)$. In the index $j$ the two hit positions differ by an odd integer congruent to $\pm a\bmod 2u$. The vertex numerator thus has gcd $1+X^g$ with $1+X^{2u}$, since the odd difference gives simple roots. Taking the edge adds one more factor $1+X$ at the double root 1. The exact local edge recurrence order is

$$
2u-g-1.
$$

Moreover $g/u\to0$. Otherwise the target $[a]P$ would have bounded order $4u/g$ for infinitely many primes. The twelve characteristic-zero sextic target points are [nontorsion](reused_prime_patterns.md). For any fixed order bound their reductions can have order within that bound at only finitely many primes, by reducing the finitely many nonzero multiples of those points over a splitting field. Simple reduction accounts for every target away from finitely many primes.

Let $p^-$ be the preceding rational prime. The entire difference $\Delta t_{p^-}+\Delta t_p$ is precisely this one prime's edge sequence. Thus

$$
\max\{\mathcal L(\Delta t_{p^-}),\mathcal L(\Delta t_p)\}
\ge (2u-g-1)/2=(1/8+o(1))p
$$

by Hasse's estimate. Either endpoint qualifies for the claimed lower bound if it attains the maximum, and any prime cutoff belongs to at most two adjacent pairs. This proves the positive lower proportion. In particular there is no uniform bound on the recurrence orders of the actual tails under this density hypothesis.

These conclusions permit highly structured compensation. If the full sign were eventually constant, each fixed tail change sequence would simply become the corresponding finite-cutoff change sequence. Proving that this equality fails infinitely often is still a separate step.
