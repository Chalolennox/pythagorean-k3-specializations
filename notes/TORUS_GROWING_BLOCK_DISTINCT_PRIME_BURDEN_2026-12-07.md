# Growing-block distinct-prime burden under eventual rare neutrality (2026-12-07)

AI-authored proof given, independent mathematical review pending. Continues TORUS_LIFTED_LATTICE_GCD_COLLISION_REPULSION and TORUS_PRIMARY_APPROXIMATION_RATE. No proof of full R or K variation, FB or Problem H. A fresh modular replay of the archived first-block witness was executed in the local container; no new prime scan or factorization.

## 1. Enlarge the prime cutoff by a logarithmic factor

Let N tend to infinity, Y=N log N/log log N (for N sufficiently large), and restrict integer indices to [N,3N]. The rare correction at a good p outside the fixed bad primes is supported on at most twelve classes mod p*r_p, regardless of exceptional depth. For N<p<=Y, each class can hit at most O(1) indices in [N,3N], because its period exceeds N (in fact r_p>=3 since P is not 2-torsion mod p). Thus the number of n in [N,3N] with ANY negative rare factor at n<p<=Y is O(pi(Y))=O(N/log log N)=o(N). More generally Y=N log N/g(N) works with g(N)->infinity and Y>=3N. The finitely many fixed primes have no effect. Define R_Y(n)=product_(p<=Y) R_p(n). For large N, Y>=3N, so R_Y agrees with R_diag on all but o(N) indices in [N,3N]. This proves a larger negligible prime sector without an assumption on reduction orders; it does not show negligibility for a fixed power cutoff N^(1+eps).

## 2. Block equidistribution of the diagonal rare sign

Write d_+,d_->0 for the natural sign densities of R_diag from the earlier theorem. For any integer H=H(N)->infinity, H<=N, and every fixed epsilon>0, all but o(N) block starts x in [N,2N] have
 |(1/H) #{x<=n<x+H:R_diag(n)=s}-d_s| <=epsilon
simultaneously for s=+1,-1. This is a statement in probability over block starts, not uniform in x.

Proof: R_diag is approximable in upper natural disagreement density to any delta>0 by a fixed periodic sign f, using the finite-prime cutoff and truncated local valuations. The mean sign frequencies of f differ from d_s by <=delta. For fixed f, the block sign frequencies differ from the mean of f by at most O(period(f)/H)=o(1), uniformly in x. In the double sum of disagreements between R_diag and f over all starts and block indices each index belongs to at most H blocks. The normalized average disagreement fraction is therefore <=3delta+o(1), using the upper natural disagreement density on n<=3N. Markov bounds the limsup fraction of starts with disagreement fraction >epsilon/2 by O(delta/epsilon). Since delta can be arbitrarily small before taking N->infinity, the claimed exceptional fraction tends to zero. The same block theorem holds for R_Y by section 1 and the identical double-counting argument. No statistical independence or short-interval equidistribution of elliptic points is used.

## 3. Remove same-prime repetitions inside growing blocks

Choose H=H(N)->infinity, H<=N, with H³=o(N log N), for example floor(N^(1/3)(log N)^beta), 0<=beta<1/3. Call an index in [N,3N] bad if it is involved in two negative rare hits at the same prime p>Y at a positive gap <=H, with both indices in [N,3N]. The archived collision-repulsion proof gives O(H³/log N) bad indices: for each k<=H, the nonzero fixed algebraic points A'-A-[k]P bound the total log p of repeated witnesses by O(1+k²), and each p>Y can hit at most twelve indices in this interval. This is o(N). By double counting, for any fixed epsilon>0 all but o(N) blocks of length H starting in [N,2N] contain <=epsilon H bad indices. After removing the bad indices, the sets of negative rare primes p>Y at any two different remaining indices in the same block are disjoint. This holds unconditionally on the actual orbit, regardless of the unknown global rare product.

## 4. Necessary distinct-prime and square-divisor burden

Suppose R(n)=c eventually, c in {+1,-1}. At an index where R_Y(n)=-c, the omitted rare sign product at p>Y is -1. At least one such negative rare factor exists, and hence p²|F_n. By sections 2 and 3, for any fixed epsilon>0, almost every block I=[x,x+H) in the specified range contains at least (d_(-c)-epsilon)H indices with R_Y(n)=-c that are not bad (adjust the epsilon in the separate estimates). Choosing one witness prime at each such index gives at least (d_(-c)-epsilon)H DISTINCT primes p>Y. Each is a genuine rare negative factor and occurs to exponent >=2 in its own F_n. In particular, with B_I=product_(n in I)|F_n|, and Q_I=product_(p>Y:p²|B_I) p, we have
 omega(Q_I) >= (d_(-c)-epsilon)H,
 log Q_I >= (d_(-c)-epsilon)H log Y,
 sum_(n in I) Delta_n >= (d_(-c)-epsilon)H log Y,
where Delta_n=log|F_n|-log rad(|F_n|). The latter inequality follows at the chosen indices and does not count multiplicity twice. The stronger formulation is that the square divisors can be assigned injectively to distinct indices, not just that p² divides the block product. For every epsilon>0 the failure count is o(N); equivalently one may write d_(-c)-o(1) outside o(N) blocks by a slow diagonal choice of epsilon(N). The asymptotic is not uniform for each block.

Thus if eventual rare neutrality holds, for almost all blocks there must be a linear number of distinct large square-divisor primes. A finite family of repeated primes cannot produce the required block behavior. This is a stronger spatial consequence than the global first-block prime count. As a sufficient test, if for some epsilon>0 and infinitely many N a positive proportion of these blocks have fewer than (min(d_+,d_-)-epsilon)H distinct square-divisor primes above Y, then R is not eventually constant. No such bound for the actual orbit is established. The expected square-divisor burden remains far below the elementary quadratic-height budget and also the o(n²) per-index deficit under the previously stated Vojta assumption; those estimates do not contradict it. No estimate on the deterministic C(n) follows. Eventual K constancy instead forces C(n)*product_(p>Y)R_p(n)=-1 on the opposite diagonal sign; the distinct-prime conclusion for R does not transfer to K without separately controlling C.

## 5. Fresh arithmetic replay of earlier witness

In the local container, using the integer division-polynomial recursion with w_0=0,w_1=1,w_2=2,w_3=3,w_4=-20 modulo M=14051³, computed t_3033=w_3032*w_3034/w_3033² modulo M. Output:
 t=2722686576323
 D(t)=2119812362937
 divmod(D(t),14051²)=(10737,0)
 (-2t)^((14051-1)/2) mod14051=14050.
This independently confirms the recorded exact valuation two and negative character at this witness. It does not replay the full archived first-block scan or recheck the regularity/order certificate. No new scan, no independent human review. Main and PR83 unchanged.
