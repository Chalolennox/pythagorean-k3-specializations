# Can Gaussian conjugation supply the rotation on the original roots?

PR #93. AI-assisted with ChatGPT. Proof supplied, independent review pending. Conjugation distinguishes the original roots from the reflected ones. It does not itself give the required square root of minus the identity. A rotation on the larger space can preserve the original roots only under a stronger parity condition than the existence of an internal rotation.

## The Gaussian cubic

Use the [cubic count](norm_parity_cubic.md) with $N$ prime to 6, $D=2uv(v^2-u^2)$ a unit modulo N, $R=\mathbb Z/N\mathbb Z$ and $R[i]=R[T]/(T^2+1)$. For $N=1$ all spaces below are zero. Write
$$
X_+=\{x\in R:x^3=Dx\},\qquad X_-=\{y\in R:y^3=-Dy\},\qquad
Y=\{z\in R[i]:z^3=Dz\}.
$$
Let $\sigma(z)=\bar z$. It fixes $X_+$ pointwise. Multiplication by i sends the D cubic to the $-D$ cubic over the Gaussian ring, since $(iz)^3=-D(iz)$. The two cubics intersect only at zero because $2D$ is a unit.

Give Y the ternary vector space law from the [pairing note](uncorrected_cubics.md),
$$
z\oplus w=(z+w)(1-3zw/(2D)).
$$
Indeed at each prime power the Gaussian algebra splits into two local factors if $p\equiv1\bmod4$ and is local with residue field $\mathbb F_{p^2}$ otherwise. This follows by factoring $T^2+1$ modulo p and lifting the distinct roots in the split case. In each local factor the cubic roots are zero alone or zero and two opposite simple roots, by lifting through the powers of p. The formula gives ternary addition there. Conjugation is linear for this law. Since its square is the identity and 2 is invertible in $\mathbb F_3$, we have
$$
\boxed{Y=Y^+\oplus Y^-=X_+\oplus iX_- .}
$$
Here $Y^\pm$ are the eigenspaces of $\sigma$. A fixed point has zero imaginary coordinate and an anti-fixed point has zero real coordinate. The embedding is $(x,y)\mapsto x\oplus iy$, generally different from ordinary ring addition $x+iy$.

Write $a=\dim X_+$ and $b=\dim X_-$. At a split prime the contribution to $(a,b)$ is $(1,1)$ or $(0,0)$. At an inert prime it is $(1,0)$ or $(0,1)$. Hence $\#Y=3^{a+b}$ is the product of the two reflected counts. For repeated primes this is the **unlifted** count. The [extra factors](uncorrected_cubics.md) for the uncorrected sign still apply. On $nP$ the original root number is
$$
W_n=\det(-\sigma\mid Y)=(-1)^a
$$
with determinants interpreted as signs. For squarefree N, the uncorrected sign is $\det(-I\mid Y)$ and the correction is $\det(\sigma\mid Y)$. These are descriptions of the signs, not shortcuts for their evaluation.

## Exactly when a rotation preserves the original

A rotation means an $\mathbb F_3$-linear $J$ with $J^2=-I$, the action of a square root of $-1$ in $\mathbb F_9$. There are three distinct questions.

| Existence requested | Necessary and sufficient |
|---|---|
| Rotation on $X_+$ alone | a even |
| Rotation on Y | $a+b$ even |
| Rotation on Y preserving $X_+$ | a and b both even |

The first two follow since a rotation makes its domain an $\mathbb F_9$-space, and conversely one can pair basis vectors in even dimension. For the third, the restriction and the induced map on $Y/X_+$ must both square to $-I$. Conversely pair bases separately on $Y^+$ and $Y^-$. The resulting rotation commutes with $\sigma$. Commutation suffices for preservation but is not required of every preserving map.

For an individual rotation let $\pi_-$ denote the projection onto $Y^-$ and put $k=\operatorname{rank}(\pi_-J|_{X_+})$. Then
$$
\boxed{\#\{x\in X_+:Jx\in X_+\}=3^{a-k},\qquad k\equiv a\pmod2.}
$$
The kernel is $X_+\cap JX_+$, stable under J since $J^2=-I$, so its dimension $a-k$ is even. All values $0\le k\le\min(a,b)$ with that parity occur when $a+b$ is even. Pair k positive axes with k negative axes, then pair the remaining axes within each eigenspace. In particular an anti-commuting rotation exchanges the eigenspaces and takes every nonzero original root outside. This requires $a=b$.

## Why conjugation alone fails

Every linear expression in $\sigma$ with $\mathbb F_3$ coefficients reduces to $cI+d\sigma$. On the original roots it is scalar, and no scalar in $\mathbb F_3$ squares to $-1$. More generally, conjugation, ring operations and inversions of units all respect reduction to each rational prime-power component. If the resulting map preserves $X_+$ and squares to negation, it would induce a square root of a transposition on every three-element original local set. That is impossible by permutation parity. Thus a preserving rotation for nonzero $X_+$ must mix different rational primes.

Even on Y alone, a single inert divisor gives a three-element Gaussian local factor and rules out such a componentwise rotation. On $n\equiv3\bmod163$ on the original branch this occurs at 307. The verifier checks $162P=-P\bmod307$ and at $3P$ a sextic hit with square D. The obstruction persists at any positive valuation of 307. It does not rule out rotations mixing primes.

## Exact examples

The [verifier](../../code/verify/pr93_orbit/verify_gaussian_descent.py) constructs Gaussian roots and rotations on both branches for $1\le n\le9$ using the [certified archive factors](both_norm_ranks.md).

| n | $(a,b)$ on $nP$ | $(a,b)$ on $nP+T$ |
|---:|---:|---:|
|1|(0,0)|(0,0)|
|2|(1,2)|(1,0)|
|3|(1,1)|(0,2)|
|4|(1,2)|(1,2)|
|5|(1,3)|(2,0)|
|6|(2,3)|(1,3)|
|7|(2,3)|(2,2)|
|8|(1,2)|(1,3)|
|9|(0,4)|(3,1)|

At $3P$ the larger space admits a rotation, but only zero from the original remains in the original under any rotation. At $6P$ and $7P$ the original nine roots admit an internal rotation although the larger space has odd dimension five. On $7P+T$ both eigenspaces have dimension two. In coordinates $(x_1,x_2;y_1,y_2)$ the two maps
$$
(-x_2,x_1;-y_2,y_1),\qquad (-y_1,-y_2;x_1,x_2)
$$
both square to negation. The first keeps all nine original roots inside, the second keeps only zero. The coordinate choices use the prime decomposition. The construction presupposes the required dimensions and supplies no infinitude conclusion for Problem H.

Python 3.10+, SymPy and assertions. The 18 orbit checks, seven exhaustive small Gaussian rings including prime powers, and the progression check passed with the archive supplied via the GitHub connector. No full CI was run.
