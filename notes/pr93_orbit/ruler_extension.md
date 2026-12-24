# How far the ruler encoding extends

PR #93. AI-assisted with ChatGPT (GPT-6). **Proof given, independent human review pending.** The explicit finite certificate is an observation verified by modular arithmetic. The all-level conclusion for actual eligible hits remains open. A [subsequent isogeny argument](ruler_isogeny.md) gives a conditional theorem under a single primitive-point density prediction.

## A twelve-level measurement on the original odd orbit

Use the [three-position progression](dyadic_levels.md) and the lcm $L$ defined there. Put $A=7438520765-4L$. The [verifier](../../code/verify/pr93_orbit/verify_ruler_extension.py) exhibits an actual eligible odd-index hit at every level $s=v_2(\operatorname{ord}_p(P))$ from 3 to 14. Each prime is 1 modulo 4, so each eligible hit contributes to both the eligible sign and the common correction regardless of valuation.

| $s$ | $p$ | $r_p$ | Eligible $a$ | Offset $c_s$ |
|---:|---:|---:|---:|---:|
| 3 | 1229 | 616 | 137 | 0 |
| 4 | 4021 | 2064 | 1507 | 2 |
| 5 | 7349 | 3616 | 2421 | 14468 |
| 6 | 16381 | 8256 | 3331 | 1826 |
| 7 | 74101 | 37248 | 2185 | 24584 |
| 8 | 78277 | 13056 | 5037 | 10732 |
| 9 | 458981 | 229888 | 41119 | 134750 |
| 10 | 2564053 | 1283072 | 152319 | 11446206 |
| 11 | 20357 | 10240 | 1481 | 20616 |
| 12 | 727541 | 364544 | 123691 | 598506 |
| 13 | 14043973 | 7020544 | 693417 | 15645544 |
| 14 | 360637 | 180224 | 15189 | 766484 |

Let $S$ contain the primes from 5 through 10,000 and the nine displayed additional primes. This is a selected finite set with gaps above 10,000. Let $U$ be the lcm of $L$ and the odd parts of the periods in the table. Then $U/L=68877947$ is odd. Use the single subprogression

$$
n_j=A+4Uj,\qquad j=1,2,\ldots
$$

The old $k+1$ equals $(U/L)j$, so its ruler height is exactly $h=v_2(j)$. On the twelve positions $n_j+c_s$ in table order, the negative bits of the product restricted to $S$, for either the eligible sign or the common correction, are

$$
\boxed{\left(\mathbf1_{h\ge1},\ \mathbf1_{h\ge2},\
        \mathbf1_{h=2},\ \mathbf1_{h=3},\ldots,\mathbf1_{h=11}\right).}
$$

This distinguishes **all 13 values of $\min(h,12)$**. The last bit has period 4096 in $j$, so the vector has least period 4096. This is an encoding by separated even offsets. It does not assert twelve successive gap-two positions or an identity for the unrestricted prime product.

**Certificate.** For each row the code checks primality by trial division and the exact period by testing $[r_p]P=O$ and $[r_p/q]P\ne O$ for every prime divisor $q$ of $r_p$. At offset $c$ the reachable indices modulo each period $r$ are precisely the residues equal to $A+c$ modulo $\gcd(4U,r)$. The verifier intersects these with the [complete base census](../data/pr93_dyadic_levels.csv) and tests all reachable residues at the added primes. At each listed offset only the assigned prime and residue can hit, and the Legendre symbol there is +1. The congruences then repeat modulo $2^{14-2}$ in $j$, and all 4096 phases are tested. The finite certificates require no assertion that the witness search was exhaustive.

**Why move the third position?** At the old offset 4, 7349 still enters exactly at height two. However 360637 also enters there exactly at $j\equiv1588\bmod4096$. This is a height-two class, so the two signs cancel on it. The new offset 14468 preserves the desired test and removes this extra hit within $S$. This distinction matters when enlarging any finite product.

## A criterion for arbitrarily high resolution

Call a prime accessible if an odd multiple of $P$ hits an eligible sextic root modulo it. Consider measurements of individual eligible-prime indicators at fixed even translates of starts $A+4LMj$ with $M$ positive and odd. The finite list of primes, translates and multiplier may depend on the resolution. The following are equivalent.

1. The levels $s_p$ of accessible primes are unbounded.
2. For each $H\ge1$ a finite measurement of this kind determines $\min(v_2(j),H)$ for every positive $j$.

**Proof.** Given an accessible $p$ with $s=s_p\ge H+2$, choose $M$ divisible by the odd part of $r_p$. Choose an even offset $c\ge0$ with $A+c\equiv a\bmod r_p$ for an eligible odd residue $a$. The indicator along $A+c+4LMj$ has period $T=2^{s-2}$. At $j=T$ it is one, and at $j=T/2$ it is zero by [half-period exclusion](dyadic_levels.md). Its least period is $T$. Its $T$ cyclic translates, realized with offsets $c+4LMt$ for $0\le t<T$, distinguish every phase modulo $T$, since two equal phase vectors would give a shorter period. This recovers the capped height. The same proof works with only split primes if accessibility and the measurement list are both restricted to split primes.

Conversely, if the levels are bounded by $s_0$, every such finite vector has a period $2^d b$ with $b$ odd and $d=\max(0,s_0-2)$, by taking a common multiple of the individual periods in $j$. Its values at $j=2^d b$ and $2^{d+1}b$ agree despite different heights capped at $d+1$. This proves the criterion. It concerns individual prime observations, with no claim about cancellation in aggregated signs.

## Every prescribed level passes finite primary tests

