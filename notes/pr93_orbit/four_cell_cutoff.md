# Testing joint uniformity on the 4021 progression

PR #93. AI-assisted with ChatGPT. Proof supplied, independent review pending. The numerical densities below are exact periodic calculations rounded for display. They apply to the finite eligible-prime product. No nonuniformity of the full twist signs is asserted.

## The test with actual signs

Use the [two polynomial twists](original_balanced_bridge.md) and write $R=(WW_1,WW_2)$ and $X=(W_1,W_2)=WR$. Take a sample of $m$ indices. Let $N_A(c)$ count the occurrences of the ordered pair $c$ for a variable $A$. For either $\sigma=\pm1$,
$$
\#\{W=\sigma\}\ \ge\ \frac12\sum_c |N_X(c)-N_{-\sigma R}(c)|.
$$
Indeed $X$ and $-\sigma R$ differ at exactly these indices. Each discrepancy changes the sum of absolute count differences by at most two. This finite version corrects for uneven reference counts, even on a short sample. Unbounded right sides for both choices of $\sigma$ suffice for infinitude, even with zero limiting discrepancy after division by $m$. Missing signs cannot simply be replaced by truncated signs.

Where $R$ is asymptotically uniform, put $a=\operatorname{avg} W_1$, $b=\operatorname{avg} W_2$. For $i,j=\pm1$ one has
$$
\Pr_m(X=(i,j))=\frac{1+ia+jb+ij\operatorname{avg}(R_1R_2)}4.
$$
The last average is $o(1)$, so the largest absolute deviation from $1/4$ is $(|a|+|b|)/4+o(1)$ and TV distance from uniform is $\max(|a|,|b|)/2+o(1)$. Thus testing just one nonvanishing twist mean is enough. This does not require an independence assumption or an iid significance test.

In the [archived example](original_balanced_bridge.md) at $3,5,7,9$ on the whole circle the counts for $X$ in order $(++,+-,-+,--)$ are $(1,1,0,2)$. The counts for $R$ are $(0,0,1,3)$. The finite bounds give at least two positives and two negatives, while the actual sample has two of each. These four points are outside the progression below.

## A progression where one local factor is exactly the first ratio

Set $n=557+1032k$, $k\ge0$, and for the four-cell comparison restrict to a fixed positive-length real phase interval with $0<t<1/2$. Such intervals exist by real uniformization. On this region $H>0$ and both $Q_a<0$ by the bounds in the bridge note. Write $w=t/8\bmod8$. The [dyadic unit law](balanced_congruent_twists.md) applies because $n\equiv5\bmod8$. The unit depends only on $n\bmod32$ here. The four representatives $5,13,21,29$ give the following table after reordering. All four residue classes of k have the same weight by equidistribution on each subprogression.

| $k\bmod4$ | $n\bmod32$ | $w$ | $R_1=\chi_4(w)$ | $R_2=\chi_4(w)\chi_8(w)$ | local sign at 4021 |
|---:|---:|---:|---:|---:|---:|
|0|13|7|−|−|−|
|1|21|5|+|−|+|
|2|29|3|−|+|−|
|3|5|1|+|+|+|

Indeed the [census](../data/pr93_dyadic_levels.csv) gives order 2064 and eligible classes $87,557,1507,1977$ at 4021. Of the two possible residues $557,1589$ exactly the first hits. Thus on the specified interval the full first twist sign equals the product of **all eligible factors except 4021**. The second is that same product times $\chi_8(w)$. For the full four-cell test one can therefore test whether the remaining product has a nonzero mean on either of the two groups $k\bmod4\in\{0,3\},\{1,2\}$. Each group has weight $1/2$ and determines $W_1W_2$. A nonzero limsup of the absolute mean on either group suffices. This reduction uses actual arithmetic signs.

## Exact cutoff experiment

Put $B_Y(k)=\prod_{5\le p\le Y}(-1)^{\mathbf1_{p\in\mathcal A_n}}$ with the [original eligibility convention](README.md). The table is for $X_Y=B_Y R$, retaining the exact twist ratios. It is not a count of fully factored specializations.

| $Y$ | $++$ | $+-$ | $-+$ | $--$ |
|---:|---:|---:|---:|---:|
|4020|0.25000000|0.25000000|0.25000000|0.25000000|
|4021|0.38702500|0.38702500|0.11297500|0.11297500|
|7348|0.37873030|0.37873030|0.12126970|0.12126970|
|7349|0.37873030|0.37759110|0.12240890|0.12126970|
|10000|0.37410073|0.37300249|0.12699751|0.12589927|

For $Y<4021$ every active eligible test has odd period in k, so $B_Y$ is independent of $k\bmod4$ in the periodic average. Negating a uniform sign pair preserves uniformity. At 4021 the first ratio cancels its local sign. Through 10000 the only other active test of even period in k is $7349$, at $k\equiv177\bmod452$. This affects only class 1 modulo four. Its odd part 113 is coprime to the other active odd periods at these cutoffs. Thus if $\mu$ is the mean first coordinate in class 0, the four means from 7349 through 10000 are $(\mu,111\mu/113,\mu,\mu)$. At 10000 the mean in class 0 is $0.4964029205\ldots$ and the total variation distance of the cutoff pair from uniform is $0.2471032237\ldots$.

For exact arithmetic, pull an eligible residue $a\bmod r$ back by $n=b+sk$. It contributes only when $g=\gcd(s,r)$ divides $a-b$, then on a single residue modulo $r/g$. To average a product, separate coprime groups by CRT. Within a group condition on each residue modulo a common divisor of two periods, pull back and repeat. This decreases the product of periods. A single test with $h$ hits in period $r$ has mean $1-2h/r$. Every fixed class has the same real interval frequency by irrational rotation. No independence of overlapping tests is assumed.

## One tail statistic on the whole progression

Drop the real interval restriction for this paragraph. Put $B=B_{10000}$ and $T=W B$, the eligible sign product strictly above 10000. For any sequence $A$ on k write $D_A(K)=\#\{0\le k<K:A(k+1)\ne A(k)\}$. On every edge the change bit for W is the XOR of the bits for B and T. Consequently
$$
2\min_{\sigma=\pm1}\#\{0\le k\le K:W(k)=\sigma\}
\ \ge\ D_W(K)\ \ge\ |D_T(K)-D_B(K)|.
$$
Each changing edge touches one vertex of each sign, and a vertex touches at most two edges. The same CRT average applied to $B(k)B(k+1)$ gives
$$
\lim D_B(K)/K = \delta=0.617641615649838\ldots .
$$
Here 4021 flips on every step. For the product L of the other factors the change frequency for B is $(1+\operatorname{avg}L(k)L(k+1))/2$. This is computed without a real phase filter. In particular, unbounded count discrepancy already proves both signs infinitely often. A subsequential limit $d\ne\delta$ for the tail change frequency gives both signs with proportion at least $|d-\delta|/2-o(1)$ on that subsequence. Equality of frequencies would not imply matching changes edge by edge. The required discrepancy for the actual tail is open.

[Run the verifier](../../code/verify/pr93_orbit/verify_four_cell_cutoff.py) with Python 3.10+ and assertions. It prints the exact fractions. The census is supplied by [the level verifier](../../code/verify/pr93_orbit/verify_dyadic_levels.py). The table and edge calculation passed using the repository CSV and the eligible rows were checked again by affine enumeration at all primes from 5 through 10000. No full CI or independent global root-number computation was run.
