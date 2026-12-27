# Pairing original cubic roots using two marked quadratic orders

PR #93. AI-assisted with ChatGPT. Proof supplied, independent review pending. There is a full rotation of the original root space at $7P$ and a rotation on a four-dimensional subspace at infinitely many indices with $t<-1$. The remaining dimension has unknown parity.

## The direct comparison preserves every direction

Use the [two quadratic orders](quadratic_order_roots.md) on $t=u/v=1-x(nP)<-1$. Write
$$
a^2=v-u,\quad b^2=v,\quad c^2=u^2+v^2,\quad
F(t)=t^6-30t^4-24t^2-1,\quad N=|v^6F(t)|,\quad
D=2uv(v^2-u^2).
$$
Take positive a, b, c. Put
$$
m_1=-2u,\quad m_2=6u(v+u),\quad s_i^2=-m_i,\quad
L_1=(u^2-v^2)^2/(9ubc),\quad L_2=ab/3.
$$
Write $K_i$ for the kernel between the class groups of $\mathbb Z[Ns_i]$ and $\mathbb Z[s_i]$. We identify both $K_i[3]$ with $X=\{w\bmod N:w^3=Dw\}$ by sending the line of $1+r s_i$ to $w=m_iL_i r$. This is the [ternary vector space](uncorrected_cubics.md). The map $s_2\mapsto f s_1$ modulo N, $f=L_1/L_2$, sends w to itself since $m_1 L_1 f=m_2 L_2$. Composing with conjugation gives negation. More generally any ring identification fixes the rational prime-power idempotents. It cannot exchange their one-dimensional ternary axes. A scalar on a nonzero ternary line cannot square to $-1$.

There is a further obstruction even for arbitrary homomorphisms of the entire 3-primary kernel $G=K_i[3^\infty]$. If an endomorphism restricts to a rotation on $X=G[3]$, it preserves the filtration
$$
V_j=G[3]\cap 3^{j-1}G,\qquad j\ge1.
$$
The quotient $V_j/V_{j+1}$ has dimension the number of cyclic factors of exact order $3^j$. Each quotient would be an $\mathbb F_9$-space, so each multiplicity must be even. Conversely this condition suffices by rotating pairs of equal factors. In particular at $7P$, $G=C_3\oplus C_9$ has a distinguished line $3G$ and no such endomorphism. The construction below acts directly on X.

## Two arithmetic elements and their cubic powers

Choose the following elements, one in each order:
$$
g_1=c+b s_1,\qquad g_2=ab+s_2.
$$
These choices were tested among several small expressions. They mark the orders with extra data. There is no assertion of a unique choice from the abstract groups.

Their norms are $a^4$ and $(3u+v)(2u+v)$ respectively. Both are units at every $p\mid N$. For the second, $2^6F(-1/2)=-567$ and $3^6F(-1/3)=-2942$. Since $N$ is prime to 6 the only possible exceptions are 7 and 1471, respectively. In these cases $1-t$ would be $3/2$ modulo 7 or $4/3$ modulo 1471, both nonsquares. This contradicts $1-t=(a/b)^2$.

For each eligible $p\mid N$ the projective group $(\mathbb F_p[s_i])^\times/\mathbb F_p^\times$, with $s_i^2=-m_i$, is cyclic of order
$$
h_p=p-\left(\frac{-m_i}{p}\right),
$$
independent of i and divisible by 3. Raise $g_i$ to $h_p/3$ in this group. Write the result as the line of $1+r_i s_i$ and take $w_i=m_i L_i r_i$ modulo p. This is well defined by the cubic identification. Lift the cubic root uniquely to the full power of p in N by simplicity. At ineligible primes use zero. CRT gives two actual vectors $A,B\in X$, in the order of the two elements. No labeling of the two opposite nonzero local roots is needed. The construction uses the local primes.

**Dependence only on the reduced orbit parameter.** Set $\gamma=2t(1-t^2)$ and $z=L_i s_i/v^2$, so $z^2=-\gamma/3$. After scaling by rational units the generators in this common local algebra are
$$
1+\frac{9t}{(t^2-1)^2}z,\qquad 1+\frac{3}{1-t}z .
$$
This follows by dividing the first by c and the second by $ab$. For a resulting line $1+r z$, the corresponding root is $w/v^2=(\gamma/3)r$. In particular the vanishing and relative sign of the two coordinates depend only on t modulo p, regardless of the valuations in N or any sign choices for the square roots.

## A rotation from two vectors, and then from four

Where A and B are independent, the rule $A\mapsto B,\ B\mapsto-A$ rotates their span. To obtain more directions, at each eligible p choose temporarily one of the opposite nonzero roots as a basis and write the coordinates of A and B as $(x_p,y_p)\in\mathbb F_3^2$. Changing the basis negates both coordinates.

