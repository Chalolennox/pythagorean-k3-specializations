# Three indices: cancellation inside the block and an endpoint obstruction

PR #93. AI-assisted with ChatGPT. Proof supplied, independent review pending. The new obstruction concerns rotations assembled separately at each rational prime, even with a bounded-rank change. It does not exclude arbitrary rotations mixing different primes on a subsequence.

## The exact target

Use [Gaussian companion descent](companion_gaussian_descent.md) on $nP$ and the offsets $i=0,2,4$. Let $X_j$ have one ternary coordinate per distinct eligible sextic prime, $T_j$ one per transfer prime, and set
$$
X=\bigoplus_i X_{n+i},\qquad T_B=\bigoplus_i T_{n+i}.
$$
The corrected companion model is $X\oplus T_B$. Write $W,G$ for the actual and uncorrected original signs and $V=RW,\ \widetilde V=RG$ for the companions. A subscript B on a sign denotes its product over the triple. A rotation is a linear operator with square $-I$.

A rotation on X exists exactly when $W_B=+1$. This forces one or three original positives, because the block length is odd. If $R_B=+1$, the transfer space has even dimension. A rotation on the corrected companion block then exists exactly when one exists on X: one can choose a new block-diagonal rotation by pairing bases of X and $T_B$ separately. A previously given rotation need not restrict to X. If $R_B=-1$, a rotation on the corrected companion block instead implies $W_B=-1$.

The fully factored consecutive gap-two triples through 9 give the following check using [the original ranks](both_norm_ranks.md).

| Start | Original dimensions | Sum | Rotation on X |
|---:|---|---:|---|
|1|0, 1, 1|2|yes|
|2|1, 1, 2|4|yes|
|3|1, 2, 1|4|yes|
|4|1, 2, 1|4|yes|
|5|1, 2, 0|3|no|

There is also a useful consistency test. If only finitely many triples on one parity of starts have $W_B=+1$, then eventually $W_n=W_{n+6}$ on that parity, by dividing neighboring block laws. On each resulting cycle either all three signs are negative or exactly one is negative. Thus universal failure of the triple criterion in the tail would still allow infinitely many original positives.

## A progression with genuine cancellation

Write $T_0=(0,0)$ for the driver's torsion point. If $(n+c)P$ is close to $T_0$ at a prime p, the neighboring positions are close to $T_0\pm P$, with abscissa 2. There the transfer parameter d has a pole of order three. This explains the incidence words below, ordered by the three positions.

| c | $\ell$ | p | Transfer incidence |
|---:|---:|---:|---|
|−1|11|79|100|
|1|17|311|110|
|3|29|8999|011|
|5|31|751|001|

Impose $n+c\equiv\ell\bmod 2\ell p$ in each row. The verifier checks $v_p(x(\ell P))=2$. Since $x(Q+T_0)=2/x(Q)$, $\ell P-T_0$ is in the formal group of depth one. Multiplication by an odd integer congruent to 1 modulo p preserves the reduction to $T_0$ and this depth. The two points $T_0\pm P$ have ordinates $\pm2$, so the abscissa is a local parameter after subtracting 2. Therefore the d valuation at a hit is exactly $-3$. There is no sextic hit at these primes in the block, and the other offsets near $T_0\pm3P,T_0\pm5P$ have d a unit, as checked by the verifier.

Add $n\equiv6\bmod16$ to avoid all [exceptional indices](../original_orbit_nodal_transfer_density.md) in the block. Impose three more conditions
$$
n\equiv37\bmod163,\quad n+2\equiv50\bmod761,\quad n+4\equiv388\bmod1031.
$$
They make 307, 1483, 2131 eligible at the first, second, third position respectively. Each occurs at just that position, and none occurs in any transfer set. The verifier checks the reductions and periods. A simultaneous class is
$$
n=42825176330388977577994118+57118116316693940452869584 k.
$$

Intersect this class with the open real neighborhood of $18P$ where the following signs persist. The three evaluations at 18, 20 and 22 use only rational arithmetic. Irrational rotation gives infinitely many visits.

| | first | second | third | product |
|---|---|---|---|---|
| $G$ | − | + | − | + |
| $R$ | − | − | + | + |
| $\widetilde V$ | + | − | − | + |

Both uncorrected block models and the total transfer space have rotations. In fact the two occurrences of 311 can be paired by $(a,b)\mapsto(-b,a)$, and the same holds for 8999. The isolated 79 and 751 cannot be paired at their own primes, but can be paired with one another. After removing the six prescribed transfer coordinates the remaining transfer dimension is even. These conclusions use no hypothesis on W.

The three specified original primes supply three independent axes. If $b_i$ counts the other eligible primes at position i, then
$$
W_B=+1\quad\Longleftrightarrow\quad b_0+b_2+b_4\text{ is odd}.
$$
Even one odd $b_i$ gives a positive original at that position. The construction does not prove this occurs infinitely often. In particular cancellation of the entire transfer space is compatible with all three original dimensions being odd.

## Arbitrarily many unpaired endpoints on every progression

**Theorem.** In any fixed arithmetic progression of positive starts, after passing to a subprogression, one can prescribe arbitrarily many distinct primes outside any finite exclusion set that occur in exactly one transfer position and in none of the three sextics. One can simultaneously prescribe arbitrarily many other primes occurring in two neighboring transfer positions and no sextics. Any nonempty open real arc can be imposed on the resulting starts.

Here is a proof for both parities. Exclude 2, 3, the exceptional transfer prime, and the finite set where $T_0\pm3P$ or $T_0\pm5P$ has nonunit sextic or d, including primes in the coordinates' denominators. At $T_0\pm P$ the sextic is $-54$. For an odd prime $\ell$ write $x(\ell P)=a_\ell^2/b_\ell^2$ with positive coprime integers. We require infinitely many primes $p\equiv3\bmod4$ for which $kP-T_0$ has positive odd formal depth at p.

