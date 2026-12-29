# The uncorrected-to-original inverse tower without companion poles

PR #93. AI-assisted with ChatGPT. Proof and [exact verifier](../../code/verify/pr93_orbit/verify_uncorrected_tower.py) supplied, independent review pending.

## Results

On the actual branch $t_n=1-x(nP)$ of $J:y^2=x^3-2x^2+2x$, the pure sextic inverse blocks of sizes 2 and 8 from [inverse block growth](inverse_block_growth.md) now extend to **14 and 20** on nested arithmetic progressions. Every row is an eligible prime of the actual original cubic; every column is a prime of its reflected cubic, already in the uncorrected original. No pole or octic primes are used. The arrays retain all earlier entries and satisfy $CC^t=-I$ over $\mathbb F_3$. All entries and all orbit congruences are certified by the linked verifier.

At each size there are infinitely many indices where the **entire uncorrected space** admits a compatible $\mathbb F_9$ action and the selected original subspace is a field subspace. At size 20 the selected original space contains $3^{20}=9^{10}=3486784401$ roots.

Additionally, arbitrarily large nested inverse matrices can be realized using linear combinations of actual inert sextic coordinates entirely inside the uncorrected space, with no companion. This uses a rank argument below and does not require predictions about new prime patterns. The target of those arbitrary-size matrices is a chosen subspace of the uncorrected space. Arbitrary size with a target entirely in the actual original remains open.

## Exact uncorrected model and the projection

Use $F(t)=t^6-30t^4-24t^2-1$, $F_n=v^6F(t_n)$, $N=|F_n|$, $D=2uv(v^2-u^2)$ for $t_n=u/v$ primitive. Let $X=X(D)$ and $Y=X(-D)$ be the two cubic spaces over $\mathbb F_3$ modulo N. A single eligible prime gives one axis, regardless of positive valuation. See [uncorrected cubics](uncorrected_cubics.md) for the exact ternary law.

Write $U$ for the full product model of the exact uncorrected count $T_N(D)T_N(-D)$ in that note. In particular
$$
 U=X\oplus Y\oplus E .
$$
Here E consists of the extra factors from $B_N(D)$ and $B_N(-D)$ at positive even valuations of N. Each nontrivial local factor is a ternary line; this formula uses the exact lifted counts, not an assumption of squarefreeness. Equivalently, at $p^e\Vert N$ with e even, the additional axes are determined by the square characters of $\pm(N/p^e)D\bmod p$. The normalized three-choice sets are given their ternary operations.

The identities for the two actual signs are
$$
 W_n=(-1)^{\dim X},\qquad G_n=(-1)^{\dim U}=(-1)^n\operatorname{sgn}F_n .
$$
The exact correction in $W_n=C_nG_n$ is therefore
$$
 C_n=(-1)^{\dim\ker\pi},\qquad \pi:U\longrightarrow X
$$
where $\pi(x,y,e)=x$. A compatible whole action means operators $J_U^2=J_X^2=-I$ satisfying $\pi J_U=J_X\pi$. Such operators exist exactly when $\dim X$ and $\dim\ker\pi$ are even: use a linear section of the projection and independent pairings on its image and kernel. Thus if $G_n=+1$, the remaining requirement for a whole action on X is precisely $C_n=+1$. The parity of the kernel is not implied by the positivity of G alone. At $3P$, $U$ has nine elements and X has three.

## Pure sextic matrices of size 14 and 20

Set
$$
 I_n=\{p\mid N:p\equiv3\bmod4,\ (D/p)=1\},\qquad
 J_n=\{q\mid N:q\equiv3\bmod4,\ (D/q)=-1\}.
$$
They are disjoint. The first set contributes original axes, the second reflected axes. The map between selected axes has entries $(q/p)$ (row p, column q); reciprocity supplies the reverse entries $(p/q)$. These are chosen linear maps on the ternary coordinates.

The size-eight lists and their continuation can be found explicitly in the verifier. Here each local witness is $(p,r,h)$, where $rP=O\bmod p$ and $hP$ has the required sextic root and character. We take $n=h\bmod r$ for all rows and columns, together with odd n. The new witnesses were found by a finite search for symbol patterns and orbit residues; the verifier avoids the search entirely. It checks primality by trial division, the exact projective group law, the prescribed CRT residues, and the matrix products.

At size 14 the added row primes are
$$
102983,\ 135467,\ 627787,\ 3641191,\ 1535323,\ 649643,
$$
and the added column primes are
$$
76147,\ 4919,\ 1638907,\ 2003459,\ 2285443,\ 25786843.
$$
At size 20 we add rows
$$
13379851,\ 20519951,\ 26551939,\ 96544291,\ 364165811,\ 1646227291
$$
and columns
$$
3535319,\ 19114003,\ 64469707,\ 207763799,\ 48811643,\ 1967056411.
$$

The size-14 array is exactly the signed version of $(J_7-2I_7)\otimes H$ which extends $C_8$ in [modular tower](modular_tower.md). At size 20 the continuation of the same formula uses extra row signs at zero-based indices 15,16 and column signs at 18,19. No old entries change. The verifier checks
$$
 C_d^{-1}=-C_d^t,\qquad d=8,14,20
