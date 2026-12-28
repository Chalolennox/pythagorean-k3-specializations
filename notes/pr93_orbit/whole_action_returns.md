# Starting a progression at two whole-space rotations

PR #93. AI-assisted with ChatGPT. Proof and [finite verifier](../../code/verify/pr93_orbit/verify_whole_action_returns.py) supplied, independent review pending. This concerns a new progression through $k=1$, distinct from the progression in [sum transport](sum_transport.md).

## What actually returns

Let $J:y^2=x^3-2x^2+2x$, $P=(1,1)$ and $t_n=1-x(nP)=u/v$ in lowest terms. A prime $p\ge5$ contributes one ternary direction to the [original cubic space](norm_parity_cubic.md) $X_n$ if and only if $t_n$ is finite modulo p and
$$
t_n^6-30t_n^4-24t_n^2-1=0,\qquad
\left(\frac{2t_n(1-t_n^2)}p\right)=1
$$
there. This test depends only on $nP\bmod p$. A pole cannot contribute, by the leading coefficient of the sextic. Even at repeated factors each direction occurs only once. The [class group description](quadratic_order_roots.md) identifies $X_n$ with $K_n[3]$.

At $6P$ and $7P$ the [two full rotations](f9_orbit_values.md) have exactly two ternary directions apiece. Their respective eligible prime sets, checked by the [source verifier](../../code/verify/pr93_orbit/verify_sum_transport.py), are
$$
S_6=\{6907,42860533277935211047396357\},\qquad
S_7=\{346414885467478394713,1504836637469463028067\}.
$$
For a finite set S of primes at least 5 containing both sets, let $X_n(S)$ mean the subspace supported on S. Define
$$
M_S=\operatorname{lcm}_{p\in S}\operatorname{ord}_{J(\mathbb F_p)}P,
\qquad k=1+M_S j,\qquad j\ge0.
$$
All primes used have good reduction. For $a=6,7,13$ one has $akP=aP$ modulo every prime of S. Thus for $a=6,7$,
$$
X_{ak}(S)\simeq X_a\simeq\mathbb F_9.
$$
The identification uses the normalized cubic coordinate $w/v^2$ modulo each prime and unique lifting, so different denominators or valuations do not affect it. It carries the original rotations to the whole restricted spaces. The two spaces are also direct summands of the respective full spaces.

For **every finite cutoff** this constructs simultaneous returns with the exact two original eligible primes through the cutoff and the source primes. Taking increasing cutoffs yields a sequence of indices with every fixed prime eventually matching the seed. This coordinatewise convergence gives no parity limit by itself.

## At least 32 independent additional choices

Now fix $S=S_6\cup S_7\cup\{p:5\le p\le8640,\ p\text{ prime}\}$. On the same progression there is a set B of 32 additional primes such that each prime may independently be prescribed to contribute at just one of $6kP,7kP,13kP$, or at none. Every prescription occurs on an infinite subprogression.

**Proof.** The verifier supplies 48 distinct primes $p\notin S$ with distinct prime periods $q=\operatorname{ord}_{J(\mathbb F_p)}P>8640$. For each row $(p,q,r,t)$ it verifies the order by ordinary addition, the residue $t_r=t\bmod p$, and the following table by testing all three points.

| Residue of k modulo q | Indices with an eligible contribution from p |
|---|---|
| $1$ | none |
| $r/6$ | $6k$ only |
| $r/7$ | $7k$ only |
| $r/13$ | $13k$ only |

Division in the table is in $\mathbb F_q$. To combine these choices with the return condition we need $q\nmid M_S$.

For a prime $\ell\le8640$ in S, $J(\mathbb F_\ell)$ has even order because of $(0,0)$ and has at most $2\ell+1$ points by counting the possible ordinates. An odd prime divisor of this order is at most $\ell$, hence cannot be any of the 48 periods. For the three larger primes in S, the verifier checks
$$
\prod_{\text{17 smallest periods }q}q
>
\prod_{\ell\in S,\ \ell>8640}(2\ell+1).
$$
Consequently at most 16 distinct periods can divide the product of the three remaining group orders. At least 32 periods are coprime to $M_S$. Take B from any 32 such rows. This is an existence argument and does not specify which 32. The Chinese remainder theorem combines any table choices on B with $k=1\bmod M_S$. This proves the claim.

In particular, for every $b,c\ge0$ with $b+c\le32$ there is a progression with
$$
\dim X_{6k}(S\cup B)=2+b,\qquad
\dim X_{7k}(S\cup B)=2+c.
$$
Taking $b=c=16$ proves that both full spaces have dimension at least 18 simultaneously infinitely often, even while their restrictions to S remain the original two-dimensional spaces.

## What would suffice for whole-space returns

For $a=6,7$ write $e_a(k)$ for the number of eligible primes outside S. Then
$$
W_{ak}=(-1)^{e_a(k)}.
$$
The original rotation extends to all of $X_{ak}$ exactly when $e_a(k)$ is even. Necessity follows from the even total dimension of any vector space over $\mathbb F_9$. For sufficiency pair a basis of the complementary directions and rotate each pair. It would therefore suffice to prove evenness for one branch infinitely often. No requirement that all extra directions disappear is needed.

Even and odd counts on B do not decide this question. Primes outside $S\cup B$ may compensate. The example proves that preserving the seed primes does not keep the full dimension fixed. It neither excludes a progression of whole-space actions nor proves one.
