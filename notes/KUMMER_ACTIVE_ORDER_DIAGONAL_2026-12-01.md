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
