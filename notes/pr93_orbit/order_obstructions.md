# Order-certificate obstruction: factor extraction and all rational CM controls at 10P

PR #93. AI-assisted with ChatGPT. Proof given, independent human review pending. [Exact verifier](../../code/verify/pr93_orbit/verify_order_obstructions.py). This follows the [disjunctive order certificate](disjunctive_order.md). The known factors of Q are used to audit potential constructions, not claimed as a new factorization-free generation method.

## 1. General dichotomy: uniform large order or a factor

In the previous certificate let alpha=7+4 sqrt(3), V_k=alpha^k+alpha^(-k), and let M annihilate alpha modulo N, with odd N coprime to 6. For each prime l dividing N let o_l be its local order. The same argument applies to another norm-one algebra with unit discriminant and a norm-one element, with its corresponding trace sequence.

Suppose the certificate proves that at every l at least one block L_j (a product of distinct known primes dividing M) divides o_l. Such a conclusion followed from dropping one prime from each block and the corresponding gcd tests. For every prime r in the union of the blocks define

$$ h_r=\gcd(V_{M/r^{v_r(M)}}-2,N). $$

Since o_l divides M and the trace equals 2 precisely for the identity after reduction at l, we have

$$ l\mid h_r\quad\Longleftrightarrow\quad r\nmid o_l. $$

Thus either some h_r is a proper nontrivial divisor of N, giving a factor, or every h_r is 1 or N. In the latter case the support of each block prime is identical in all local orders. Choose any l and any block dividing its order; all primes in that block must divide every local order. Consequently the *same* entire block divides every local order. This proves the dichotomy:

$$
\boxed{\text{Disjunctive certificate}\Longrightarrow
\text{nontrivial factor or a uniform block of large order}.}
$$

This takes only one more gcd per known block prime, with binary Lucas evaluation. It does not need complete factorization of M or N. For more than two prime factors the factor found may itself be composite; for a semiprime it gives complete factorization. Repeated prime factors cause no difficulty for this implication: a proper nontrivial gcd is already a divisor, while gcd 1 or N still gives the stated information at every residue field.

This also works for a direct product of groups with a modular identity test: evaluate the same stripped exponent, and take gcd with N of the coordinates detecting identity at each prime (for example, the norm-one trace minus 2, or strongly valid projective coordinates detecting infinity on a good-reduction elliptic curve). For a tuple, take the joint identity test. This scope requires that all computations and identity tests are valid at every residue prime. No claim is made for an arbitrary unknown group without such a test.

At 10P the six additional gcds recover the two actual large prime factors: each r in R gives the 55-digit q, and each r in S gives the 39-digit p. Both blocks exceed the cube-root threshold, whereas the maximal common torus order divides one of 2,2,20,6, as previously calculated. Thus at this benchmark an independently generated certificate of the indicated form is necessarily a factoring certificate too. This is not an equivalence between general semiprimality testing and factoring.

## 2. Audit of exponent candidates from the orbit

For a candidate M, any local torus order dividing M is a divisor of gcd(M,l+/-1), with sign determined by the quadratic character. At the actual Q=pq, the bounds for M=Q^2-1, in the order p-1,p+1,q-1,q+1, are 2,60,20,6. No quadratic norm-one torus using that exponent can supply the needed order, even with the element varied. The direct gcds of V_(Q-1)-2, V_(Q+1)-2, V_(Q^2-1)-2 against Q are all 1 for the earlier alpha.

I also tested the combined 585-digit candidate

$$
M_0=\operatorname{lcm}(Q-1,Q+1,N-1,N+1,
|u|,v,|u-v|,|u+v|,u^2+v^2,|u^2-v^2|,
B_9,B_{10},B_{11},B_{20},B_{30}),
$$

where N is the absolute full sextic at 10P, u/v is the primitive parameter, and B_j is the square root of the reduced x-denominator of jP. This uses the driver and Q, not p or q in its construction. But the four gcd bounds are only 2,540,380,42, respectively. These are exact exclusions of these tested exponents and their divisors, not an exclusion of all conceivable orbit-derived formulas.

