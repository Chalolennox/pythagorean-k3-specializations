# Square cubic counts off the rational driver

PR #93. AI-assisted with ChatGPT. Proof given using the cited binary form sieve, independent human review pending. This combines the reflection identity in the [paper](../../paper/paper.md) and the [cubic count](norm_parity_cubic.md) with the squarefree sieve for a binary sextic. It does not settle Problem H on the orbit.

## Theorem

Write $t=u/v$ in lowest terms with $v>0$ and set
$$
F(u,v)=u^6-30u^4v^2-24u^2v^4-v^6,\quad N=|F(u,v)|,\quad
D=2uv(v^2-u^2),\quad
A(t)=\#\{z\bmod N:z^3=Dz\}.
$$
Fix any open interval $I\subset(0,1)$ and any integer $k\ge0$. For all sufficiently large H there are $\gg_{I,k}H^2$ distinct positive rational parameters $t\in I$ of height at most H such that:

* Neither t nor $-t$ comes from any rational point of the driver $y^2=x^3-2x^2+2x$ under $t=1-x$.
* Both counts $A(t),A(-t)$ are at least $3^k$. Exactly one is a square, the other three times a square.
* On these pairs the square member has original global root number $+1$ and the other member has root number $-1$.

In particular the square counts are unbounded. The assertion locates a square member in each pair, without prescribing its orientation. The lower bound has the same order of growth as the number of rationals of height at most H.

## Reflection, local signs and exclusion

Start with $0<u<v$ and $(u,v)\equiv(3,8)\bmod48$. Then $F<0$, $F\equiv1\bmod8$, $3\nmid F$, and $\gcd(N,D)=1$. For the last assertion use the values at $u=0,v=0,u=\pm v$ and primitivity. Thus $N\equiv7\bmod8$.

Both parameters have 2-adic valuation $-3$. The driver requires $y^2=(1-t)(1+t^2)$. For either sign its right-hand side has odd valuation $-9$, impossible even over $\mathbb Q_2$.

Retain squarefree N. For each $p\mid N$ the two local cubics have one or three roots according as $D$ or $-D$ is nonsquare or square. Their counts multiply to 1 or 9 at $p\equiv1\bmod4$ and to 3 at $p\equiv3\bmod4$. Hence
$$
A(t)A(-t)\equiv N\equiv3\pmod4.
$$
Each count is a power of 3 by CRT, so exactly one exponent is even. In the integer equation $z^3-Dz=hN$, each root represented by $0\le z<N$ gives exactly one integer h. This establishes the same assertion for that count.

For the [original global sign](../../code/root_number_formula.py) the primitive triple is $(v^2-u^2,\pm2uv,v^2+u^2)$. For both signs the circle coordinates reduce to $(15,0)\bmod16$ and the first coordinate is 1 modulo 3. Thus $w_2=-1,w_3=1$ and $(2/(v^2+u^2))=1$. Consequently the sign is $(-1)^a$ when the count is $3^a$. This local check matters away from the orbit.

## Infinitely many pairs

Use Greaves's binary form sieve in the congruence and region version of [Lemke Oliver and Thorne, *Rank growth of elliptic curves in nonabelian extensions*, Lemma 6.2](https://arxiv.org/pdf/1810.04018#page=13). Choose an open disk with closure inside $0<u<v<1$, $u/v\in I$, and dilate by H. The sextic is separable, with discriminant $2^6 3^{18}23^2$ at $v=1$. There is no fixed prime square on the residue class. At 2 and 3 the value is a unit, and at every other prime we can further prescribe $(u,v)\equiv(1,0)$ modulo that prime by CRT. The sieve therefore yields a positive constant times $H^2$ asymptotically. Every squarefree value forces a primitive pair since any common prime divides F to at least the sixth power. This establishes the claim for $k=0$.

## Forcing large counts on both sides

There are infinitely many primes p with a simple root r of $F(T,1)$ in $\mathbb F_p$ where both $-1$ and $2r(1-r^2)$ are nonzero squares. To see this, fix a root $\theta$ in characteristic zero and take an integral primitive element of $\mathbb Q(\theta,i,\sqrt{2\theta(1-\theta^2)})$. Its monic minimal polynomial h has a root modulo infinitely many primes. Indeed after translation let $c=h(0)\ne0$. For any proposed finite list with product L, the integer $h(cLj)/c$ is 1 modulo L and has absolute value greater than 1 for large j. A prime divisor lies outside the list. Express the three generators as rational polynomials in the primitive element and exclude primes dividing denominators, the sextic discriminant or 6. Reducing the identities at such a root gives the required squares. The root cannot be $0,\pm1$.

Select k distinct such primes outside the prior modulus. At each, impose $v\equiv1\bmod p^2$ and a lift of $u\equiv r\bmod p$ for which $p^2\nmid F(u,1)$. Simplicity excludes just one of the p lifts. Both reflected cubics now have three roots at each selected prime. Apply the same sieve to the enlarged class. The new primes are forced to depth one and all other local checks are unchanged. This establishes the theorem.

## Approximation to the orbit pair at 2P

One can instead require $(u,v)\equiv(3,4)\bmod M$ for **any fixed multiple M of 48** and take I as small as desired around $3/4$. Here the driver exclusion needs a separate prime. Choose an odd prime $\ell\nmid M$ and impose $(u,v)\equiv(1,\ell)\bmod\ell^2$. The sextic is a unit at $\ell$ and the driver right-hand side has valuation $-3$ there for either sign. At primes dividing M there is no fixed square divisor since $F(3,4)=-23\cdot4241$ is squarefree. The same reflection and sieve proofs apply, and the mod-16 circle coordinates are now $(15,8)$ for either sign, still with $w_2=-1$. The extra large-count primes can be chosen away from $M\ell$.

Thus even after specifying arbitrary finite congruence precision around the pair from $t(2P)$ and its reflection, the conclusion holds off the driver. It does not select which member is positive, and it imposes a local obstruction at an additional place. No intersection with the driver is claimed.

## Examples and checks

The [verifier](../../code/verify/pr93_orbit/verify_off_driver_counts.py) checks the discriminant, original local factors and examples. It directly enumerates both cubics at $\pm3/8$ with modulus 1301671 and obtains 9 and 3 roots respectively. At $\pm51/440$ the counts are 3 and 81, obtained by CRT. A further check covers the squarefree pairs in the indicated residue class with $v<600$. These finite checks use the repository formula, not a separate root-number engine. Python 3.10+, SymPy and assertions. The infinite statement uses the cited theorem.
