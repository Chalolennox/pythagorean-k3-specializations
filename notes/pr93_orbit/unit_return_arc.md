# Full unit counts on small real arcs

PR #93. AI-assisted with ChatGPT. Proof given, independent human review pending. These results give recurrence with a choice of parameter and show a limitation of specialization by real continuity. They leave open recurrence of the positive sign at the prescribed parameter alone.

Use the [unit specialization](unit_specialization.md) on $J:y^2=x^3-2x^2+2x$, $P=(1,1)$. Write $t_n=1-x(nP)=u/v$ in lowest terms, $F(t)=t^6-30t^4-24t^2-1$, $N_n=|v^6 F(t_n)|$ and $D_n=2uv(v^2-u^2)$. For a parameter with denominator prime to $N_n$, let $H_n(\lambda)$ count the ordered solutions modulo $N_n$ of
$$
x^3=D_n x,\qquad y^3=-\bigl(\lambda D_n+(1-\lambda)x^2\bigr)y.
$$
Write $Z_n(\lambda)=H_n(\lambda)^7\bmod29$. The target is $Z_n(-1)=W_n=+1$ infinitely often. For general units Z can be any fourth root of unity modulo 29.

## 1. One fixed perturbation, with an exact opposite sign

Put $p=4241$, $L=1029p=4363989$ and
$$
\lambda_*(t)=-1+F(t)/4241.
$$
For every positive $n\equiv2\bmod L$ both arguments below are units after reduction, and
$$
\boxed{9H_n(\lambda_*(t_n))=7H_n(-1),\qquad Z_n(\lambda_*(t_n))=-W_n.}
$$
The same count identity holds for the fixed integer parameter $-4241^2$, which is a nonunit on this progression.

**Proof.** The [verifier](../../code/verify/pr93_orbit/verify_unit_return_arc.py) checks that P has order 1029 modulo p and that $F(3/4)/p\equiv2691\bmod p$. The kernel of reduction from $p^2$ to p has order p at this good prime, by the local parameter at the identity. Thus $nP=2P\bmod p^2$, $t_n=3/4\bmod p^2$, and p divides $N_n$ exactly once. The quotient defining $\lambda_*$ is taken before reducing modulo $N_n$ and its remaining denominator divides $v^6$. At every other full prime power in $N_n$ the parameter is $-1$. At p, $D_n$ is a square unit since $2t_n(1-t_n^2)$ is one. Also $-1$ is a square and $-\lambda_*(t_n)\equiv1551$ is a nonsquare. Therefore the p count changes from 9 to 7. The nonunit parameter gives 7 as well, since at p it vanishes and the zero x branch allows only $y=0$. At other primes its negative is a unit square, which gives exactly the count at $-1$ by simple lifting. Finally $7^7=1$ and $9^7=-1$ modulo 29. No primes of the complementary cofactor need to be determined.

**Small arc.** Let $\theta$ be the unique real zero of F in $(-6,-5)$, by the endpoint signs and strict decrease. For every $\delta>0$, choose an open real arc above $-6<t<-5$ on one side of $\theta$ with $0<|F(t)|<4241\delta$. Such points lie on J since $(1-t)(1+t^2)>0$. The real locus is connected since the driver cubic has one real root. Translation by any nonzero multiple of P is an irrational circle rotation by [nontorsion](reused_prime_patterns.md). Thus the progression visits each such arc with positive relative frequency. One can restrict to odd n by taking $n\equiv2+L\bmod 2L$.

At every such visit exactly one of the two unit counts gives $+1$ after the seventh power, and $0<|\lambda_*(t_n)+1|<\delta$. In particular, either the target holds infinitely often in that arc or the perturbed count gives $+1$ at every sufficiently late visit of the progression. The perturbation can tend to zero in the real topology and still change the sign at each visit. It stays nontrivial at p.

**Three eligible primes on one explicit progression.** For this example only, we can also prescribe eligibility. The verifier gives the following data with $d=\operatorname{ord}(P\bmod p)$. Each last entry is the Legendre symbol at $t_a$.

| $p$ | $d$ | $a$ | $F(t_a)/p\bmod p$ | $(2t_a(1-t_a^2)/p)$ |
|---:|---:|---:|---:|---:|
| 83 | 39 | 23 | 52 | +1 |
| 307 | 163 | 3 | 226 | +1 |
| 6907 | 1151 | 6 | 873 | +1 |
| 4241 | 1029 | 2 | 2691 | +1 |