## 3. The constant-root controls and every rational CM curve

The known rational CM classification (e.g. [Table 1 in arXiv:1212.0665](https://arxiv.org/pdf/1212.0665#page=2)) gives thirteen j-invariants in nine maximal CM fields, of discriminants -3,-4,-7,-8,-11,-19,-43,-67,-163. At either of the actual primes p,q all these discriminants and conductors are units. For any such rational CM elliptic curve with good reduction there, Deuring's criterion gives trace zero at an inert prime (see [CM reduction discussion](https://www.cambridge.org/core/journals/canadian-journal-of-mathematics/article/opposing-average-congruence-class-biases-in-the-cyclicity-and-koblitz-conjectures-for-elliptic-curves/43DEB36546504B3F9D79902F7226D679)). At a split prime the reduction is ordinary, its endomorphism algebra contains and hence equals the CM field, and its Frobenius is an algebraic integer of norm l in that field. A exhibited norm-l element generates one of the two prime ideals over l, so every possible such element is an associate either of it or its conjugate. Taking every unit and both conjugates gives a superset of all possible traces across twists and nonmaximal orders. Units are just +/-1 except in the fields -3,-4. Both p and q are inert in -3. In -4 the split norm representation of q allows all +/-2x,+/-2y of q=x^2+y^2.

The verifier certifies all inert characters and split norm representations by integer modular arithmetic and exact equality. The maximal gcd of the two possible group orders for a single field, allowing all signs independently, is:

| Maximal CM discriminant | Upper bound on common order |
|---:|---:|
| -3 | 6 |
| -4 | 20 |
| -7 | 6 |
| -8 | 6 |
| -11 | 705 |
| -19 | 5 |
| -43 | 1 |
| -67 | 1 |
| -163 | 5 |

In particular the two constant-global-root-number control families (both j=0) have group orders p+1,q+1 at all good reductions here, since cubing is a bijection at p,q=2 mod 3. Their gcd is exactly 6. The bound is independent of their parameters, and the result does not rely on distribution of good reductions.

More strongly, take the lcm A_p of every possible local group order at p from *all* these classes, together with p-1,p+1 for all quadratic tori. Define A_q likewise. The order of any element of any finite direct product of such groups divides A_p or A_q respectively; repeated copies cannot change this lcm bound. The exact result is

$$\boxed{\gcd(A_p,A_q)=375060.}$$

Consequently even allowing arbitrary combinations of rational CM curves, twists, and quadratic norm-one tori cannot yield a uniform order block above 375060 at both actual primes. This is vastly below floor(cuberoot(Q)) (12905804979730972630468360561689), and also below the slightly larger elliptic Hasse bound required for semiprimality. Combining this with Section 1, any successful disjunctive certificate using these groups with sufficiently large blocks and valid identity tests must enable a proper gcd factorization. A uniform certificate of this kind is impossible at 10P. This applies to element orders in products, not to arbitrary products of cardinalities or other potential primality certificates.

The non-CM driver J (j=128) is outside this exclusion. Its large-prime group orders have not been calculated in this study. A variable non-CM auxiliary curve and unrelated parity identities are likewise outside the theorem. The elliptic curves with bad reduction at a prime of Q do not meet the good-reduction hypothesis for the ordinary elliptic-curve order certificate.

## 4. Consequence and verification

This is an exact obstruction to the proposed way of obtaining a fast factorization-independent certificate at a benchmark where we know the factors, not a proof of general computational hardness, of failure at every orbit point, or of eventual negativity. It also does not disprove the earlier semiprime certificate: the six gcds explain precisely how that certificate disclosed the factors. It redirects attention away from trying further rational CM controls or reusing the same disjunctive certificate as if generating its exponent were easier than factoring.

Run:

    python code/verify/pr93_orbit/verify_order_obstructions.py

The standalone checks with the existing certified prime verifier completed in about 0.12 seconds locally, no full CI claim. Positive-root-number infinitude remains open.
