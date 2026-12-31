# Reflecting the companion back to the original branch

PR #93. AI-assisted with ChatGPT. Proof and [exact verifier](../../code/verify/pr93_orbit/verify_reflected_companion.py) supplied, independent human review pending.

Let $t=t_n=u/v=1-x(nP)$ on the first branch, $s=-t$, $D=2uv(v^2-u^2)$ and $N=|v^6F(t)|$, where $F(t)=t^6-30t^4-24t^2-1$. Use the [companion model](companion_gaussian_descent.md) at **s**. Put $A=(1-s^2)/(1+s^2)$, $B=2s/(1+s^2)$, $d=d(s)=(144-6B/A)^3+4A(144-6B/A)-8B$ and $h=12(144-9B/A)$. The target is $X(t)$, the roots of $z^3=Dz$ modulo N. The following maps are on auxiliary cubic solution spaces.

## Exact recovery from the anti-invariant roots, all indices

There is **no exceptional index for this reflected direction**. Indeed $d=h^2\bmod N$ by the [nodal identity](companion_gaussian_descent.md), using $F(s)=F(t)$. The only possible common zero of $h$ and the sextic has $p=767397887$ and $s=c=719407763\bmod p$ by the resultant with $8s^2+s-8$. That would give
$$
(1-t)(1+t^2)=(1+c)(1+c^2)=436854721\bmod p,
$$
a nonsquare. The left side is a rational square and a unit there. Hence h and d are units modulo N even when the *unreflected* parameter is exceptional.

Take $R=\mathbb Z/N$ and let $\mathcal Y_c(s)$ be the roots of $w^3=-Dd\,w$ over $R[i]$, together with one conjugation-fixed ternary coordinate per prime in $T(s)=\{q\equiv3\bmod4:v_q(d)\text{ odd}\}$, including negative valuations. No artificial even-depth correction axes are included. This is the raw Gaussian model, also at repeated primes. Write $\sigma$ for conjugation. Then
$$
\boxed{X(t)\simeq\mathcal Y_c(s)^-,\qquad z\mapsto (ihz,0),\qquad (iy,0)\mapsto h^{-1}y.}
$$
Indeed $(ih)^2D=-Dd$ in the Gaussian ring. Every anti-invariant vector has zero transfer coordinates and purely imaginary sextic coordinate. Scaling preserves the [ternary law](gaussian_cubic_descent.md) since the coefficient scales by the square of the multiplier. For $N=1$ both sides are zero. In particular
$$
W(E_t)=\det(\sigma\mid\mathcal Y_c(-t)).
$$
This reads the parity from the negative eigenspace. It does not recover it from the dimension of the fixed space alone. Adding the even-depth anti-fixed correction axes from the uncorrected sign model would change this determinant by their parity.

## What ordinary companion values can supply

The ordinary fixed space is $Z(s)=X(s)\oplus\mathbb F_3^{T(s)}$ after dividing out h on the sextic part. A transfer prime cannot be a sextic prime since d is a unit modulo N. At primes $p\equiv3\bmod4$ the two orientations have opposite eligibility. Thus [same-prime reflection](reflection_into_driver.md) reaches exactly the common eligible primes $S$ with $p\equiv1\bmod4$. One divides the twisted coordinate by h and multiplies by a chosen square root of $-1$. Let $I$ be the remaining eligible primes of $X(t)$, all $3\bmod4$.

Here is a separate **cross-prime** linear map, using the signs of transfer valuations to choose the two orders of the Legendre symbol. Fix signed generators on the target axes, compatible with the preceding identification on S. For $q\in T(s)$ send its label $b_q$ to the column with entries
$$
L_{pq}=\begin{cases}(q/p)&v_q(d)>0,\\(p/q)&v_q(d)<0,\end{cases}\qquad p\in S\cup I,
$$
times $b_q$. Add this to the same-prime image and discard the other source sextic axes. This is a chosen homomorphism with coefficients in $\mathbb F_3$. It uses no proposed identity of roots at different primes. Its cokernel is precisely the cokernel of $L_{I,T(s)}$ because the same-prime image fills $\mathbb F_3^S$. For a selected subset of targets one can project this map to that subset. Changing the rule on a column can affect rank when restricting to transfer axes alone.