Here is an unconditional prime-side result that does not require a pre-existing witness at the desired level. Compare [the earlier witness-based transport](../original_eligible_transport_finite_level_density.md). Fix $s\ge3$, an odd integer $a$ and any finite set of auxiliary primes containing 2. Write $G_p=J(\mathbb F_p)$. There are positive lower density sets of rational primes $p\equiv1\bmod4$ for which

* $v_2(\operatorname{ord}_p(P))=s$,
* some point $Q_p\in G_p$ is an eligible sextic target,
* the primary projection of $Q_p$ equals that of $aP$ at 2, and belongs to the group generated by the projection of $P$ at each tested odd prime.

For given $s,a$ one can bound the lower density away from zero independently of the finite test set. This last uniformity needs an extra argument below. It does not give the density of the infinite intersection.

### Producing the prescribed level

Let $Q$ be a characteristic-zero target with $t=1-x(Q)$ a root of $F$, and take a finite Galois field $K$ containing $i,Q$ and $\sqrt{2t(1-t^2)}$. The [target orbit argument](reused_prime_patterns.md) shows that $Q$ is nontorsion and conjugate to $-Q$ over the field of $t$. Thus $P,Q$ are independent even modulo torsion, by subtracting a conjugate relation. The curve is non-CM, since its ordinary reductions at 5 and 7 have traces $-2,-4$ and distinct Frobenius fields $\mathbb Q(i)$ and $\mathbb Q(\sqrt{-3})$. In particular the point $(P,Q-aP)$ generates a Zariski dense subgroup of $J^2$. A proper connected subgroup would give a nonzero integer relation modulo torsion, by complete reducibility and $\operatorname{End}_{\overline{\mathbb Q}}J=\mathbb Z$.

Apply [Perucca, Theorem 14 and the paragraph after Lemma 15](https://arxiv.org/pdf/0909.4806) over $K$ to these two independent points. Prescribe valuations $(s,0)$ of their orders at 2 and $(0,0)$ at every other tested prime. This gives a positive natural density of prime ideals of $K$. Prime ideals of residue degree greater than one contribute zero density, and at most $[K:\mathbb Q]$ ideals lie over each rational prime. At the remaining degree-one primes, $Q$ reduces to an eligible target, ignoring finitely many bad primes. The order conditions give the desired projections.

### Uniformity in the finite test set

Choose a fixed finite set $S_0$ including 2, 3, the primes ramified in $K$, and all primes $\ell$ for which the mod-$\ell$ image over $K$ is not full or $P\in\ell J(K)$. Finiteness follows from [Serre's open image theorem](https://arxiv.org/abs/2403.16147) and Mordell-Weil. Apply the preceding argument just to $S_0$. One may retain a positive-density finite Frobenius condition over $K$ inside this set. Indeed take one good witness of residue characteristic outside $S_0$, and fix each finite group-order valuation $e=v_\ell(\#G_p)$ using torsion modulo $\ell^{e+1}$. For either point $R$, its order valuation is the least $d$ with $[\ell^d]R\in\ell^eG_p$. Test these memberships by existence of Frobenius-fixed division points. These tests involve only finite extensions unramified away from $S_0$, by good reduction and the étale division maps there.

For $\ell$ outside $S_0$ the field of $\ell$-torsion and $\ell$-division points of $P$ has group $\mathrm{AGL}_2(\mathbb F_\ell)$ over $K$. The translation kernel is either full or zero by irreducibility. If zero, the affine action factors through the linear group and the central scalar $-I$ has a unique affine fixed point, fixed by the whole group. That would divide $P$ over $K$.

These fields are independent of the fixed finite condition and each other for any finite collection. At a prime above $\ell$ inertia has surjective determinant by the cyclotomic character and unramifiedness of $K$ at $\ell$. Its normal closure projects onto the whole linear group. Indeed it contains a nonscalar element of nonsquare determinant. Commutators with $\mathrm{SL}_2$ give a noncentral element of $\mathrm{SL}_2$ since the projective centralizer of $\mathrm{PSL}_2$ is trivial. Simplicity of $\mathrm{PSL}_2$ and perfectness of $\mathrm{SL}_2$ give all of $\mathrm{SL}_2$, and the determinant gives the rest. Commuting a lift of $-I$ with translations then gives all translations. Every other field in the collection is unramified there, so the common quotient with their compositum is trivial.

Require $P$ to generate the whole $\ell$-primary component for each additional tested $\ell$. If the linear Frobenius has no fixed nonzero vector this is automatic. If its fixed space has dimension one the primary component is cyclic, and failure means $P$ is divisible by $\ell$ in $G_p$. For such a matrix the affine action has a fixed point for exactly $1/\ell$ of the translations. The proportion of matrices fixing any nonzero vector is at most $1/(\ell-1)$ by counting fixed nonzero vectors, whose average is one by transitivity. The identity matrix gives the remaining two-dimensional case. The failure proportion is therefore at most

$$
\frac{1}{\ell(\ell-1)}+\frac{1}{|\mathrm{GL}_2(\mathbb F_\ell)|}.
$$

These bounds are summable, so finite Chebotarev products give the asserted uniform positive lower bound after passage to rational primes.

### The missing step for actual hits

The projected relation at 2 determines the desired odd multiplier modulo $2^s$. If $Q_p$ belongs to the subgroup generated by $P$ at **every** odd primary component as well, CRT supplies an actual eligible odd-index hit. All untested obstructions in the construction above must lie at prime divisors of $[G_p:\langle P\rangle]$ outside the tested set. A sufficient additional hypothesis is that the upper density of rational primes for which this index has a prime factor above $B$ tends to zero as $B$ tends to infinity. Applying the uniform bound separately for each $s$ would then yield actual split hits at every level. No such large-index estimate is assumed proved. Passing arbitrarily many finite tests at different primes does not by itself produce one prime passing all of them.
