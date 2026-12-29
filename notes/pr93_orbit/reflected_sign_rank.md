# Which positive transfer sign controls reflected rotations?

PR #93. AI-assisted with ChatGPT. Proof and [verifier](../../code/verify/pr93_orbit/verify_reflected_sign_rank.py) supplied, independent review pending.

## Signs and the actual map

For the [reflected companion map](reflected_companion.md) $L:Z(-t)\to X(t)$ the relevant sign is
$$
\rho(t)=W(t)V(-t),\qquad R(t)=W(t)V(t).
$$
On the first branch $t=t_n$ put $F_n=v^6 F(t)$, $N=|F_n|$, $e=\#\{p\equiv3\bmod4: v_p(N)>0\text{ even}\}$. Then
$$
\boxed{\rho(t_n)=\chi_4(\operatorname{rad}N)R(-t_n)
       =(-1)^{e+1}\operatorname{sgn}(F_n d(-t_n)).}
$$
Indeed on both orientations the [original local prefactor](../../code/root_number_formula.py) is positive. At odd indices $t=0\bmod8$, at even indices $1/t=0,4\bmod8$, and one of $u,v$ vanishes modulo 3. In particular $(A,B)\bmod16$ is $(1,0)$ or $(15,0),(15,8)$, and $u^2+v^2=1\bmod8$. The [reflected cubic product](uncorrected_cubics.md) gives $W(t)W(-t)=\chi_4(\operatorname{rad}N)$. By the [local transfer](../full_circle_nodal_transfer.md) and the [exceptional residue exclusion](reflected_companion.md), $R(-t_n)=(-1)^{n+1}\operatorname{sgn}d(-t_n)$, also the parity of the extra transfer coordinates by the signed odd unit of d modulo four. Finally $F_n=(-1)^n\bmod4$, and $\chi_4(\operatorname{rad}N)=(-1)^e\chi_4(N)$. This proves the formula. The unknown even-depth parity cannot generally be dropped.

Write $a=\dim X(t)$, $b=\dim Z(-t)$, $r=\operatorname{rank}L$ over $\mathbb F_3$. Then $\rho=(-1)^{a+b}=(-1)^{\dim\ker L+\dim\operatorname{coker} L}$. A positive sign only makes the two dimensions have equal parity. For compatible whole rotations the exact criterion is
$$
\exists\,J_Z^2=J_X^2=-I,\quad LJ_Z=J_XL
\quad\Longleftrightarrow\quad
W(t)=V(-t)=+1\quad\text{and}\quad r\text{ even}.
$$
For necessity the image must itself be a field subspace. For sufficiency transport a rotation between a complement of the kernel and the image. Pair bases separately on the kernel and a complement of the image, both even dimensional. For **surjective** L with $\rho=+1$, a whole rotation on either side therefore supplies compatible actions after choosing the splittings. A prescribed source rotation descends only if it preserves the kernel.

## Original branch computations

The previous map uses shared eligible primes and the transfer columns of $d(-t)$. Except for the newly completed 10P row, in these rows there is at most one eligible target prime $3\bmod4$. When present it is covered by any one nonzero transfer column, so the displayed pole suffices. No complete factorization of d is needed.

| n | $R(t)$ | $R(-t)$ | $\rho$ | $W(t)$ | $V(-t)$ | $r=a$ | pole used |
|---:|:---:|:---:|:---:|:---:|:---:|---:|---:|
|1|+|+|+|+|+|0| |
|2|−|−|+|−|−|1| |
|3|+|+|+|−|−|1|31|
|4|−|−|+|−|−|1| |
|5|−|+|+|−|−|1| |
|6|−|−|+|+|+|2|23|
|7|+|+|−|+|−|2|2239|
|8|−|−|+|−|−|1| |
|9|+|+|+|+|+|0| |
|10|−|−|−|+|−|4|7, 3, 1367|
|12 (conditional)|−|−|+|−|−|3|79|

At $6P$ the reflected companion has the shared axis $42860533277935211047396357$ and $v_{23}(d(-t_6))=-3$. Order the targets as the shared prime followed by 6907. Matching the shared generator gives the minor
$$
\begin{pmatrix}1&1\\0&-1\end{pmatrix}.
$$
All nine roots are reached and compatible whole actions exist. At $7P$ the target is reached even though the reflected source is odd. At $3P$ both signs agree negatively despite positive transfer. At $1P,9P$ the target is zero dimensional. At $10P$ the owner-supplied factorization and exact prime certificates give four eligible original axes; the selected reflected companion transfer is an isomorphism of dimension four, as proved in [the completed 10P note](ten_full_transfer.md).

The verifier proves the archived factors through 9 prime with the existing recursive checker. The row for 12 assumes primality of the archived 119-digit probable prime, screened only. The archive now has a complete independently certified factorization at 10; it still lacks one at 11 on this branch. There is no inference of infinitude from these rows.

## A direction-dependent failure and repair on the rational circle

Take the following targets. Each has $t=0\bmod8$, $uv=0\bmod3$, positive twists at both signs and neither exceptional residue. Both orientations have even original dimension. The same local checks give **all four signs positive**. All eligible target primes are $3\bmod4$, so the old map has only transfer columns. Columns follow the order shown, rows follow increasing target prime.

| $t$ | eligible targets | transfer primes at $-t$ | matrix | roots reached |
|---|---|---|---|---:|
| $24/29$ | 7, 83 | 3, 381347 | $(-1,1),(1,-1)$ |3|
| $-24/29$ | 1447, 22067 | 3, 195474635742587 | $(-1,-1),(1,-1)$ |9|
| $16/9$ | 631, 823 | 3, 7 | $(-1,1),(-1,1)$ |3|
| $16/27$ | 19, 266794163 | 11, 43 | $(-1,-1),(1,-1)$ |9|

Each matrix is listed by rows. Thus at $24/29$ and $16/9$ no choices of whole actions make this map field-linear, even though each individual space admits one. At $16/9$ the two spaces have identical dimension two and the reflected source has only transfer directions. The failure persists even with exactly matched dimensions.

There is a second map available at $24/29$. Use the reflected source's **sextic** axes that the first map discards. For disjoint inert target and source sets $I,J$ define $C_{pj}=(j/p)$, $p\in I,j\in J$. Reversing source and target gives $-C^t$ by quadratic reciprocity. For $I=(7,83)$ and $J=(1447,22067)$ the maps are
$$
C=\begin{pmatrix}-1&-1\\1&-1\end{pmatrix},\qquad -C^t=C^{-1}\quad\text{over }\mathbb F_3.
$$
Consequently the two sextic planes admit inverse transfers. One may adjoin C as extra columns to the old map to fill its missing direction. This uses chosen generators and crosses primes. The inverse relation here follows from $CC^t=2I$ and is not asserted in general. At $16/9$ the reflected sextic space vanishes, so this repair is unavailable.

Run `python code/verify/pr93_orbit/verify_reflected_sign_rank.py` with SymPy and assertions enabled.