**Even starts, $k=\ell$.** The signed division values $w_j=\psi_j(P)$ satisfy
$$
w_j\equiv j\bmod4,\qquad w_{2j}/2\equiv j\bmod4\quad (j\text{ odd}).
$$
More precisely $w_j\equiv j\bmod4$ for every j. Start with $w_0,\ldots,w_4=0,1,2,3,-20$. In
$$
w_{2m+1}=w_{m+2}w_m^3-w_{m-1}w_{m+1}^3,\qquad
w_{2m}/2=w_m\left[w_{m+2}(w_{m-1}/2)^2-w_{m-2}(w_{m+1}/2)^2\right]
$$
use the first identity modulo 4. In the second, for m odd one divided square is 1 and the other 0 modulo 4, giving $m\bmod4$. For m even use the undivided form $w_{2m}=(w_m/2)(w_{m+2}w_{m-1}^2-w_{m-2}w_{m+1}^2)$, whose bracket is zero modulo 4. This proves the induction.

The denominators satisfy $b_j=|w_j|$. Indeed P has nonsingular reduction at every finite prime on this minimal model. At odd primes the division polynomial vanishes modulo p precisely at a multiple reducing to the identity, so neither neighbor vanishes then. At 2 the same assertion about neighbors follows from the congruences. Thus $x(jP)=1-w_{j-1}w_{j+1}/w_j^2$ has no cancellation. See [Stange, section 6, Theorem 14](https://arxiv.org/abs/1108.3051) for nonsingular reduction.

Duplication gives $|w_{2\ell}|=2a_\ell b_\ell c_\ell$ where $c_\ell^2=a_\ell^4-2a_\ell^2b_\ell^2+2b_\ell^4$ and $c_\ell>0$. This is the primitive hypotenuse for the odd parameter, a sum of two coprime squares, so $c_\ell\equiv1\bmod4$. Consequently
$$
a_\ell\equiv \operatorname{sgn}(w_{2\ell}w_\ell)\pmod4 .
$$
For the [real coordinate](../original_transfer_sturmian_encoding.md) of P equal to h, $\operatorname{sgn}(w_j)=(-1)^{\lfloor jh\rfloor}$. Indeed the division function is positive near the identity on the positive-y sheet with $\psi_2=2y$, and its simple real zeros on the connected real circle are exactly the nonzero j-torsion points. Thus $a_\ell\equiv3\bmod4$ whenever $\{\ell h/2\}\in(1/4,3/4)$. Vinogradov's theorem on primes in irrational rotations gives infinitely many such prime indices, as in [the earlier prime-index argument](reciprocity_degree_sum.md). Choose a prime $p\equiv3\bmod4$ of odd valuation in $a_\ell$. Then $\ell P-T_0$ has exactly that depth, and P has order $2\ell$ modulo p, since it cannot have order 2.

**Odd starts, $k=2\ell$.** Use the same prime-index argument with $x(\ell P)>\sqrt2$, which holds on a nonempty open real arc. Then $Z=a_\ell^4-2b_\ell^4>0$ is $7\bmod8$. Choose an odd-valuation divisor prime $p\equiv3\bmod4$. Duplication gives $x(2\ell P)=Z^2/(4a_\ell^2 b_\ell^2 c_\ell^2)$, with denominator prime to p. Thus $2\ell P-T_0$ has odd depth and P has order $4\ell$ modulo p. Order 4 is excluded by $x(2P)=1/4$.

**Choosing offsets.** Fix the start modulo 4 inside the given progression. For even n use $c=-1,1,3,5$ as in the table. For $n\equiv1\bmod4$ use $c=1,5$ (shared first pair and isolated last position). For $n\equiv3\bmod4$ use $c=-1,3$ (isolated first position and shared last pair). In each case $n+c$ has the same dyadic valuation as k. Impose $n+c\equiv k\bmod 2kp$. Distinct arbitrarily large $\ell$ give distinct p by the order calculation. Choose each new pair avoiding every earlier odd modulus factor. CRT then works, since the dyadic parts are compatible. At a hit the depth is preserved as above, so the pole of order three gives an odd transfer valuation. Off the hit the fixed exclusions apply. Irrational rotation on the final progression permits the extra real restriction. This also applies to the explicit seven-prime progression.

## A lower bound on cross-prime mixing

Let U be the span of m isolated transfer axes obtained above, in the corrected companion block $X\oplus T_B$. Each is the entire component for its rational prime. If J is a rotation and L is any linear operator preserving the rational-prime components then
$$
\operatorname{rank}(J-L)\ge\lceil m/2\rceil.
$$
Indeed $K=\ker((J-L)|_U)$ has $J K\subset U$ and $K\cap JK=0$: otherwise a nonzero $x\in K$ with $Jx\in K$ would give $-x=J^2x=L^2x$, impossible for a diagonal operator on these one-dimensional axes over $\mathbb F_3$. Thus $2\dim K\le m$. The bound is sharp on paired isolated axes by using the usual quarter-turn and a diagonal operator with entries $1,-1$ on each pair.

This excludes any uniformly bounded-rank modification of prime-preserving operators as a rotation valid throughout an arithmetic progression, even on a fixed real arc. It does not exclude special infinite subsets, general cross-prime operations, or a direct construction on X alone.

[Verifier](../../code/verify/pr93_orbit/verify_three_rotation.py), Python 3.10+ with assertions. The division-value tests through 81, sample triples, real template, modular incidences and CRT replay passed using the archived factor rows. Independent global root-number computations and full CI were not run.
