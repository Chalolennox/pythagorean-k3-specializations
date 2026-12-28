# Active-order diagonal bounds (2026-12-01)

AI-authored. Proof given, human review pending. Conditional on independence of P and each candidate U modulo torsion over characteristic zero (and on the corresponding higher-rank independence for simultaneous subsets). No GRH required for the height argument. No claim on Problem H.

Fix a number field containing all candidate points. Exclude finitely many bad primes. At an active rational prime choose a prime above it and an accessible candidate U, so Ubar belongs to <Pbar>, whose order is d_p. Finite union over candidates and primes above p costs only a fixed constant.

## Global height bound

For r independent points including P, all reducing into <Pbar>, the relation lattice in Z^r has index d_p. Minkowski gives a nonzero vector of norm O(T^(1/r)) when d_p<=T. Independence ensures its characteristic-zero point Q is nonzero. The canonical height of Q is O(T^(2/r)); the logarithmic norm of its denominator ideal is O(1+T^(2/r)), by comparison of naive and canonical heights. Each prime of reduction to O divides that denominator. There are O(T) integer vectors in the box. Summing their denominator logarithms, counting each rational prime at most once on the left, proves H_r(T)=sum_{d_p<=T, simultaneous accessibility} log p << T^(1+2/r).

For r=2 this gives H_act(T)<<T^2, assuming independence for every candidate. For a prime interval (X,10X], dyadic order bins contribute O(1/log X) each to the inverse-square moment, hence O(1) in total. Rank one alone gives O(X^(1/3)/log X) by splitting at X^(1/3). For r>2, d_p >> sqrt(log X) by the denominator height of d_p P, and the dyadic sum gives O((log X)^(-3/2+1/r)). In particular r=3 gives exponent -7/6. This applies only to simultaneous independent accessible subsets, not all active primes.

## Global weighted improvement

Partial summation of H_act(T)<<T^2 gives sum_{d_p<=T,active} log(p)/d_p^2 << 1+log T. Hasse gives d_p<<X for p<=X. Thus sum_{p<=X,active} log(p)/d_p^2 << log X. Partial summation in p yields sum_{p<=X,active} 1/d_p^2 << 1+log log X.

Let M_j=sum_{10^j<p<=10^(j+1),active} d_p^-2. Then sum_{j<=J} j M_j << J and sum_{J/2<j<=J} M_j <<1. For fixed 0<gamma<1, at most O(J^gamma) indices in this half-block have M_j>=J^-gamma. Summing dyadic blocks shows that outside O(J^gamma) exceptional indices up to J (adjusting fixed constants), M_j=O(j^-gamma). Since D_m<=144 phi(m) M_j, the same holds for each fixed frequency. This is density-one decay in decade index, not polynomial decay in p, not summability, and not Fourier cancellation.

## Gcd route

For independent P,U, let G_U(n)=log Norm gcd(B_n(P),B_n(U)), where B denotes denominator ideals. Accessibility at d_p=n forces a common prime divisor. Thus M_{2,U}(X)<= (log X)^-1 sum_{n<<X} G_U(n)/n^2. A bound G_U(n)<<n^(1-eta) for eta>0 suffices for O(1/log X); G_U(n)<<n only yields O(1). No such gcd bound established. The global alternative H_act(T)<<T^2/(log T)^(1+epsilon) would imply convergence of sum_active log(p)/d_p^2 by partial summation. This is a sufficient target only.

## Next computation

Measure H_act(T) by order bins, not merely prime bins; stratify by accessible coordinate multiplicity and actual independent rank, and measure inverse moments s=1,2,3 and diagonal energy by frequency. A finite prime cutoff censors H_act(T), so report it as a lower bound for the global counting function, not an upper bound. Independence certificates must be explicitly linked and reviewed before removing the hypotheses above. No new Magma run performed.

Review request: verify the relation-lattice index, denominator height comparison over a fixed number field, finite union, both partial summations and exceptional-decade count. The Dec 1 reviewer considered rank-one bounds only; these new deductions have not yet been independently reviewed.


## Independent AI review (December 1)

Claude's [review on PR #83](https://github.com/Chalolennox/pythagorean-k3-specializations/pull/83#issuecomment-7319592961) found no error in the relation lattice, height argument, partial summations, exceptional-decade estimate or gcd reduction. Human review remains pending. Explicit independence certificates for the actual candidates remain outstanding; no hypothesis is discharged by this review. Exact flat-array source and order-bin computation remain missing.

## Further deductions: critical unweighted summability

Proof given, human review pending; these deductions postdate the above review. Retain the same independence hypothesis. Let S2=sum_active d_p^-2. In the order bin 2^k<d_p<=2^(k+1), H_act(T)<<T^2 bounds the weighted prime mass by O(2^(2k)). Hasse gives log p >> k for sufficiently large k. Thus the bin contributes O(1/k) to S2. Any saving H_act(T)<<T^2/(log T)^eta with eta>0 gives O(k^(-1-eta)), hence S2<infinity. The stronger eta>1 requirement applies only to the log-p-weighted sum, not S2.

For any eta>0 the subclass log p >= (log d_p)^(1+eta) is summable in S2: the same order-bin estimate gives O(k^(-1-eta)). For any delta>0 the subclass d_p >= sqrt(p)(log p)^delta is summable even without accessibility, by comparison with sum_p 1/[p(log p)^(2delta)] and the prime number theorem. Thus the remaining region is exp((log p)^(1/(1+eta))) < d_p < sqrt(p)(log p)^delta. Finite exceptional small primes are immaterial.

For every epsilon>0, partial summation of H_act(T)<<T^2 gives convergence of sum_active log(p)/d_p^(2+epsilon), since the tail integral is bounded by a constant times integral_1^infinity t^(-1-epsilon) dt. The inverse-square endpoint remains open.

If S2 converges then sum_p ||v_{p,m}||^2 converges for each fixed m by the existing 144 phi(m) majorant. This is not convergence of sum_p v_{p,m}; cancellation and uniform frequency control remain separate.

## Proposed numerical diagnostic (not executed)

Through 10^7 stratify active primes by rho=log(d_p)/log(p), accessible multiplicity, and prime decade. Report counts, sum d_p^-2, sum log(p)/d_p^2 and fixed-frequency diagonal energy. In particular report F_m(X)=sum_{X<p<=10X,d_p<sqrt(p)} ||v_{p,m}||^2 / D_m(X,10X), undefined for zero denominator. Also report order-bin H_act(T) truncated by the prime cutoff, explicitly a lower bound for the global quantity. No new numerical result claimed.

Neither the reviewed nor new deductions resolve the odd window, extreme tail, C_prime=C_Haar=1, or Problem H. PR #83 remains untouched.