For any odd function $f:\mathbb F_3^2\to\mathbb F_3$, evaluation at these pairs gives a vector in X independent of the temporary choices. Odd means $f(-x,-y)=-f(x,y)$. Call the space of resulting vectors U. Equivalently it is the ternary span of
$$
A,\quad B,\quad A^2 B/D,\quad A B^2/D,
$$
where products and division in the last two expressions use the residue ring. Indeed the four odd functions $x,y,x^2y,xy^2$ form a basis by evaluation at $(1,0),(0,1),(1,1),(1,-1)$. The last two monomials give the displayed expressions since each nonzero local basis root squares to D.

There is one independent dimension for each *occurring* nonzero projective type
$$
[1:0],\quad [0:1],\quad [1:1],\quad [1:-1].
$$
The pair $(0,0)$ contributes none. If the set of occurring types is closed under $(x,y)\mapsto(y,-x)$ then
$$
\boxed{J:f(x,y)\longmapsto f(y,-x)}
$$
is well defined on U, because a function vanishing at the occurring pairs still vanishes there after substitution. Oddness gives $J^2=-I$. In particular $JA=B$ and $JB=-A$. In the four evaluation coordinates the rule is $(a,b,c,d)\mapsto(-b,a,d,-c)$. This supplies an internal $\mathbb F_9$ action. It is generally not a ring operation on a single root.

**Exact scope.** Put $m_\tau$ equal to the number of eligible primes of type $\tau$, including a zero type for $(0,0)$. Then
$$
\dim X-\dim U=m_0+\sum_{\tau\ne0}\max(0,m_\tau-1).
$$
This construction fills X exactly when no eligible prime is invisible and each occurring type is unique. For the substitution above, the occurring set must also be closed under the indicated rotation. A missing partner does not rule out a different rotation. Whenever U rotates, $W_n=(-1)^{\dim X-\dim U}$.

There is a symmetry limitation if one uses only the ternary axes and the marked pair, forgetting prime labels and all other arithmetic. An operator canonical for those data would commute with every signed permutation fixing A and B. At a zero type one may reverse that axis. At two repeated nonzero types one may exchange the axes with the signs needed to preserve both marked vectors. Each symmetry has a one-dimensional negative eigenspace. No commuting linear map can square to $-I$ there. This restriction need not hold for constructions using further arithmetic information.

## The whole space at 7P

Here $t=-1471207920/119924401$. The [archived factors](../../data/factorizations.json) give exactly two eligible primes. The displayed roots have been divided by $v^2$ modulo p.

| p | $v_3(h_p)$ | A | B |
|---:|---:|---:|---:|
|346414885467478394713|1|308224285974361929451|38190599493116465262|
|1504836637469463028067|2|75977101270131465870|75977101270131465870|

On the first line $B=-A$, on the second $B=A$, with both nonzero. Hence A and B are independent and the two diagonal types are partners. The rotation covers all nine roots, overcoming the unequal-depth obstruction by acting only on the subgroup killed by three.

## Infinite returns

The following table uses the same normalization. Here d is the order of P modulo p and k is a residue of n modulo d.

| p | d | k | t | A | B | type |
|---:|---:|---:|---:|---:|---:|:---|
|83|39|23|51|63|0|$[1:0]$|
|197|92|59|34|0|121|$[0:1]$|
|307|163|37|268|241|66|$[1:-1]$|
|1319|654|245|934|1292|1292|$[1:1]$|
|823|426|215|816|0|0|zero|

All five primes are eligible in the indicated classes. The table and CRT give:

* $n\equiv335\bmod3588$ forces the first two rows. The span of A and B rotates, regardless of the rest.
* $n\equiv4729319\bmod63747996$ forces all four nonzero types. Thus U has dimension four and all 81 of its elements carry the rotation. This uses the vectors on the **whole** support, with no need to declare the remaining coordinates zero.
* $n\equiv4467089039\bmod4526107716$ additionally forces the zero type at 823. Here U is strictly smaller than X. This alone gives no information about the parity of the omitted dimension.

Each progression visits every open subinterval of $t<-1$ infinitely often, by the irrational rotation of the [connected real driver](unit_return_arc.md). Restricting to those visits keeps both orders imaginary. The unknown parity is precisely that of the zero and repeated directions in the formula above. Neither this proof nor the observed rotation at $7P$ settles Problem H.

## Checks

The [verifier](../../code/verify/pr93_orbit/verify_order_pair_rotation.py) checks both bad-norm exclusions, all five modular point orders and residues, the return classes, the full local calculations at $7P$ in both sets of coordinates and the rotation on the two paired types and on all four. All passed with the repository factor archive and primality helper supplied via the GitHub connector. No full CI or independent review was run.
