# Full unit counts on small real arcs

PR #93. AI-assisted with ChatGPT. Proof supplied, independent review pending. These results give recurrence with a choice of parameter and show a limitation of specialization by real continuity. They leave open recurrence of the positive sign at the prescribed parameter alone.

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

## 2. Arbitrary blocks in any small arc

Let I be any nonempty open real arc on J. Fix a positive integer k, a finite set T of primes, and $\delta>0$. There exist distinct positive integers $a_1,\ldots,a_k$ and a positive-density set of positive integers l such that for $n_i=1+a_i l$:

* All $n_i$ are odd and $n_iP\in I$.
* The $N_{n_i}$ are pairwise coprime, prime to T, and each has at least three distinct prime factors.
* Every one of the $2^k$ words in $\{1,-1\}^k$ occurs as $(Z_{n_i}(\lambda))_i$ with a **single common unit parameter** for the word. At least $8^{-k}$ of all units modulo $\prod_i N_{n_i}$ give each prescribed word.
* One can realize all these words by a fixed finite list of rational functions of $lP$, each with $|\lambda+1|<\delta$ at every selected l. The correspondence between functions and words can change with l.

Here the word can be prescribed, whereas the value at the fixed parameter $-1$ remains undetermined.

**Real positions and separation.** Choose a point R in I where $F(1-x(R))$ is finite and nonzero. Take an open subarc about R with compact closure inside I avoiding poles and zeros. In circle coordinates write $R=P+\beta$. For A large take $a_i=A+i$. At $Q=\beta/A$ all $P+[a_i]Q$ belong to the subarc, hence this holds for Q in some nonempty open interval U, with closure still satisfying the conditions.

Put $f_i(Q)=F(1-x(P+[a_i]Q))$. The zero divisors of different $f_i$ are disjoint by the [linear-forms argument](reused_prime_patterns.md). Concretely a common zero would give $a_j U_i-a_i U_j=(a_j-a_i)P$ with $U_i,U_j$ in the single Galois orbit of sextic targets, whose sum is zero. Taking the Galois trace contradicts nontorsion. A zero of one and a pole of another is ruled out by the same calculation with $U_j=O$. Properness over the good primes shows that intersections of these divisors after reduction occur at only finitely many primes. Include them, T and the bad primes in a finite exclusion set. Require l even and divisible by the orders of P at all excluded good primes. Then each position reduces there to P where $F(0)=-1$. The original orbit always excludes 2 and 3. This proves coprimality and ensures that at a prime of one row all other $f_j(lP)$ are units.

**Obtaining enough primes without a conjecture.** On any progression of l already imposed, take $lP\in U$ arbitrarily late. For each i, the reduced denominators of the bounded rational $t_{n_i}$ tend to infinity, since the positive indices give distinct parameters by nontorsion. Thus $N_{n_i}\to\infty$ because $|f_i|$ is bounded below on the closure. Fix a visit and freeze the positive valuations of its factors by restricting l to the same class modulo the orders at the relevant prime powers one depth higher. This is possible by good reduction. Later large values on that subprogression must contain an additional prime. Iterating finitely often supplies at least three primes for each row. No infinitude of *eligible* factors is needed. The final progression still visits U with positive frequency.

**Local choices.** At each exact prime power, the following counts depend only on the displayed square classes. The last column is the seventh power modulo 29 of the ratio of the new count to the old.

| Type | $-\lambda$ square | $-\lambda$ nonsquare | Multiplier |
|---|---:|---:|---:|
| D nonsquare | 1 | 3 | 12 |
| D square, $p=1\bmod4$ | 9 | 7 | $-1$ |
| D square, $p=3\bmod4$ | 5 | 3 | $-12$ |

Indeed the zero x branch contributes one or three roots according to $-\lambda D$, and the nonzero x branches are unchanged. Here $12^2=-1\bmod29$. In any three primes we can flip the sign using one prime of the middle type, or two of the same type among the other two. Keep all remaining negative parameters locally square, giving the original value there. Different rows are independent by CRT.

For the fraction statement, sample a uniform unit. Each local column is chosen with probability one half, independently. If the middle type occurs, the sign is uniform conditional on a real residue ($\pm1$), and that event has probability at least one half. Otherwise the first three multipliers are independent choices between 1 and one of $12,-12$. Their products cover all fourth roots, since the subset sums of three numbers from $\{1,-1\}$ cover all residues modulo four. Each resulting value thus has probability at least $1/8$ even after fixing all other choices. This proves the joint lower bound.

**Fixed functions.** Choose a visit $l_0$ with the prime sets above, and one sign-flipping selection per row. Put $B(Q)=\prod_i f_i(Q)$. Let M be the product of the full prime powers at $l_0$ for all primes selected for flipping. Freeze $B(lP)/M$ modulo each of those primes at its nonzero value at $l_0$, by a further subprogression. For each subset of rows choose a coefficient c and set
$$
\lambda(Q)=-1+c B(Q)/M.
$$
At each selected prime choose c modulo that prime so that $-\lambda$ is a nonzero nonsquare if its row is to flip, and choose c zero otherwise. At every unselected prime dividing any row, $B$ has positive valuation by the zero-pole separation. Thus all other contributions are unchanged. Choose $c=b/2^h$ with integer b by CRT, imposing the desired congruences on b after multiplication by $2^h$. The least nonnegative b is bounded by the product of the selected primes independently of h. As B is bounded on U, large h ensures the required real closeness. These finitely many functions produce all relative flips on the final return set.

## 3. A condition directly on the original sign

If only finitely many odd indices in I have $W_n=+1$, then on every sufficiently late block above **every** row has nonempty eligible support $S_i$. By the [modulo-eight unit law](unit_specialization.md), the bit
$$
b_i(\lambda)={\bf1}_{H_{n_i}(\lambda)\bmod8\,\in\{5,7\}}
$$
is the nonsquare bit of the Jacobi symbol $(\lambda/S_i)$, using the product of distinct eligible primes as denominator. The supports are disjoint. All $2^k$ bit words then occur with exactly equal frequencies among common units. In fact this holds for any late block in I with pairwise coprime moduli under that hypothesis.

A missing word for a coprime block forces an empty eligible support in some row, hence $H_{n_i}(-1)=1$ exactly. A uniformity failure infinitely often with the minimum index tending to infinity would suffice. The condition detects empty support only and is stronger than the requested parity. The modulo-29 switching theorem alone does not force such a failure.

## Verification

The verifier checks the return at 4241, counts the pairs directly at $2P$, tests the local table on 63,700 prime-unit cases through 100, and tests all 27 triples of local types. All passed. The arbitrary block result uses the proof above. No full CI was run.
