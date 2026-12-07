# Higher-multiplicity rare collision repulsion by short gap relations (2026-12-07)

AI-authored proof given, independent mathematical review pending. Continues TORUS_GROWING_BLOCK_DISTINCT_PRIME_BURDEN and TORUS_LIFTED_LATTICE_GCD_COLLISION_REPULSION. Uses the archived independence of P,Q_1,...,Q_6 in HIGHER_RANK_RELAXED_ELIGIBILITY_COEFFICIENTS_2026-12-05 (canonical F.2, not independently reverified here). No new numeric execution, no proof of full R, K or Problem H variation.

## 1. At most six distinct hits for a sufficiently large prime

Let Y=N log N/log log N, restrict indices to [N,3N], and take p>Y, with N large enough that Y>6N. Use the full signed targets at one fixed place over p in the common normal closure. If a negative rare correction occurs at n, then for its target A the quotient alpha_p(A)=log([r]A)/log([r]P) is integral and n=alpha_p(A) mod p. For a given signed target, two such indices must agree mod p, hence coincide. For opposite signed targets A,-A, the quotients are negatives; two corresponding positive indices would have n+n'=0 mod p, impossible because 0<n+n'<=6N<p. Therefore distinct rare-hit indices at this prime have distinct x-coordinates among the six, so at most six hits occur in the entire interval [N,3N]. This works for exceptional rare corrections too, since they require the first extra digit beyond s_p. It is not a bound for deterministic exceptional masks.

## 2. A short exact relation from k close hits

Suppose p>Y has k distinct rare-hit indices n_1<...<n_k in [N,3N], of diameter <=H (1<=H<=N), where 3<=k<=6. Choose their signed algebraic targets A_i at the same fixed place. By section 1 their coordinates are distinct. Put g_i=n_i-n_1, B_i=A_i-A_1 (i=2,...,k). Then B_i=[g_i]P mod p² (actually at least depth s_p+1). The points P,B_2,...,B_k are independent in characteristic zero by the archived independence of P and all six coordinate representatives: each coefficient of A_i for i>=2 is the coefficient of B_i (up to the chosen sign). All target choices are finite.

There exists a nonzero integer vector (a,b_2,...,b_k) with max coefficient <=C_k H^(1/(k-1)) and a+sum b_i g_i=0 as an EXACT integer equality. To see this, choose B=ceil((2k(H+1))^(1/(k-1))). The (B+1)^(k-1) vectors c in {0,...,B}^(k-1) give sums S(c)=sum c_i g_i in [0,(k-1)BH]. Partition that interval into bins of integer width B. There are at most (k-1)H+1 bins, fewer than the number of vectors. Choose two distinct vectors in the same bin; their difference b has |b_i|<=B, not all zero, and |sum b_i g_i|<B. Take a=-sum b_i g_i. Thus the nonzero point W=[a]P+sum[b_i](A_i-A_1) reduces to O modulo p². Crucially W is nonzero by independence and its coefficients are O(H^(1/(k-1))), not O(H).

For each of the finitely many signed target choices, at most O(H^(k/(k-1))) possible coefficient vectors exist and each corresponding W has logarithmic denominator ideal norm O(H^(2/(k-1))) by the fixed-point canonical-height bound. Therefore summing over all candidates (overcounting allowed),
 sum_(p>Y admitting a k-hit cluster of diameter <=H) log p << H^((k+2)/(k-1)).
This is an unconditional bound for the fixed curve using the archived rank certificate, with no prime upper ceiling. The depth-two condition only improves a constant. For k=2 use the previous direct gap bound O(H³), stronger than the same pigeonhole construction. No claims about distribution or number of isolated large-prime square hits.

## 3. Almost-everywhere block multiplicity cap and burden

For 2<=k<=6 let A_2=3 and A_k=(k+2)/(k-1) for k>=3. There are O(H^A_k/log N) primes p>Y admitting a k-hit cluster in [N,3N] of diameter <=H. By section 1 each such prime affects at most six indices there. Remove all indices involved with any such prime; this is an intentionally generous removal set of size O(H^A_k/log N). If H=H(N)->infinity, H<=N, H^A_k=o(N log N), the set is o(N). Double counting over length-H blocks starting in [N,2N] shows that all but o(N) blocks lose o(H) indices (interpret the two little-o assertions through Markov and a slow threshold). At the remaining indices no prime p>Y can contribute rare corrections at k or more indices within a block, since their diameter would be <=H. Thus any one witness prime is assigned at most k-1 times.

The earlier growing-block distribution of R_Y implies that if R is eventually the constant c, then for almost every block at least (d_(-c)-o(1))H indices not removed require a negative rare correction p>Y. Choosing a witness at each such index gives at least (d_(-c)-o(1))H/(k-1) distinct primes p>Y, each with square valuation in at least one corresponding F_n. Here d_s is the previously established positive sign density of R_diag. This extends the block lengths for which a sharper-than-trivial multiplicity bound is available. For each fixed k one can take H=floor(N^(1/A_k)*(log N)^beta) with 0<=beta<1/A_k. The power thresholds and maximum witness repetitions are:
 k=2: 1/3, 1
 k=3: 2/5, 2
 k=4: 1/2, 3
 k=5: 4/7, 4
 k=6: 5/8, 5.
For arbitrary H<=N the trivial maximum is six by section 1, so eventual R constancy also implies at least (d_(-c)-o(1))H/6 distinct witness primes in almost every growing block without the cluster bound. The new improvement is the multiplicity hierarchy (not injective assignment for H>N^(1/3) and not a power improvement for single rare hits). The same repeated-prime deficit bound at the distinct selected indices is unaffected by the multiplicity cap, since each index already has a square divisor.

## 4. Limitation

The argument exploits genuine algebraic independence and exact relations of gaps. It does not bound primes used once per block, and the abstract diagonal obstruction in TORUS_APPROXIMATION_LITERATURE_AND_HIGHER_RANK_TAIL remains relevant. No estimate of the full compensator approximation error, no contradiction to the required distinct-prime burden, and no control of deterministic exceptional masks is established. Main and PR83 unchanged.
