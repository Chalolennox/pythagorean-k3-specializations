# Infinitely many returns versus success at every step

PR #93. AI-assisted with ChatGPT. Proof and [finite verifier](../../code/verify/pr93_orbit/verify_fixed_determinant_returns.py) supplied, independent review pending.

A failure only disproves persistence. For a recurrence $w_{j+1}=k_j w_j-w_{j-1}$ we ask for infinitely many **distinct** rational parameters with whole compatible field actions on both spaces. We distinguish fixed determinant of reduced pairs from fixed determinant before reduction.

## The original determinant

Use $[a,b]=a_2 b_1-a_1 b_2$, and $M=3743=19\cdot197$. Start with $b_1=(240,329), b_2=(20167,27630)$ and $b_{j+1}=48 b_j-b_{j-1}$. The [invariant calculation](indefinite_transport.md) ensures $[b_j,b_{j+1}]=M$, primitivity, preservation of 19 and 197, and $W_j=V_j=(-1)^{a_j}$ where $a_j$ is the number of eligible primes. Let $e_j$ count eligible primes other than 19 and 197. The exact weaker question for this coefficient is
$$
\#\{j:e_j\equiv0\bmod2\}=\infty.
$$
The first six dimensions are $2,2,6,3,3,3$. In particular the failure at $j=4$ gives no proof that this set is finite.