For each prime the script adds P modulo $p^2$ up to $(d-1)P$, checking unit denominators and final reduction $-P\bmod p$. This rules out an earlier return to O. The quotient is nonzero, and $D_n=v^4\,2t_n(1-t_n^2)$. Thus $n\equiv a\bmod dp$ preserves valuation one and eligibility. Combining oddness with the first three rows gives
$$
 n\equiv1944848089488977\pmod{2575511269786338}.
$$
Adding the last row gives
$$
 n\equiv2125816069373383942487\pmod{3746500950241203794094}.
$$
The shared factor 3 of 39 and 1029 is compatible since $23\equiv2\bmod3$. Both classes meet every open arc with positive frequency. The three fixed eligible primes contribute $-1$ to the original sign, and with 4241 the four together contribute $+1$. On the latter class the unit counts below are exactly uniform over the four residues, because 83 supplies an order-four multiplier and 4241 supplies $-1$. Determining the original sign still requires the parity of the remaining eligible support.

## 2. Prescribing blocks by varying the common unit in any small arc

Let I be any nonempty open real arc on J. Fix integers $k\ge1$, $r\ge3$, a finite set T of primes, and $\delta>0$. There exist distinct positive integers $a_1,\ldots,a_k$ and a positive-density set of positive integers l such that for $n_i=1+a_i l$:

* All $n_i$ are odd and $n_iP\in I$.
* The $N_{n_i}$ are pairwise coprime, prime to T, and each has at least $r$ distinct prime factors $3\bmod4$ of odd valuation, fixed on a common progression.
* Every one of the $4^k$ words in $G^k$, $G=\{1,12,-1,-12\}\bmod29$, occurs as $(Z_{n_i}(\lambda))_i$ with a **single common unit parameter** for the word. At least $8^{-k}$ of all units modulo $\prod_i N_{n_i}$ give each prescribed word. For fixed k the proportions approach $4^{-k}$ uniformly as the requested r increases, on the corresponding return sets.
* One can realize all these words by a fixed finite list of rational functions of $lP$, each with $|\lambda+1|<\delta$ at every selected l. The correspondence between functions and words can change with l.

Here the word can be prescribed, whereas the value at the fixed parameter $-1$ remains undetermined.

**Real positions and separation.** Choose a point R in I where $F(1-x(R))$ is finite and nonzero. Take an open subarc about R with compact closure inside I avoiding poles and zeros. In circle coordinates write $R=P+\beta$. For A large take $a_i=A+i$. Using a fixed real lift of $\beta$, at $Q=\beta/A$ all $P+[a_i]Q$ belong to the subarc, hence this holds for Q in some nonempty open interval U, with closure still satisfying the conditions.

Put $f_i(Q)=F(1-x(P+[a_i]Q))$. The zero divisors of different $f_i$ are disjoint by the [linear-forms argument](reused_prime_patterns.md). Concretely a common zero would give $a_j U_i-a_i U_j=(a_j-a_i)P$ with $U_i,U_j$ in the single Galois orbit of sextic targets, whose sum is zero. Indeed, $g(s)=s^3-30s^2-24s-1$ is irreducible by the rational root test and has a negative root between $-1$ and $-1/2$. A root is therefore not a square in its cubic field. Adjoining its square root gives degree six, and the norm of $(1-t)(1+t^2)$ is $F(1)F(\mathrm i)F(-\mathrm i)=-3456$, so adjoining the y-coordinate doubles the degree. The twelve targets pair under negation. Summing the relation over a common finite Galois group would kill both targets and give a nonzero multiple of P equal to O, impossible. A zero of one and a pole of another is ruled out by the same calculation with $U_j=O$. Properness over the good primes shows that intersections of these divisors after reduction occur at only finitely many primes. Include them, T and the bad primes in a finite exclusion set. Require l even and divisible by the orders of P at all excluded good primes. Then each position reduces there to P where $F(0)=-1$. The original orbit always excludes 2 and 3. This gives coprimality and ensures that at a prime of one row all other $f_j(lP)$ are units.

