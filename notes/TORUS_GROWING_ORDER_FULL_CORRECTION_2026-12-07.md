# Quantitative growing-order truncation of the complete torus correction (2026-12-07)

AI-authored proof given, relying on archived formal-group lifting and rank-two height inputs; independent human review pending. Continues TORUS_EXCEPTIONAL_MASK_AND_RARE_ORDER_TAIL, TORUS_PRIMARY_APPROXIMATION_RATE and TORUS_GROWING_BLOCK_DISTINCT_PRIME_BURDEN. No G/G1/G2 assumption, no new numerical execution, no proof of full K or W variation or Problem H.

## 1. Statement

On the original nP branch put B_p(n)=(-2t_n/p) if p divides F_n to positive even valuation, and B_p(n)=+1 otherwise. Thus K_n=product B_p(n) by weighted neutrality. The fixed prime 23 has the previously defined local factor. For T>=306 define K_<=T(n)=product_(p>=5:r_p<=T) B_p(n), including all exceptional deterministic masks at those orders. The product is finite by the denominator law for the fixed nontorsion P.

There exist positive constants c_1,c_2 such that for every T=T(N)->infinity satisfying T<=c_1 sqrt(log N), for each sign sigma separately,
   #{1<=n<=N:K_<=T(n)=sigma} >= c_2 N/T
for all sufficiently large N. In particular T=floor(c_1 sqrt(log N)) gives a lower bound of order N/sqrt(log N) for each sign. The constants are not evaluated. The threshold uses only quadratic height, rank-two accessibility, the complete 599 lift, and finite congruence approximation. No summability of the deterministic masks is assumed. This is a bound for a growing truncated product, not for full K.

## 2. Finite-prime cost at order T

Only primes at which an algebraic sextic target is accessible can have B_p nontrivial. The rank-two lattice argument from TORUS_EXCEPTIONAL_MASK_AND_RARE_ORDER_TAIL section 3 gives
   sum_(p accessible:r_p<=T) log p << T²
outside 2,3,23. It uses the independence of P and each target A, the determinant r of the lattice a+bu=0 mod r, and a nonzero relation with squared norm O(T); there are O(T) candidate vectors and their nonzero algebraic points have logarithmic denominator norm O(T). Independence is the archived conjugation/nontorsion input. This is a bound across all p, with no upper prime ceiling.

Write S_T for this finite set of accessible primes, excluding 23. Split into p<=T and p>T. The former number at most T, and each latter costs at least log T in the displayed estimate. Thus
   |S_T| << T²/log T.
This is why an approximation with modulus of log size O(T²), rather than the weaker O(T³), is possible.

## 3. Haar sign lower bounds without any exceptional summability

Let ell=599 and let q=ell^h be the least power of ell strictly greater than T, so T<q<=ell T. For the profinite integer translation delta with ell-coordinate q and all other coordinates zero, every B_p with p in S_T except ell is invariant a.e. Indeed the deterministic mask has period r_p, and every finite approximation to the rare correction has period dividing r_p*p^e. The ell-primary part of all these periods divides q because r_p<=T<q. Their almost-everywhere limits are therefore invariant. This does not require an infinite product limit.

At ell use the verified hit disk n=9 mod306 and alpha in Z_ell, with k_ell=-1 and v_ell(F_n)=1+v_ell(n-alpha). On the set
   S={n in Zhat: n=9 mod306, n=1 mod10, v_ell(n-alpha)=h+1}
the ell factor reverses under delta. The additional congruence n=1 mod10 is compatible (gcd(306,10)=2). It makes the 23 factor identically +1 at both endpoints since r_23=10, P reduces with t=0 and D(0)=-1; this avoids any special-prime valuation approximation. The congruence is fixed by delta. The measure of S is
   mu(S)=(1-1/ell)/(1530*ell*q).
Its translate is disjoint from S because the exact ell valuation of n-alpha becomes h, and the whole order-truncated product reverses. In the disjoint union S and S+delta, each sign has measure exactly mu(S), by translation invariance. Hence on the cylinder n=1 mod10 the Haar mass of each sign is >=c_0/T, with an absolute fixed c_0>0. The argument permits arbitrary periodic deterministic masks at every included order.

## 4. Quantitative congruence approximation and transfer

For each p in S_T choose E_p=max(1,ceil(4 log T/log p)). For each variable formal disk with integral lifting root, the rare parity is determined by n mod r_p*p^E_p unless v_p(n-alpha_p)>=E_p. There are at most twelve such classes of exceptional ambiguity, each a single congruence class modulo r_p*p^E_p. On constant-depth disks no approximation is needed; the baseline mask depends only on n mod r_p. Truncate the sign arbitrarily on the ambiguous classes. The exact sign differs from this finite congruence sign only on their union. Its total Haar mass is at most
   sum_(p in S_T) 12/(r_p*p^E_p) <= 12 |S_T| T^-4 << T^-2.
The number of actual positive integers n<=N in the ambiguity union is at most
   12 sum_(p in S_T) (N/(r_p*p^E_p)+1) << N/T² + T²/log T.
This estimate is uniform in T and N and uses exact class counting, not an exchange of infinite-product limits. On the cylinder n=1 mod10 the sign at 23 is +1, so no 23 approximation is required.

Take the lcm M of 10 and all r_p*p^E_p for p in S_T. Then
   log M <= log(10) + log lcm(1,...,floor T) + sum_(p in S_T) E_p log p
         << T log T + sum log p + 4 |S_T| log T << T².
The truncated sign with the cylinder indicator is periodic modulo M. For either sign its counting frequency differs from its Haar mass by at most M/N, by complete periods and the last incomplete period. Thus each sign of the exact order-truncated product occurs, even on the cylinder, at least
   c_0 N/T - O(N/T² + M + T²/log T)
times among n<=N. Choose c_1 small enough that T<=c_1 sqrt(log N) implies M<=N^(1/2), using the uniform implied constant in log M<<T². Since T->infinity and T=O(sqrt(log N)), the errors are o(N/T). This proves the theorem. All period choices here are quantitative upper bounds; no claim to have computed the huge moduli.

## 5. Necessary consequence of eventual neutrality of full K

If K_n is eventually a constant sigma, at every sufficiently large index of opposite truncated sign there must be a nontrivial omitted B_p at r_p>T. Hence for T=c_1 sqrt(log N) at least Omega(N/sqrt(log N)) indices n<=N have a compensating prime of order>T, with positive even valuation and negative character. This conclusion includes the deterministic exceptional population rather than assuming it is summable. The lower density bound for the truncated signs tends to zero, so this is weaker than a positive lower density theorem, but it holds without G/G1/G2 and for growing T on actual integer indices. Existing unconditional rare-only truncations have positive limiting densities; this result addresses the full bounded-order product, including masks.

The theorem does not bound the omitted high-order primes or show that they cannot compensate. Nor does it control the other distinct-support factor of W. No change to main, PR83 or canonical paper.