**A return with a variable coefficient.** After that same failure take
$$
b'_5=240b_4-b_3=(11142971664,15266537609).
$$
This is primitive, $[b_4,b'_5]=3743$, and $a'_5=4$. Its eligible primes are 19, 197, 35491 and 2110888372278396850448195464301769345827899447076795333. Its numerator is divisible by 24, its denominator is odd, the slope is in $(0,3/4)$ and the exceptional residue is avoided. The [local transfer](../full_circle_nodal_transfer.md) and original prefactor therefore give $W=V=+1$. This is a genuine return at fixed determinant. It uses a different coefficient at the last step. The verifier checks exact division and primality certificates, using the [previous verifier](../../code/verify/pr93_orbit/verify_indefinite_transport.py) for the initial segment.

## Interpolation in a fixed lattice

Let $L$ have columns $b_1,b_2$. A pair of neighbours in the coordinate lattice (ordinary determinant $\pm1$) maps to columns of absolute determinant $M$. A projective path of such neighbours can be oriented by choosing the sign of each new column so the signed determinant is fixed. Each new column is then $k_jw_j-w_{j-1}$ for an integer $k_j$, by expressing it in the previous lattice basis. Signs of denominators and coefficients may vary in this interpolation. The parameter is the ratio of the two entries.

Every rational parameter has a representative in this lattice with primitive **lattice coordinates**. Apply $L^{-1}$ to a representative and clear denominators and common factors. Any two such coordinate rays can be joined by a finite sequence of neighbours. Indeed the mediant of neighbours is adjacent to both, and recursive subdivision of a unimodular cone reaches every rational ray in it by the Euclidean algorithm on its coordinates. Integer rays and the ray at infinity connect the cones.

Consequently the [infinite sequence of successful parameters](indefinite_transport.md) can be visited in order by a recurrence with fixed column determinant $3743$ starting with $b_1,b_2$, if unreduced intermediate and target columns are allowed. Only visits to the prescribed distinct parameters are counted. The cubic equations are always evaluated at reduced parameters. This construction is a statement about the integer recurrence before reduction.

**The obstruction to reduction.** For primitive lattice coordinates $(a,b)$ the content of $a b_1+b b_2$ divides $M$ by the adjugate identity. It equals $\gcd(329a+27630b,M)$ since the seed denominators are units modulo $M$ and the two columns are proportional modulo each dividing prime. After dividing out consecutive contents $c_j,c_{j+1}$, the absolute determinant becomes $M/(c_j c_{j+1})$. If it is to stay $M$ throughout, every column must be primitive.

In the coordinate chart $b/a$, the neighbours 217 and 218 have contents 19 and 197 respectively. Neither is allowed. The mediant $435/2$ is allowed but cannot be reached from the initial rays 0 and infinity by a path of allowed neighbours. Indeed the two forbidden rays are a basis. An interior ray has strictly positive integer coordinates in that basis, while any strictly exterior ray has coordinates of opposite signs up to a common sign. Their absolute determinant is at least two. Thus no edge crosses this interval boundary without using an endpoint. This is a concrete limitation on inserting arbitrary hits. It does not prove finiteness of reachable hits.

Some insertions work. The coordinate rays
$$
0,\quad -1/84,\quad -14/1177,\quad -253/21270,\quad -773/64987,\quad -1293/108704
$$
are successive neighbours, and all their images are primitive. They give an absolute-determinant-$3743$ path from $240/329$ to the earlier successful point $13029/38026$. This is a separate connecting path, not an extension of the constant-48 prefix. The verifier checks each edge.

## Genuine fixed prime-power determinants

**Theorem.** For each $m=p^e$, $e\ge1$, with $p\ge5$ prime and $p\ne767397887$, there exists an infinite path of distinct reduced rational parameters whose consecutive absolute determinants are exactly $m$, with both individual whole-space actions at infinitely many vertices. These successful dimensions can tend to infinity. In particular this works for 19 or 197 separately. As above, signed representatives give an integer-coefficient recurrence with constant signed determinant. This theorem permits a new starting pair and variable coefficients. Its parameters have numerator divisible by $p$, so it does not preserve a sextic axis at $p$.

**Dense target magnitudes.** For any open subinterval of $(0,1/2)$ and any finite dimension bound, we can find a reduced rational $t=u/v$ in it with $m\mid u$, and at least one of $t,-t$ having $W=V=+1$ and both dimensions above the bound. Apply the [joint square-count proof](joint_square_counts.md) in its $(3,2)\bmod48$ class, imposing also $(u,v)\equiv(0,1)\bmod m$. This condition makes the sextic a unit at $p$. Choose the auxiliary primes of the large-count argument outside this fixed modulus. The same binary-sextic sieve applies, and reflection gives exactly one successful orientation. The input is [Greaves's theorem, Lemma 6.2](https://arxiv.org/pdf/1810.04018#page=13). Each such $t$ has form $mx$ for a reduced $x=a/b$ whose denominator is prime to $p$.

**Path construction.** Work in $0<x<1/(2m)$ with allowed fractions defined by $p\nmid b$. In an interval bounded by neighbours at least one endpoint is allowed, since two denominators divisible by $p$ preclude determinant one. Every allowed fraction in the interval can be joined to an allowed endpoint by allowed neighbours in that interval. To see this, start with the endpoints, joined if both are allowed. Each allowed mediant has at least one allowed parent, so it belongs to the same connected graph. Every interior rational appears after finitely many subdivisions.

Start at an allowed interior vertex. Choose a neighbouring vertex close enough to it that their interval stays inside the domain, and inside that interval choose a fresh target magnitude using the preceding paragraph. Join to this target by a finite simple path of allowed vertices as above. At the new target take a smaller neighbour interval avoiding all earlier path vertices except the target. This is possible because for neighbours $x,y$ represented by primitive columns, $nx+y$ gives neighbours tending to $x$. Iterate, increasing the required dimension bound each time. This gives a simple infinite path through infinitely many targets.

At least one of the two orientations succeeds infinitely often along this path. Apply that one sign to the entire path and send each $a/b$ to $\pm ma/b$. Every image is primitive and every absolute determinant is $m$. Successes have unbounded dimensions for both spaces. Selecting the recurring sign is an existence argument. The theorem neither selects it in advance nor bounds gaps between successes.

**Open case.** The two-prime obstruction explains why this argument cannot be applied verbatim to the prescribed reduced determinant $3743$. Infinitely many separate whole actions for the original primitive path with coefficient 48, or even for a suitable variable-coefficient primitive continuation of the original seed, remain unproved here.