$$
modulo 3, and the simultaneous CRT progressions nest at every stage. It also checks that the copying embeddings of the modular tower, updated by these extra signs, intertwine the forward transfer, the reverse transfer and the chosen field actions. Copying old coordinates into new prime coordinates is different from extension by zero.

All the progressions consist of odd n. Restrict to a small real arc with $t_n$ near -2 where $F(t_n)<0$. This leaves infinitely many n on each progression by irrational rotation. Then $G_n=+1$ independently of the repeated factors. Let $X_d\subset X$ and $Y_d\subset Y$ denote the two selected spaces. Pick a quarter-turn on $X_d$ and conjugate it via $C_d$ to $Y_d$. On the remaining summand of U, whose dimension is even, choose a pairing of a basis. We have obtained a whole rotation on the exact U which preserves $X_d,Y_d$, and $U\to X_d$ given by the corresponding coordinate projection is field-linear. The coordinate projection vanishes on $Y_d$; the separate map $C_d:Y_d\to X_d$ is the invertible reciprocity transfer. Neither of these maps asserts that all of X is covered.

## Unbounded inverse blocks inside the uncorrected space

This is an unconditional argument independent of the finite search. Put $k=|I_n\cup J_n|$. On the k-dimensional space of **actual inert sextic axes** inside U define an alternating form by the matrix
$$
 S_{p,q}=\begin{cases}
 0 & p=q,\\
 (q/p)&p\ne q,
 \end{cases}
 \qquad p,q\in I_n\cup J_n.
$$
Coordinates use fixed signed generators at each prime. Since both primes are $3\bmod4$, quadratic reciprocity gives $S^t=-S$ over $\mathbb F_3$. The extra even-depth factors of U are not needed for this form.

**Rank bound.** If $k\ge2$, all rows are nonzero, and no two are proportional: at the diagonal coordinate of one row that row vanishes while the other is nonzero. Thus the k rows represent k distinct projective points of the row space. If r denotes its rank,
$$
 \boxed{2k+1\le3^r,\qquad r\text{ even}.}
$$
Evenness follows by alternating elimination (each nonzero pivot pairs two directions). The bound makes no assumption about random symbols. The verifier also computes the exact ranks 16,28,40 on the selected combined prime lists of sizes 8,14,20.

The [unbounded-inert theorem](inverse_block_growth.md) proves k is unbounded along every progression, even after requiring a nonempty real arc. Briefly, preserve the finitely many existing inert primes to sufficient depth; moving across the real sign boundary of F changes the known $( -1/N)$ and forces a new inert prime of odd depth. Repeat. We can keep earlier axes and return to the arc giving $G_n=+1$ at the end of each finite step. Hence r is unbounded on such visits. The selected finite form and its rank can always be retained by simultaneous local returns before obtaining further axes.

### Inverse matrices on linear combinations, of every size

Let $d=6j+2$. At an index with $r\ge2d$, alternating elimination gives disjoint d-dimensional isotropic subspaces with bases $e_i,f_j$ and cross pairing the identity. All these vectors are linear combinations of actual cubic root coordinates; the addition is the ternary operation. Replacing the basis on the second subspace by a chosen modular Hadamard matrix of order d gives cross pairing $C_d$, with reverse $-C_d^t$. This reverse is exactly its inverse in the ternary field. This is a genuine evaluation of the bilinear extension of the prime-symbol form. The entries are generally sums of symbols, unlike the coordinate arrays certified above.

The construction can preserve old basis vectors in the following precise sense. Suppose we already have paired isotropic bases with nonsingular matrix C. Their span is nondegenerate. Freeze the primes supporting them and find a later index with enough more rank. Given any prescribed nonsingular extension
$$
 C'=\begin{pmatrix}C&A\\B&D'\end{pmatrix},
$$
its Schur complement $D'-BC^{-1}A$ is nonsingular. Take two new isotropic subspaces in the alternating orthogonal complement of the old span and prescribe this Schur complement as their cross pairing using a change of basis. Add to the new first basis the old first basis with coefficient matrix $BC^{-1}$, and to the new second basis the old second basis with coefficient matrix $C^{-1}A$. The old vectors stay unchanged; the new cross pairing is exactly $C'$. The two enlarged subspaces are still isotropic. Iteration with the nested modular arrays constructs every admissible size on successive actual orbit indices, with infinitely many returns at each finite stage. This also allows starting with the actual coordinate subspaces only if they are isotropic in the chosen form. In general the old coordinate arrays need not have this property, so this arbitrary-size construction is a separate choice of linear combinations.

There is a limit to what the rank argument gives for the original target: the form was constructed on the combined inert space. Its restriction to $I_n$ also has the same projective-row bound in terms of $|I_n|$, but the previous growth theorem establishes unboundedness only of $|I_n|+|J_n|$. A large total rank need not give a large original rank. In particular even the full-rank examples on the selected lists do not settle the parity of the omitted original axes. To get arbitrary nested **coordinate** blocks with original rows, one needs an arithmetic supply of new original-eligible and reflected-only primes meeting prescribed Legendre signs with compatible orbit residues. The pole version proved such a supply for companion poles. The corresponding pure sextic statement is not proved here.

Run `python code/verify/pr93_orbit/verify_uncorrected_tower.py` with SymPy and assertions enabled. All finite checks passed; the proof of unbounded rank and the linear-combination construction do not depend on the size-20 example.