**Forcing any finite number of primes.** Here are two proofs of the step raised in [review](https://github.com/Chalolennox/pythagorean-k3-specializations/pull/93#issuecomment-8130135206). The second strengthens the conclusion. Throughout, a progression is a full residue class intersected with the positive integers.

*Freezing exact powers.* Let $l_0$ lie in the current class of step $M$. For any finite collection of hits $p^e\Vert N_{1+a_i l_0}$, refine to
$$
 l\equiv l_0\pmod {M'},\qquad
 M'=\operatorname{lcm}\bigl(M,\ d_p p^e\ \text{for all chosen hits}\bigr),
 \qquad d_p=\operatorname{ord}(P\bmod p).
$$
All these primes are at least 5. Successive reduction kernels have order $p$, so $[M']P=O\bmod p^{e+1}$. In particular each affected row point agrees with its old value modulo $p^{e+1}$. Monicity gives $p\nmid v$ at a hit, since the homogeneous value at $v=0$ is $u^6$. Thus the point is affine there, $t$ stays integral and $F(t)$ retains valuation exactly $e$. Multiplication by $v^6$ does not change it. One common anchor makes all congruences compatible even when periods have common factors. Every refinement still gives an irrational rotation on the real circle.

*Staying inside U.* For each row there are only finitely many visits with reduced denominator $v$ below any given bound. Indeed $t$ stays bounded on the compact closure, and equal parameters at two positive indices imply equality of the points up to sign, impossible for distinct indices by nontorsion. Since $|f_i|$ has a strictly positive minimum there, $N_{1+a_i l}\to\infty$ along visits to U. Freeze **all** prime powers in every row of one visit. At every sufficiently late visit to U on the refinement, simultaneously for all rows,
$$
 N_{1+a_i l}=N_{1+a_i l_0}\,C_i(l),\qquad C_i(l)>1,\qquad
 \gcd(C_i(l),N_{1+a_i l_0})=1.
$$
Thus each row gains a distinct prime. Starting with a visit where every value exceeds one, two such refinements and a final freeze suffice for three fixed primes in each row. This argument needs no assertion about the distribution of prime factors.

*Strengthening by changing the real sign.* For odd $n$ the [dyadic calculation](boundary_reciprocity.md) gives $u$ even and $v$ odd. Hence the signed value $F_n=v^6 F(t_n)$ is $-1\bmod4$. Define
$$
 \mathcal I_n=\{p\equiv3\bmod4:v_p(N_n)\ \text{odd}\}.
 \qquad (-1)^{|\mathcal I_n|}=-\operatorname{sgn}F_n .
$$
The last identity follows by reducing $|F_n|$ modulo four. We adapt the [earlier octic argument](../nodal_fourfold_private_inert_escape_anchor.md) to the sextic, one row at a time. Fix a row i and any current progression. Choose an anchor $l_0$ in it and freeze every prime in $\mathcal I_{1+a_i l_0}$ to its exact depth. On the refinement the row point still runs densely around the real circle, since its step is $[a_i M']P$. Both signs occur on open sets, by $F(0)<0<F(-6)$ and the real driver equation. Choose a visit with the opposite sign. Its set $\mathcal I_{1+a_i l}$ contains the frozen set and has opposite cardinality parity, hence contains at least one further prime. Freeze the enlarged set there and repeat. Previously frozen hits in other rows persist under every refinement.

These intermediate visits may leave U. After at most $kr$ sign changes, a single progression forces at least $r$ fixed primes of this kind per row at **every** index in the class. Only now intersect with $lP\in U$. For the step $M_*$ at this stage the density among all positive l is $\mu(U)/M_*>0$ by equidistribution, with $\mu$ normalized circle measure. The primes avoid T and are private to their rows by separation. No uniform lower bound in r is asserted. The construction gives no control of their eligibility.

In particular, for a single row the sign-change argument applies in **every odd arithmetic progression** (all its terms odd). To obtain $r$ primes outside any prescribed finite set, first force $r$ plus the size of that set. Any nonempty open arc can then be imposed on the final progression. The primes are fixed on that progression and need not be new at each visit.

**Local choices.** For $p\mid N_n$ we have $p\nmid D_n$, by evaluating the homogeneous sextic at $u=0$, $v=0$ and $u=\pm v$ and excluding 2 and 3. At each exact prime power, the following counts depend only on the displayed square classes. The last column is the seventh power modulo 29 of the ratio of the new count to the old.

| Type | $-\lambda$ square | $-\lambda$ nonsquare | Multiplier |
|---|---:|---:|---:|
| D nonsquare | 1 | 3 | 12 |
| D square, $p=1\bmod4$ | 9 | 7 | $-1$ |
| D square, $p=3\bmod4$ | 5 | 3 | $-12$ |

Indeed the zero x branch contributes one or three roots according to $-\lambda D$, and the nonzero x branches are unchanged. Here $12^2=-1\bmod29$. Among any three primes we can flip the sign using one prime of the middle type if present, and otherwise two primes of the same type. Keep all remaining negative parameters locally square, giving the original value there. Different rows are independent by CRT.

**Distribution over common units.** Write $G=\{1,12,-1,-12\}$ in the order of the powers of 12 modulo 29. Sample a uniform unit modulo one row. Each local column is chosen independently with probability one half by CRT and the equal numbers of square and nonsquare units. In exponent coordinates modulo four, the starting value is fixed and each prime adds either zero or its step with equal probability. The middle type has step 2. The first and last types have steps $1,-1$ respectively. There are $m\ge r$ of these latter steps, since primes $3\bmod4$ cannot be of middle type.

If a middle type occurs, one step 2 and one odd step give the uniform distribution on all four residues, even after conditioning on everything else. Otherwise, replacing each negative step by a positive step and a fixed shift shows that the exponent has the law of a translate of $\operatorname{Bin}(m,1/2)$ modulo four. With $\mathrm i^2=-1$, the probability before translation at residue j is
$$
 2^{-m}\!\!\sum_{h\equiv j\bmod4}\binom mh
 =\tfrac14+\tfrac12\operatorname{Re}\left(\mathrm i^{-j}
 ((1+\mathrm i)/2)^m\right).
$$
This follows by the fourth-root filter, since $m>0$. The real part has absolute value at most $2^{-m/2}$, with a further factor $1/\sqrt2$ for odd m. Thus every probability differs from $1/4$ by at most $\eta_r=2^{-1-\lceil r/2\rceil}$. The row moduli are pairwise coprime, so each word in $G^k$ has probability between $(1/4-\eta_r)^k$ and $(1/4+\eta_r)^k$. For $r=3$ the lower bound is $8^{-k}$. These bounds concern units at each selected block. They do not estimate how often any particular word occurs at $-1$ as l varies.

**Fixed functions.** Choose a visit $l_0$ with the prime sets above, and select three of the forced primes $3\bmod4$ per row. The subset sums of three steps in $\{1,-1\}$ cover all four residues modulo four (after translation they are $0,1,2,3$). Thus any relative multiplier in G is available in each row. Put $B(Q)=\prod_i f_i(Q)$. Let M be the product of the full prime powers at $l_0$ for all $3k$ selected primes. At a selected $p^e\Vert M$ only its own row vanishes modulo p and all other factors are units. Refine by $d_p p^e$ at each such prime as above. All factors are integral and unchanged modulo $p^{e+1}$, so $B(lP)/M$ retains its nonzero residue modulo p. For each of the $4^k$ relative words, fix one realizing subset per row, choose a coefficient c and set
$$
\lambda(Q)=-1+c B(Q)/M.
$$
At each selected prime choose c modulo that prime so that $-\lambda$ is a nonzero nonsquare if the prime belongs to that subset, and choose c zero otherwise. At every unselected prime dividing any row, $B$ has positive valuation by the zero-pole separation. Thus all other contributions are unchanged. Choose $c=b/2^h$ with integer b by CRT, imposing the desired congruences on b after multiplication by $2^h$. The least nonnegative b is bounded by the product of the selected primes independently of h. As B is bounded on U, large h ensures the required real closeness. These finitely many functions produce all relative multipliers on the final return set.

## 3. A condition directly on the original sign

If only finitely many odd indices in I have $W_n=+1$, then on every sufficiently late block above **every** row has nonempty eligible support $S_i$. By the [modulo-eight unit law](unit_specialization.md), the bit
$$
b_i(\lambda)={\bf1}_{H_{n_i}(\lambda)\bmod8\,\in\{5,7\}}
$$
is the nonsquare bit of the Jacobi symbol $(\lambda/S_i)$, using the product of distinct eligible primes as denominator. The supports are disjoint. All $2^k$ bit words then occur with exactly equal frequencies among common units. In fact this holds for any late block in I with pairwise coprime moduli under that hypothesis.

A missing word for a coprime block forces an empty eligible support in some row, hence $H_{n_i}(-1)=1$ exactly. A uniformity failure infinitely often with the minimum index tending to infinity would suffice. The condition detects empty support only and is stronger than the requested parity. The modulo-29 switching theorem alone does not force such a failure.

## Verification

The verifier checks the return at 4241, counts the pairs directly at $2P$, tests the local table on 63,700 prime-unit cases through 100, and tests all 27 triples of local types. It also checks the four eligible hits, the two combined progression classes and the distribution bound for $1\le m\le64$ with every number of negative steps. All passed with Python 3.12.16 in about 1.6 seconds. Run `python3 -I code/verify/pr93_orbit/verify_unit_return_arc.py` from the repository root (standard library, assertions enabled). The infinite statements use the arguments above. These finite checks do not constitute human review or a full CI run.
