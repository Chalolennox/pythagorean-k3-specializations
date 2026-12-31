# Six-site joint chord route: telescoping identity and exact closure

PR #93. AI-assisted with ChatGPT. Proof given, independent human review pending. This is the closure of the attempted direct joint-square-class / aggregate-reciprocity route to excluding six odd destruction ranks, **not** a proof of Problem H or an impossibility theorem for all possible arithmetic approaches. [Exact verifier](../../code/verify/pr93_orbit/verify_joint_chord_closure.py), standard library only. No large factorization, tail estimates, or new probability model.

Use the [systematic rotation defects](systematic_rotation_defects.md) result: infinitely many blocks of six consecutive odd indices n,n+2,...,n+10 have G=+1 at all six sites and completely pairwise disjoint sextic supports. The desired occurrence of an even destruction rank at one site is equivalent to a positive original sign there. The following investigations were motivated by whether a joint algebraic identity could exclude the all-odd defect word.

## 1. Exact telescoping of eligibility square classes on the 2-isogenous driver

On J:y^2=x^3-2x^2+2x use the standard 2-isogeny with kernel (0,0):

$$\phi(x,y)=(X,Y)=\big(x+2/x-2,\ y(1-2/x^2)\big)$$

to J':Y^2=X^3+4X^2-4X. The point R=phi(P)=(1,-1) is nontorsion. Put X_j=x(jR). At nP, t=1-x=u/v primitive and D=2uv(v^2-u^2). Directly

$$D_n/v_n^4=2x_n^2(X_n-1).$$

Therefore [D_n]=[2(X_n-X_1)] in Q^*/Q^{*2} for n>1. This uses no squarefree assumption on the sextic. Let psi_j be the signed division polynomials evaluated at R on J'. The same Ward cross-difference formula used in [driver determinants](driver_determinants.md) is

$$X_m-X_j=-\psi_{m+j}\psi_{m-j}/(\psi_m^2\psi_j^2),\qquad m>j\ge1.$$

Also X_1=1 and psi_1=1. Consequently for any n>1 and k>=1,

$$
[D_nD_{n+2}\cdots D_{n+2k-2}]
=[(-2)^k\psi_{n-1}\psi_{n+2k-1}],
$$

because every interior division term appears twice. Apply the same cross-difference at m=n+k-1,j=k to obtain the closed identity

$$
\boxed{[\textstyle\prod_{i=0}^{k-1}D_{n+2i}]
=[(-1)^{k+1}2^k(X_{n+k-1}-X_k)].}
$$

For k=6 the factor 2^6 is square, hence the joint eligibility numerator has square class X_6-X_(n+5). The identity is exact and can be checked by testing the rational quotient for being a square. It is a genuine joint chord law, at arbitrary block length (not merely the selected six).

## 2. Why this chord does not give the original six eligibility characters

Let I be a completely support-disjoint block, N_i=|F_i|, D_* = prod(D_i), and H a rational representative of the joint chord. Where all terms are units modulo N_i and the square-class identity holds, we have

$$(H/N_i)=(D_i/N_i)\,(\textstyle\prod_{j\ne i}D_j/N_i).$$

The cross character is not identically +1, even on an actual gap-seven block with all G_i=+1. At n=39, the six slots 39,41,43,45,47,49 have pairwise coprime N and are bracketed by negative G at 37 and 51. The verifier computes:

| index | original Jacobi | cross Jacobi | joint chord Jacobi |
|---:|:---:|:---:|:---:|
|39|-|+|-|
|41|+|+|+|
|43|+|+|+|
|45|-|-|+|
|47|+|-|-|
|49|+|-|-|

Both the numerator and denominator of X_6-X_44 are coprime to every N_i. All the cross characters are units. In particular the direct replacement of the six eligibility coefficients by a single joint chord fails already at the level of multiplicity-weighted Jacobi symbols. At each of the three negative cross slots at least one local character changes. This is not a claim about the actual original signs at those large indices; no factorization was performed.

Restoring the missing cross coefficients by CRT simply restores the original eligibility problem. Even a successful replacement at all individual primes would not count them.

## 3. Exact joint parity reduction, including repeated prime valuations

Write M_i=rad(N_i). As in [norm parity cubic](norm_parity_cubic.md), W_i=mu(M_i)(D_i/M_i). In particular a joint calculation on pairwise coprime N_i for any subset A of indices gives

$$\prod_{i\in A} W_i
=\mu(\textstyle\prod_{i\in A}M_i)
  (D_A/\textstyle\prod_{i\in A}M_i),$$

where D_A is the simultaneous CRT coefficient D_i mod N_i. This is exactly the same distinct-prime parity problem on a product; disjointness removes overlap but supplies no count.

For a factor-free Jacobi formula with multiplicity, let lambda(N)=(-1)^Omega(N), and define eta_i as (-1) to the number of eligible primes of positive even valuation in N_i. The local formula yields

