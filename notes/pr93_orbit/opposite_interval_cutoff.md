# A two-sided test on opposite real intervals

PR #93. AI-assisted with ChatGPT (GPT-6). Proof supplied, independent human review pending. The bound below controls the regular eligible-even factors in a moving prime range. The full tail test remains open.

## What the sum measures

Use the original odd branch. Let $G=-\operatorname{sgn}(F)$ be the reference sign, $C$ the full correction, and $W=GC$. Take $I_-$ to be the open negative arc of $G$ and $I_+=I_-+8\omega$ on the phase circle. The [lag-eight exclusion](../odd_negative_returns.md) makes them disjoint and $G=+1$ on $I_+$. They each have measure $\ell=0.2038673\ldots$. Smaller equal-length intervals of opposite sign work as well.

Fix one finite $Y$ and write $C=B T$, initially $B=C^{\le Y}$ and $T=C^{>Y}$. For odd indices up to $N$ set
$$
q_\pm(N)=\Pr_N(T=-1\mid I_\pm),\qquad b_\pm(N)=\Pr_N(B=-1\mid I_\pm).
$$
These are empirical proportions on separate real intervals. They differ from a union of tail errors measured on paired indices. Each finite product is approximable in density by periodic functions, by truncating local valuation digits as in the [regular bias note](original_regular_even_bias.md). Irrational rotation on each residue class gives $b_+-b_-=o(1)$.

Let $w_\pm(N)=\Pr_N(W=+1\mid I_\pm)$. On $I_+$ a positive sign is agreement of $B,T$, and on $I_-$ it is disagreement. Thus
$$
w_+\ge |1-b_+-q_+|,\qquad
w_-\ge |b_--q_-|.
$$
Replacing $T$ by $-T$ proves the corresponding inequalities for negative signs. In particular, for **each** sign $\sigma$,
$$
\Pr_N(W=\sigma)\ \ge\ \ell\,|1-q_+(N)-q_-(N)|-o(1).
$$
This uses no sign hypothesis or statistical independence. Either a liminf of the sum below one or a limsup above one gives positive upper density of both signs. A uniform gap gives positive lower density. One must take the two frequencies at a common prefix. Even a sum tending to one does not settle the question, since the two absolute values before addition can separately be useful.

The same proof works with any controlled factor $B_N$ whose two negative frequencies differ by $o(1)$. In particular one may absorb a moving regular shell into $B$ using the approximation below. On a fixed congruence class one can use the same test with conditional frequencies, although the numerical bounds here are for the whole odd branch.

## A tighter regular bound by counting hits

Write $r_p=\operatorname{ord}(P\bmod p)$ and let $h_p$ be the number of eligible sextic hit classes modulo $r_p$, at most 12. For $Y\ge10^6$ we prove
$$
2\sum_{p>Y}\frac{h_p}{p r_p}<\frac{78}{\sqrt Y\log Y}.
$$
This replaces the constant 480 from the [original branch estimate](original_regular_even_bias.md) in the moving regular error. The proof charges individual hits to prime ideals and uses cumulative bounds instead of summing dyadic shells. It does not require the small-order sieve.

Use the [rank-two height certificate](../simultaneous_wieferich_order_sieve_rank_two_tail.md), with $Q$ a geometric sextic zero on the original branch as in section 3 of the original branch estimate. Its field has degree 12. For $(a,b)\ne(0,0)$ the point $V=aP+bQ$ is nonzero and the square-root denominator ideal satisfies
$$
\log\operatorname{Norm}\mathfrak D_V\le 6(.44a^2+.75b^2+2.15).
$$
For a fixed $p>Y$, distinct hits give distinct reductions of $Q$ as points, including the ordinate. They determine distinct degree-one primes of its field. Indeed each simple sextic root and unit ordinate lift uniquely with the specified residues, giving an embedding in $\mathbb Q_p$. A degree-one completion admits only one embedding into $\mathbb Q_p$ over $\mathbb Q_p$. Thus counting prime ideals retains the multiplicity of hits.

