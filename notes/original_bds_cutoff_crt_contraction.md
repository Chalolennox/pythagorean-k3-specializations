# Original correction: exact finite-cutoff BDS contraction

2026-12-20. Follow-up to original_correction_bds_collision_obstruction.md. The finite-prime model is rigorously separated from the hypothetical eventual-negative correction in eight-block collision probability. This is not a proof of positive full root-number infinitude. No unproved independence of the omitted primes is used in the finite calculation.

## Definitions and conditional obstruction

Use the original nP branch and W_n=(-1)^n g_F(n) C_n, g_F=sgn F. Define W_X(n)=(-1)^(number of eligible p<=X), using the local eligibility rule in nodal_companion_million_index_cutoff_model.md (p>=5, p!=23). Define the model C_X(n)=(-1)^n g_F(n) W_X(n); this is NOT asserted to equal the product of just the local correction factors up to X. The omitted factor is D_X(n)=W_n W_X(n), so C_n=C_X(n)D_X(n) exactly. For a binary m-block empirical distribution p_N, its collision energy is B_m=sum_w p_N(w)^2; this is the raw BDS correlation integral on binary words with epsilon between 0 and the separation of the two symbols, not an iid-null p-value.

If W=-1 eventually, C_n=-(-1)^n g_F(n) eventually. The real carrier has at most 2m words per starting parity, so B_8>=1/32. Previous exact conditional calculation: approximately 0.03971712058827.

Let mu_S be the empirical expectation of the product of signs over coordinates S of a block. Finite-N Walsh-Parseval gives
B_m=2^(-m) sum_{S subset [m]} mu_S^2.
In particular limsup sum_{S nonempty} mu_S^2<7 at m=8 contradicts eventual negativity, without assuming that any individual correlation limit exists.

## Exact cutoff X=1000

Independently enumerated the original point P's finite-field cyclic walk at every p<=1000 (excluding the local factors as above). Active (p, order, hit indices modulo order):
83 39 12,16,23,27
149 84 16,68
197 92 33,59
307 163 3,37,126,160
547 51 10,41
631 338 67,271
757 356 72,84,272,284
823 426 22,211,215,404

For a fixed starting parity n=2k+e, the eight-bit negative-sign mask from each prime has k-period d_i=r_i/gcd(r_i,2). These are 39,42,46,163,51,169,178,213. Let L=lcm_{i<j}gcd(d_i,d_j)=78. Conditional on k=a mod L, the periods in u=(k-a)/L are d_i/gcd(d_i,L)=1,7,23,163,17,13,89,71. They are pairwise coprime; hence the eight masks combine by exact integer XOR convolution for each a, then averaging over a. The common k-period is 2858569214046. All 256 combined masks have positive counts in each starting parity. This avoids direct iteration over that common period.

On every finite periodic residue class the irrational rotation is equidistributed separately. Hence within each starting parity the real word and W_X word have product distribution (exact natural density). The real words are computed from length-eight shifted endpoints c-j theta,1-c-j theta modulo 1 with c and theta from pr93_original_correction_bds.js. The code convolves the integer modular counts with these algebraic-in-(1,c,theta) affine masses. A global sign complement of C_X is used; it does not change any collision norm. The following bracket is certified by integer arithmetic and the inherited rational phase box, rather than using floating-point to prove the inequality:

| starting parity | B_8 approx | certified upper bound (rounded upward) |
|---|---:|---:|
| mixed | .005597745002519398 | .005599334 |
| even | .010124637039802481 | .010127490 |
| odd | .010124637039802470 | .010127490 |

Exact upper fraction (mixed) is 18301799262055095939026039378184219236 / 3268567180596626465476046400000000000000. Both parity-conditioned bounds are also strictly less than 1/32. Thus the nonempty Walsh energy of the mixed cutoff model is approximately .43302272, versus the sufficient full target 7 and the eventual-negative predicted energy approximately 9.16758287.

Executed code/verify/pr93_original_bds_cutoff_crt.js in JavaScript; all assertions pass. Its output includes the exact integer upper fractions. The finite-cutoff positive W_X probabilities in even/odd parity are .7945396222305539 and .8008708438609665. Under eventual negativity the full omitted factor would have to flip all of those positives.

## Structural tail criterion (conditional, no small tail assumption)

For each parity e form the finite-prefix joint empirical law J_e of the two sign blocks (C_X,D_X), and their marginals p_e,q_e. Write delta_e=TV(J_e,p_e tensor q_e). Under the product law the C block is the XOR/product convolution p_e*q_e on (Z/2)^8. The elementary norm inequality ||p_e*q_e||_2<=||p_e||_2 follows by writing the convolution as a convex combination of translates. Under the actual joint law the C-block distribution differs from this product-law convolution by TV at most delta_e (pushforward); for probability vectors TV=t implies Euclidean distance at most sqrt(2)t. Convexity and asymptotically equal parity weights give
limsup sqrt(B_8(C)) <= sqrt(.010127490) + sqrt(2) limsup (delta_0+delta_1)/2.
In particular the structural sufficient criterion
limsup (delta_0+delta_1)/2 < .0538
implies infinitely many positive original root numbers. The cutoff tail can flip any fraction of signs under this criterion; it is block dependence, not the marginal number of flips, that must be controlled. Exact asymptotic independence within parity is sufficient but not necessary.

For comparison, a sufficient bound on the single-index frequency with D_X=-1 from the crude mismatch union bound and mixed collision is only .0090, and the direct single-index eventual-negative test permits a much larger tail discrepancy. Therefore the BDS method has no demonstrated advantage if used solely as an estimate of omitted sign flips. Its potentially useful new target is the structural block-dependence criterion above.

## Remaining obstruction

The finite CRT theorem concerns only finite prime sets; an infinite pointwise-finite prime product need not permit interchanging the prime cutoff and orbit density. The gap-one/two disjoint eligible support lemma eliminates repeated individual primes from nearby blocks but does not control parity correlation across different primes. Neither it nor the generic shifted order collision bounds proves the required dependence estimate. A perfectly compensating tail D_X=-W_X would satisfy the exact eventual-negative equation; the finite histogram cannot rule that out. Do not treat a classical BDS iid-rejection statistic, finite cutoff calculation, or finite empirical discrepancy as an unconditional full-orbit result.