$$
W_i=\lambda(N_i)(D_i/N_i)\eta_i.
$$

The [boundary reciprocity](boundary_reciprocity.md) result gives (D_i/N_i)=epsilon_i=(-1)^([2|i]+[3|i]). In six consecutive odd indices epsilon has exactly two negatives; in either consecutive triple it has one negative. Hence the necessary parity obligation under six negative W_i is

$$
\lambda(\textstyle\prod_{i\in A}N_i)\prod_{i\in A}\eta_i=+1
$$

for each of the two triples and the aggregate six-site block (and the individual constraints have signs -epsilon_i). To prove a positive W on a triple it suffices to obtain the opposite, -1, for that triple. The telescoping chord gives an exact square class for the product of eligibility numerators, not this Liouville/positive-even-depth sign. This is precisely the earlier distinct-prime/even-depth obstruction; it is not another solvable Jacobi evaluation.

There is also a basic algebraic limitation on a joint rotation: if the six actual X_i all have odd dimension, their direct sum has even dimension and can have a whole F9 action by pairing across sites. This does not descend individually. All aggregate tests on even-size subsets are invariant under simultaneously reversing all six signs, so they cannot themselves distinguish all-negative from all-positive. Testing an odd-size subset still requires the arithmetic parity above. This closes the proposed inference from a joint compatible action to one of the individual actions without an additional descent constraint.

## 4. No fixed square cancellation of translated sextics

There is a separate unconditional obstruction to making the product itself a square (up to a fixed prime-supported factor). The previous Galois-orbit argument proves that the twelve geometric zeros of F(1-x(Q)) form a single Galois orbit and that their translates by distinct integer multiples of P are pairwise disjoint over Qbar. Each zero is simple: the sextic is separable and the boundary ordinate is nonzero. The sole pole is O, of order 12, since t=1-x has pole order two.

For a nonempty finite subset A of distinct shifts h, set in Q(J)

$$f_A(Q)=\prod_{h\in A} F(1-x(Q+hP)).$$

It has 12|A| distinct simple zeros and only even-order poles. No pole (a rational point) can be at one of its boundary zeros (nonrational). Therefore the smooth projective normalization of the double cover

$$z^2=c f_A(Q),\quad c\in Q^*$$

is geometrically connected and has genus 1+6|A| by Riemann-Hurwitz. In particular for any fixed c its rational points are finite by Faltings' theorem (e.g. [statement in T. Feng, Uniform boundedness of rational points, Theorem 1.1](https://math.berkeley.edu/~fengt/uniformity.pdf)). Since the orbit is nontorsion, only finitely many indices give product values in that square class.

Precisely, for any fixed block length k, any finite set S of rational primes, and all sufficiently large n, the square classes of the k integers N_(n+2i) are linearly independent in Q^*/(Q^{*2} < -1, p for p in S >). If a nonempty subset were dependent, its product would lie in one of finitely many fixed square classes supported on S (including sign). The homogeneous denominator factors v^6 are squares, so it would give a point on one of the above finitely many genus >=7 twists. Apply Faltings to each subset and twist. No effective cutoff is asserted.

This argument also excludes any fixed square-class relation combining a nonempty subset of the translated sextics and finitely many rational functions supported in their divisors only at rational driver points. Indeed the simple nonrational boundary zeros remain odd, so the corresponding double cover has genus at least 1+6|A|, potentially larger. This includes the translated eligibility numerators as functions (D/v^4=2t(1-t^2)), and the above fixed-shift isogenous chords, whose zeros and poles are rational driver points. Thus the telescoping numerator identity cannot be extended to cancellation of a nonempty fixed subset of sextics in this way on infinitely many indices.

In particular each slot has some odd-valuation prime outside every prescribed finite S for sufficiently large n, even without assuming any original sign. On the completely support-disjoint blocks these are automatically distinct across slots. This stronger support statement still does not specify eligibility, nor the parity of the number of eligible distinct primes. A norm equation with freely varying square classes is NOT excluded by this argument.

## 5. Closure status

The numerator telescopes, and its direct use as a common eligibility coefficient fails on the actual six-positive block. Joint CRT and odd-subset sign tests reduce to the previously studied distinct-prime parity (or equivalently the Liouville/even-depth correction). The Faltings argument rules out the proposed fixed-square-class cancellation and is non-effective. Neither this nor the aggregate F9 action excludes six odd destruction ranks.

Close the direct joint-chord / aggregate-squares route here, rather than restart the earlier cutoff, tail-distribution or support-counting program. An independent, genuinely new constraint on the local **number** of eligible primes or on descent at an individual site would be required to reopen it. The underlying positive-sign infinitude problem remains open.

Run python code/verify/pr93_orbit/verify_joint_chord_closure.py with assertions enabled. The 176 exact rational square-class checks and the actual gap-seven block passed locally in under one second; no full CI or independent human review claimed.