For $x\ge Y,t\ge1$, put
$$
A(x,t)=\sum_{Y<p\le x,\ r_p\le t} h_p\log p.
$$
At each such hit the reductions of $P,Q$ generate a cyclic group of size $r_p$. With $l=\lfloor\sqrt t\rfloor$, the $(l+1)^2$ pairs of coefficients in $[0,l]^2$ give a collision. Choose a nonzero difference with both coefficients of absolute value at most $l$. Its denominator ideal contains the corresponding prime as a divisor. After simultaneous negation there are at most two relative sign choices for each pair of absolute values. We allow both so no prime ideals are identified by conjugation. Summing the log norms gives
$$
A(x,t)\le U(l)=12\left[1.19\,l(l+1)^2(2l+1)/6+2.15((l+1)^2-1)\right].
$$
For $l\ge17$, $U(l)<5.6l^4$ by division by $l^4$ and evaluation at 17. On the smaller intervals the integrated excess over $5.6t^2$ is at most
$$
\sum_{l=1}^{16}\max(0,U(l)-5.6l^4)(l^{-2}-(l+1)^{-2})<339.
$$

Also $A(x,t)\le12\vartheta(x)\le12(1.39)x$ for $x\ge10^6$. Indeed the central binomial coefficient gives $\vartheta(m)-\vartheta(\lceil m/2\rceil)\le m\log 2$. Iteration for $m=\lfloor x\rfloor$ costs at most $(2m+\lceil\log_2 m\rceil)\log 2$. The ratio $\lceil\log_2 m\rceil/m$ is at most $21/10^6$ here (use the next dyadic endpoints from $2^{20}+1$ onward).

Integrating $A(x,t)/t^2$ and bounding the main term by the integral of $\min(5.6t^2,12(1.39)x)/t^2$ over $t>0$ yields
$$
\sum_{Y<p\le x}h_p\log(p)/r_p\le 2\sqrt{5.6\cdot12\cdot1.39\,x}+339.
$$
Integrate this bound against $dx/x^2$ from $Y$ to infinity. Using $\log p\ge\log Y$ gives the claimed constant since $8\sqrt{5.6\cdot12\cdot1.39}+678/1000<78$.

## Consequences at one million

Fix $0<\eta<1$ and $X_N=N(\log N)^{1-\eta}$. Factor $T=R_{Y,N}K_{Y,N}$ with $R$ the product of the regular eligible primes of positive even valuation in $Y<p\le X_N$, each counted once with sign $-1$. A regular hit has one square lift modulo $pr_p$. Thus its contribution to the odd-branch incidence is at most $2/(pr_p)$ plus the endpoint counting error. Summing the latter gives $O(\pi(X_N)/N)=o(1)$ since $h_p\le12$. By the preceding bound the limsup of the negative frequency of $R$ is at most $78/(\sqrt Y\log Y)$.

This bound also holds on every fixed real interval of positive length. For fixed $Z>Y$ the regular factors through $Z$ have the same limiting frequency on the interval and on the odd branch. The remaining error has upper density at most $78/(\sqrt Z\log Z)$ on the branch, hence at most this divided by the interval length conditionally. Let $Z$ tend to infinity. This proves the asserted phase independence, also jointly with any fixed finite correction product.

At $Y=10^6$ the sum of negative frequencies of **the regular shell alone** on the two intervals is therefore below $0.011292$ in the limit. Adding the verified prior finite bound $0.001670018428494$ gives a one-interval negative frequency below $0.007316$ for the entire moving regular product.

For the full $T$, the sum differs from the corresponding sum for $K$ by at most $0.011292+o(1)$. Alternatively absorb $R$ into $B_N=C^{\le Y}R$ and apply the two-sided test directly to $K$ with threshold one. Here $K$ still contains the ordinary odd-valuation parity above $Y$ and the exceptional and very-large eligible-even factors. No estimate here proves the strict sum inequality for $T$ or $K$.

The [rational check](../../code/verify/pr93_opposite_interval_bound.py) checks all numerical inequalities and small frequency tables. The finite scan and height certificate are in [the prior verifier](../../code/verify/pr93_original_regular_even_bias.py). No full CI claim.
