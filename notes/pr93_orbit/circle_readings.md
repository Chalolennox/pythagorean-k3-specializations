# Field lines on the rational circle and the size of the unseen subspace

PR #93. AI-assisted with ChatGPT. Proof and [finite independence certificate](../../code/verify/pr93_orbit/verify_circle_readings.py) supplied, independent review pending. All density statements here use rational parameter height. They give no orbit density.

## What holds unconditionally

Use $t=u/v$ primitive, $v>0$, $H(t)=\max(|u|,v)$, with circle point $((1-t^2)/(1+t^2),2t/(1+t^2))$. Put
$$
F(T)=T^6-30T^4-24T^2-1,\quad \gamma(T)=2T(1-T^2),\quad
D=v^4\gamma(t),\qquad N=|v^6F(t)|_{6'},
$$
where the subscript removes all factors of 2 and 3. Write $X(t)$ for the space of roots of $x^3=Dx\bmod N$ under ternary addition. At any prime dividing $N$, $v$ is a unit and $t$ avoids $0,\pm1$, so $D$ is a unit. There is one ternary axis per distinct eligible prime, meaning a divisor of $N$ with $(D/p)=1$. Simple roots lift at all depths. Put $d=\dim X(t)$. Pairing successive basis elements gives an additive decomposition
$$
X(t)\cong\mathbb F_9^m\oplus\mathbb F_3^\epsilon,\qquad
m=\lfloor d/2\rfloor,\qquad \epsilon=d\bmod2.
$$
Thus $\epsilon=0$ exactly when the **entire** space admits a field action, equivalently when its cardinality is a square. The action depends on choices.

Both values of $\epsilon$ occur with positive lower density and arbitrarily large $m$. Indeed take $0<u/v<1$, $(u,v)\equiv(3,8)\bmod48$, with the full sextic squarefree. Then $N\equiv3\bmod4$ and $\gcd(N,6)=1$. Reflection changes $D$ to $-D$. At primes $1\bmod4$ the two eligibility bits agree, and at primes $3\bmod4$ they differ. Thus
$$
\epsilon(t)+\epsilon(-t)=1.
$$
The [off-driver theorem](off_driver_counts.md) gives $\gg H^2$ such pairs in any fixed open subinterval of $(0,1)$ for the positive magnitude, by [Greaves's sieve as stated in Lemma 6.2](https://arxiv.org/pdf/1810.04018#page=13). The small-place factor is $+1$ on both orientations here, hence $W=(-1)^\epsilon$. Neither orientation comes from the rational driver. This is exact balance on the reflected union and does not identify the even orientation in advance. On the unrestricted circle the small-place factor must be checked separately.

## A complete normalized family

For each eligible $p$ use $Z^2=-\gamma(t)/3$ and the projective unit group of the quadratic algebra over $\mathbb F_p$. A slope $b$ denotes the line $1+bZ$. Its reading is obtained by raising to $h/3$ for $h=p-(-3\mid p)$, where the symbol is Legendre. The result $1+rZ$ represents the root $v^2\gamma(t)r/3$ modulo $p$. Define the reading as zero at a nonunit or pole if needed. For each fixed slope below such exceptions occur at only finitely many primes.

Every root is reached by a **single integer slope** $b=k$ allowed to depend on the parameter and root. Indeed each of the three outputs has $h/3$ projective preimages. The omitted point $[Z]$ has order two and maps to zero, leaving $h/3-1\ge1$ preimages of zero. Choose slopes locally and combine by CRT as in [second summation](second_summation.md). This version requires no square root of $1-t$. Constant slopes in this note use $1+kZ$. On the orbit the older $C(k)$ uses $1+3kZ/\sqrt{1-t}$.

## Normal orders

Fix a finite list of rational function slopes $b_j(T)$ over $\mathbb Q$ which are finite and give units at a root $\theta$ of $F$ in characteristic zero. Write $d_0$ for the number of eligible axes where all readings vanish. Let
$$
K=\mathbb Q(\theta),\quad B=K(\sqrt{\gamma(\theta)}),\quad
M=B(\sqrt{-3}),\quad z=\sqrt{\gamma(\theta)}\sqrt{-3}/3,\quad
u_j=\frac{1+b_j(\theta)z}{1-b_j(\theta)z}.
$$
Let $r$ be the rank of the $u_j$ in $M^\times/M^{\times3}$. In probability for rational parameters of height at most $H$,
$$
\frac{d}{\log\log H}\longrightarrow\frac12,\qquad
\frac{d_0}{\log\log H}\longrightarrow\frac{1}{2\cdot3^r},\qquad
\frac{m}{\log\log H}\longrightarrow\frac14.
$$
Convergence here means that for any fixed positive tolerance, only $o(H^2)$ parameters violate it. Consequently the same limits hold after restriction to any subset of positive lower density, including each of the two square-status classes above. Every fixed list leaves a growing number of invisible axes in this sense.

### Degree-one primes

The cubic $s^3-30s^2-24s-1$ has no rational root and has a negative real root between $-1$ and $-1/2$. Its abstract root cannot be a square in its cubic field. Hence $F$ is irreducible of degree six. The two real conjugates $\theta_0>1$ and $-\theta_0$ give opposite signs of $\gamma$, so $[B:K]=2$ and $B$ has a real embedding. Choose that embedding. Then $[M:B]=2$.

Let $L=M(\sqrt[3]{u_j}:j)$. Its group over $M$ has order $3^r$. Indeed the action on cube roots gives a subgroup of the product of copies of $\mu_3$. A character annihilates that subgroup precisely when the corresponding product of the cube roots lies in $M$, equivalently when the corresponding product of the $u_j$ is a cube there. Complex conjugation $\tau$ inverts the $u_j$ and their chosen cube roots since they have absolute value one. It inverts $\mu_3$ too, so it commutes with the group over $M$. Thus $L/B$ is Galois with group the direct product of that ternary group and $\langle\tau\rangle$. Set $E=L^{\langle\tau\rangle}$, Galois of degree $3^r$ over $B$.

Discard finitely many primes of ramification, bad reduction, poles, zero norms or nonmaximal orders in these field descriptions. At all other primes, a root of $F$ modulo $p$ with square $\gamma$ gives exactly two degree-one primes of $B$ above the corresponding prime of $K$. At either prime of $B$, invisibility is equivalent to complete splitting in $E/B$.

To see this, the projective group maps isomorphically to the norm-one group by taking the ratio of the two conjugate coordinates. Zero reading is equivalent to being a cube in that group. At $p\equiv1\bmod3$ this is the ordinary cube test in $\mathbb F_p^\times$. At $p\equiv2\bmod3$ the group has order $p+1$ and index $p-1$ prime to 3 in $\mathbb F_{p^2}^\times$, so testing cubes in the latter gives the same result. The ratios are precisely the reductions of the $u_j$, up to inversion. Thus invisibility says that Frobenius over $M$ fixes all cube roots. If Frobenius over $B$ is $(g,\tau^a)$, its power at the prime over $M$ has ternary component $g$ or $g^2$ according as the residue degree is one or two. Either condition forces $g=1$, and conversely. This proves the equivalence.

Write $a_p$ for the number of invisible roots $t\bmod p$ of $F$ with square $\gamma$. The number of degree-one primes of $E$ over $p$ is exactly $2\cdot3^r a_p$. This also covers the empty list, counting all eligible roots. By [Chebotarev, Theorem 28.9 and Remark 28.12](https://math.mit.edu/classes/18.785/2021fa/LectureNotes28.pdf#page=6) the mean number of degree-one primes over a rational prime is one. Indeed apply natural density to the normal closure and count fixed points on embeddings. The mean fixed-point count is one by transitivity. Partial summation therefore gives
$$
\sum_{p\le Y}\frac{a_p}{p}\sim\frac{\log\log Y}{2\cdot3^r}.
$$

### Passing to rational parameters

First sample all integer pairs $|u|\le H$, $1\le v\le H$ before requiring primitivity. Take $Y=H^{1/4}$. Let $I_p$ indicate $p\nmid v$ and $u/v\bmod p$ in the set of $a_p$ roots. Its mean is $\alpha_p+O(1/H)$ with $\alpha_p=a_p(p-1)/p^2$. For distinct $p,q\le Y$ the joint mean is $\alpha_p\alpha_q+O(1/H)$ uniformly. Indeed count $v$ coprime to $pq$ by inclusion-exclusion, and for each such $v$ count $u$ in at most 36 residue classes modulo $pq$. The one-prime estimate is identical. Thus the variance of the sum is $O(\log\log H+Y^2/H)$. Chebyshev gives the claimed limit for the truncated count. Restricting to primitive pairs preserves the exceptional bound $o(H^2)$. For these pairs the primes above $Y$ contribute only $O(1)$ axes since $0<|v^6 F(u/v)|\le56H^6$. The finitely many discarded primes also change the count by $O(1)$. This proves the limits.

## How many of the visible axes pair?

For $r\ge2$ take a basis of the slope classes. Orient each ternary axis temporarily. Its reading row is in $\mathbb F_3^r$, up to simultaneous sign. For any nonzero linear combination of the readings the same argument applies to the product of their projective units with the corresponding exponents. The ratio is a nontrivial class modulo cubes, so the fraction of eligible rows annihilated by this functional tends to $1/3$. More generally for $j$ independent functionals the common zero fraction tends to $3^{-j}$, by applying the proof to the $j$ products. The zero row has fraction $3^{-r}$. Each nonzero projective type has fraction $3^{1-r}-3^{-r}=2/3^r$, by imposing the $r-1$ equations for its line and removing zero. These limits hold simultaneously for the fixed finite set of types.

Every type therefore has limiting share $2/(3^r-1)<1/2$ among visible axes. As in the [pairing criterion](summation_kernel.md), order the visible axes in blocks by type, discarding one if necessary, and match the two halves. For almost all parameters each matched pair has two nonproportional rows and hence a nonzero two-column minor. Use those two readings on that pair to transport the field action. The choice of columns can differ between pairs. This covers all but at most one visible axis. Zero rows cannot enter such a pair. Thus the limiting fraction paired by this construction is exactly $1-3^{-r}$. An unrestricted action can also use other coordinates.

## An explicit independent list

Use the two normalized slopes from the [order pair](order_pair_rotation.md), followed by twelve constant slopes,
$$
\frac{9T}{(T^2-1)^2},\qquad\frac{3}{1-T},\qquad 1,2,\ldots,12.
$$
The [verifier](../../code/verify/pr93_orbit/verify_circle_readings.py) gives 14 triples $(p,t,z_p)$ with $F(t)=0$, $3z_p^2=-\gamma(t)$ and $p\equiv1\bmod3$. Simplicity lifts the indicated root and square roots to $\mathbb Q_p$ by Hensel's lemma, including $\sqrt{-3}$ and hence $\sqrt{\gamma(t)}$. Thus these are reductions of embeddings of $M$. All the ratios are units there. Raising each to $(p-1)/3$ and writing the result in the three cube roots of unity gives a ternary row. Any global cube relation must annihilate all rows. Exact elimination gives rank 14. In particular the limiting invisible fraction is $1/4782969$ and the paired fraction is $4782968/4782969$. These are asymptotic statements with no practical height threshold asserted.

Run `python code/verify/pr93_orbit/verify_circle_readings.py` from the repository root. The finite computation certifies independence only. The density and pairing conclusions follow from the arguments above.