### All nine roots at 7P from two actual transfer coordinates

Here $t=-1471207920/119924401$. At the reflected parameter $s>1$, the valuations of d at 3 and 2239 are $1,-3$ respectively. The only target axes, in order, are
$$
346414885467478394713,\qquad1504836637469463028067.
$$
The first is shared, the second is absent from the source sextic. The two transfer columns alone are
$$
\binom{x_1}{x_2}
=M\binom{b_3}{b_{2239}},\qquad
M=\begin{pmatrix}1&1\\1&-1\end{pmatrix}.
$$
Since $M^2=2I$, all nine target roots are obtained uniquely from the chosen plane. Transporting $(b,c)\mapsto(-c,b)$ gives $(x_1,x_2)\mapsto(x_2,-x_1)$. This is a whole action on the target. The fixed companion source has further coordinates. In fact its sextic dimension is three and its transfer dimension is even by $s=0\bmod8$ in the dyadic chart and $d>0$, so the full source has odd dimension.

### Fourteen field lines on an infinite progression

Start with the [13+13 progression](reciprocity_rotation.md), in the order of its verifier. Intersect with
$$
n=59\bmod92,\qquad n=3\bmod163,\qquad n=155\bmod248.
$$
The verifier checks compatibility by generalized CRT. Append 197 to the split targets, 307 to the inert targets and 31 to the pole list. The two new targets follow from the reductions at $59P$ and $3P$, respectively. In particular $t=34\bmod197$ ensures $s$ is outside the rational driver on the whole progression.

All 14 poles occur for the reflected companion. The first 13 have $v_q(x(nP)-2)=1$ by the previous proof. At 31, $8P$ reduces to the identity and the abscissa at $155P$ is $(312:249)$ modulo $31^2$. Thus $x(nP)-2$ has valuation one there too, since multiplication by 31 takes the kernel of reduction into depth two. At each such prime $s=x(nP)-1$ is one step from 1, so $v_q(A)=1$, B is a unit and $v_q(d)=-3$.

Let $A_0,B_0$ be the matrices $(q/p)$ with the 14 pole rows and the 14 split and 14 inert columns respectively. Their exact determinants are
$$
\det A_0=385024,\qquad \det B_0=-106496.
$$
Both are units modulo 3. Project the map above to the selected 28 targets and use the selected 14 shared source axes and 14 genuine extra companion axes. In matching bases the matrix is
$$
\begin{pmatrix}I&A_0^t\\0&-B_0^t\end{pmatrix}
$$
by quadratic reciprocity. This gives an isomorphism on the selected coordinates. It also gives a 28-dimensional image before projection, possibly with further nonzero coordinates. Pair source directions and conjugate to get 14 field lines. Both determinants also give rank 28 for the previous two-reading construction.

No step assumes that the omitted coordinates have even dimension. The map from ordinary companion values therefore gives a whole target rotation at 7P and a subspace on the progression. The anti-invariant isomorphism is unconditional but does not provide a rotation on its source.

## Why this is not the usual rational twist isomorphism

The reflected curve $V_s$ is $E_t^{(-d)}$. The standard untwisting would require $-d$ to be a rational square. This never happens on this branch. At odd n, $s=0\bmod8$ and $d/64=1\bmod8$ by the [dyadic formula](circle_joint_rotation.md). At even n, the reduced denominator v is divisible by four and u is odd. Thus $v^6 F(t)=1\bmod4$. If $-d$ were square then $d<0$, forcing $|t|<2$ since at $|s|\ge2$ one has $|B/A|\le4/3$ and $144-6B/A\ge136$. In $|t|<2$ the sextic is negative, hence $N=3\bmod4$. Some prime $p\equiv3\bmod4$ divides N, where $-d=-h^2$ is a nonsquare unit, a contradiction. See the [orbit charts](../original_orbit_nodal_transfer_density.md) for the denominator cases.

Run `python code/verify/pr93_orbit/verify_reflected_companion.py` with SymPy and assertions enabled. This also replays the earlier progression certificate.
