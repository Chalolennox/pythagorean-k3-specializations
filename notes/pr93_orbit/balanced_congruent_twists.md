# A balanced elliptic family with the same companion twist

PR #93. AI-assisted with ChatGPT. Proof supplied, independent review pending. The sign formulas concern an auxiliary family on the same odd orbit as the original. The original absolute root numbers remain open.

## Algebraic construction

Use [the original driver and transfer notation](README.md) with odd $n>1$. Define
$$
H(t)=F(t)t(1-2t)(-1-t),\qquad
\mathcal E(h):\quad Y^2=X^3-h^2X.
$$
Take $h=H(t_n)$ and the companion $\mathcal E(hd(t_n))$. The choice of H retains all three [cubic](reciprocity_degree_sum.md) boundary factors and the original sextic. Here H is local notation for this degree-nine polynomial. The discriminant of $\mathcal E(h)$ is $64h^6$. On the specified indices $t_n\ne0$, the abscissa is a rational square so cannot equal $2$ or $1/2$, and F has no rational zero. The specialization at n=1 is singular and is omitted.

**Theorem.** On each fixed positive-length real phase interval, the limiting fraction of positive root numbers is exactly $1/2$ for each member of this pair. Their product is $\operatorname{sgn}d(t_n)$ pointwise, as for the original pair. In particular their corrections relative to the respective geometric controls G and $G\operatorname{sgn}d$ coincide and have $(S,D)=(1,0)$ for the two canonical intervals, using the entire correction with no prefix removed. The simpler family $\mathcal E(t_n)$ has the same balance and companion property.

## Root-number input and the real sign

For nonzero rational h let $e=v_2(h)$, $w=2^{-e}h\bmod8$ and $a=\operatorname{sgn}(h)w\bmod8$. Write $|h|=m s^2$ for m a positive squarefree integer and s rational. Scaling gives a rational isomorphism with $\mathcal E(m)$, and $m\equiv 2^{e\bmod2}a\bmod8$ since an odd dyadic unit square is 1 modulo 8. By [Kellock and Dokchitser, Root numbers and parity phenomena, Theorem 3.40](https://doi.org/10.1112/blms.12931), the sign is positive for residues $1,2,3$ and negative for $5,6,7$. Equivalently,
$$
W(\mathcal E(h))=
\begin{cases}
\chi_4(a), & e\text{ odd},\\
\chi_4(a)\chi_8(a), & e\text{ even},
\end{cases}
\qquad \chi_4(a)=(-1/a),\quad\chi_8(a)=(2/a)
$$
using quadratic residue symbols on odd positive representatives. Each row is balanced over $1,3,5,7$. Changing a to its negative reverses the sign in both rows. In particular for any nonzero rational d that is a square in $\mathbb Q_2$,
$$
W(\mathcal E(hd))=\operatorname{sgn}(d) W(\mathcal E(h)).
$$

For our specific $d=X^3+4AX-8B$, put $c=X/16=9-3t/(4(1-t^2))$. Since $8\mid t$ in $\mathbb Z_2$, c is odd and
$$
d/64=64c^3+Ac-B/8\equiv9-3t/4-t/4\equiv1\bmod8.
$$
Thus d has valuation six and square unit part, proving the product assertion. On real intervals split at the finitely many zeros and poles of d, its sign is constant.

## Equidistribution of the dyadic unit conditional on real phase

Fix $\epsilon=\pm1$ according to $n\equiv\epsilon\bmod4$, and $j=v_2(n-\epsilon)\ge2$. The [formal group law](dyadic_coordinates.md) gives $v_2(z((n-\epsilon)P))=j$ with $z=-x/y$. On this stratum
$$
x(\epsilon P+Q)=1+2\epsilon z(Q)+z(Q)^2+O(z(Q)^3)
$$
with integral coefficients by the affine addition formula, as in [the degree sum](reciprocity_degree_sum.md). Hence $e=v_2(t_n)=j+1$. For distinct indices n and m in this stratum, the formal group difference is the parameter difference times a unit. The valuation of the parameter difference is $v_2(n-m)$. In the translated x difference the linear term has coefficient of valuation one and every higher difference quotient has valuation at least j. It follows that
$$
v_2(t_n-t_m)=1+v_2(n-m).
$$

The stratum is a single class modulo $2^{j+1}$. Its four classes modulo $2^{j+3}$ therefore give four distinct values of $2^{-e}t_n\bmod8$, one of each odd unit. Each value is constant on its class. Irrational rotation on each progression gives the same uniform distribution inside every fixed real phase interval. Summing over j is valid because the omitted high-j strata have geometrically vanishing total density.

Since $F(t)(1-2t)(-1-t)\equiv1\bmod8$ for $t\in8\mathbb Z_2$, the signed unit and valuation of h equal those of t at this precision. Partition any real interval further by the sign of h. On each piece the absolute unit a is uniform too, proving the theorem by the root-number table. For an interval where G is constant the correction relative to G therefore also takes each sign half the time.

## Exact realization of the cubic model with a dyadic adjustment

On odd $n>1$ let $U=v-2u$, $V=-v-u$ as in the boundary note and let $A_3$ be the cubic reversed Jacobi symbol. Then
$$
G A_3=\operatorname{sgn}(F_n u U V)\chi_4(w)=\chi_4(a).
$$
Indeed $A_2=-\operatorname{sgn}(UV)$, the remaining factor is $(-1/|\operatorname{odd}(u)|)$, v is an odd square, and $h=F_n u U V/v^9$. Consequently the algebraic family agrees with $G A_3$ whenever e is odd. For e even it agrees exactly when $\chi_8(w)=+1$. On the odd branch $j=k$ has density $2^{1-k}$ for $k\ge2$. Thus e is odd with probability $2/3$, and the unadjusted agreement density is $2/3+(1/3)(1/2)=5/6$ on every positive-length real interval.

For an exact index-by-index realization use $h^*=h$ if e is odd and $h^*=2h$ otherwise. This rule uses only the dyadic valuation and always yields odd depth. It gives
$$
W(\mathcal E(h^*))=G A_3,\qquad
W(\mathcal E(h^*d))=G A_3\operatorname{sgn}d.
$$
This last selection uses two algebraic families according to the valuation. The single unadjusted family already proves the half-density statement without that choice. Neither the half-density nor the $5/6$ agreement asserts an absolute-sign estimate on the original curve.

[Verifier](../../code/verify/pr93_orbit/verify_balanced_congruent_twists.py) ran with standard Python 3, using Theorem 3.40 as input. Exact rational checks passed at the 48 odd indices from 3 to 97, including the Jacobi computation and the transfer identity, and for 24 quartets of unit residues. No independent root-number engine or full repository CI was run.
