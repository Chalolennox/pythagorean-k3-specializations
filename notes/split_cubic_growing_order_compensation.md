# Growing-order primary separation and a necessary primitive-parity mass

2026-12-17. Proof given, AI-derived; independent review pending. Builds on split_cubic_ordinary_clock_primary_separation.md at 8b17b7630ce5461049636fe1da9d0dceefe261a1 and relative_selmer_division_clock_zeta.md. Original nP branch. No new prime scan, no full-tail estimate or infinitude theorem. Main and PR83 unchanged.

## 1. Replace the fixed ordinary model by a logarithmically growing one

Use the two cells A={n=163 mod510}, B={n=463 mod510}, and S_Y, the archived split-cubic multiplicity product for Y=999983. Keep notation Q for the coordinate product, beta,epsilon,gamma for the three primitive-order bits, and set alpha(r)=beta(r)+epsilon(r) in F2. Thus the Q-bit is
    sum_(r|n-1) alpha(r) + sum_(r|n+1) alpha(r)
    + sum_(r|n) beta(r)
    + sum_(r even, n=r/2 mod r) gamma(r)
    + i(n-1)+i(n+1),
where i is the extra index valuation bit, the sum of indicators of divisibility by r_p p^j over p=3 mod4, p>=5, j>=1. All bits are interpreted as 0/1 for incidence bounds. The last expression is exact, not an independence model.

Let T=floor(log N/(8 log 2)), for N large. Truncate the three primitive-order sums at r<=T, and the i sums at r_p p^j<=T. Drop every modulus divisible by17, which contributes nothing on A or B by the all-order primary exclusion. The resulting sign Q_T is periodic with a 17-free period dividing L_T=lcm{1<=m<=T:17 does not divide m}. We have log L_T<=4T log2: for dyadic integers 2m, the product of prime powers newly appearing in lcm(1,...,2m) compared to lcm(1,...,m) divides binom(2m,m), by the floor formula for each prime valuation. Summing the bound 2m log2 at dyadic scales and rounding T up to a power of2 gives the displayed inequality. Hence L_T<=N^(1/2). This is deliberately conservative and requires no prime number theorem.

Approximate the FIXED 17-free part of S_Y by a fixed 17-free periodic sign, with arbitrarily small density error, by the previously established local depth truncation. Its period M is fixed once the error tolerance is chosen. The joint product with Q_T and any fixed 17-free periodic multiplier has period dividing a constant times L_T. After conditioning on n=13 mod30 and either n=10 or4 mod17, CRT gives equal complete-period means. In a prefix of length N the discrepancy is O_M(510 L_T/N)=o(1), uniformly in ALL coefficients alpha,beta,gamma up to T. Take N to infinity, then the fixed approximation error to zero. Use the same 547 seed and other interacting split-clock incidence budget as before. Therefore
    liminf_N (1/N) # {2<=n<=N: n in A union B, S_Y(n)!=Q_T(n)} >= delta,
    delta = (1-0.011821169-1/547)/510 > 0.0019340209.
In particular the 49.3175% average conditional mismatch survives the growth of the ordinary-order cutoff. This extension needs neither uniform real equidistribution nor an assumption on primitive parity statistics. The claim here is for full cells without a real-arc restriction. The bound also holds with any fixed 17-free periodic multiplier of Q_T. It is still a statement about S_Y, not all split primes.

## 2. Higher valuation error with the same growing modulus

The extra i correction can be truncated by modulus size, not just prime size. Its error count for m<=N+1 is bounded by
    (N+1) sum_(p>=5,j>=1,r_p p^j>T) 1/(r_p p^j).
Split at p=sqrt(T). For p<=sqrt(T), the geometric tail at each p is <=(1/T)/(1-1/p)<=5/(4T), so the total is O(T^-1/2). For larger p, sum all j and use the established all-prime ordinary order bound sum_(p>Y) 1/(p r_p) << Y^-1/3/log Y. The total normalized error is
    O(T^-1/6/log T + T^-1/2)=o(1).
The two shifts only multiply this by 2. Thus no unresolved higher-valuation error remains in the growing-order separation.

## 3. Necessary harmonic mass in the primitive order window

Define the following nonnegative quantity using the ACTUAL primitive parity coefficients (not numbers of raw prime hits):
    H_N =
      sum_(T<r<=N, gcd(r,510)=1) beta(r)/r
      + sum_(T<r<=N+1, gcd(r,85)=1) (1+1_(3 does not divide r)) alpha(r)/r
      + 2 sum_(T<r<=2N, r=2d, gcd(d,510)=1) gamma(r)/r.
Each restriction follows from the two cells: n is prime to510; n+-1 is prime to5 and17, n+1 also prime to3; the gamma clock has r=2d with d|n, so d is odd and prime to510. In particular these restrictions are not conjectures about which prime orders occur.

For the first sum, each omitted beta term contributes at most floor(N/r) endpoints. For the second each neighbor term contributes at most floor((N+1)/r), with only one neighbor possible when 3|r. For gamma, the odd multiples of d<=N are at most N/d=2N/r. A union bound therefore gives
    (1/N)# {n in A union B, n<=N, Q(n)!=Q_T(n)}
      <= (1+1/N) H_N + o(1).
The o(1) is the explicitly controlled valuation error of section2. This estimate uses integer multiples and has NO additive +1 per primitive order. It does not assert convergence of H_N.

Let U_N=(1/N)# {n<=N, n in A union B, S(n)!=S_Y(n)}, the true omitted split error on these cells. If the proposed full transfer S=Q holds eventually on both cells (or with a fixed 17-free periodic multiplier), the triangle inequality and section1 force
    liminf_(N->infty) (U_N + H_N) >= delta > 0.0019340209.
Equivalently, without assuming the transfer, the actual full mismatch count divided by N has lower bound delta-U_N-H_N-o(1). For example if along a sequence U_N<=delta/2-o(1) and the proposed equality holds eventually, then H_N>=delta/2-o(1) along that sequence. If the actual harmonic series of the three eligible primitive parity populations converges, H_N tends to zero. In that case the omitted split product alone must compensate at least delta on the full prefix, or at least 49.3175% on the two cells, under the transfer hypothesis. More generally the budget identifies a precise moving order window [c log N,2N] whose actual parity mass must be large if the split error is small.

This is a stronger necessary condition than the fixed finite-model budget, not a bound showing that H_N or U_N is small. In particular using the raw number of primes in place of the parity bits can lose large cancellations. No new unbounded arithmetic estimate for beta,alpha,gamma is inferred.

## 4. Why primary exclusion alone cannot finish the problem

There is a sharp abstract obstruction to reasoning only from the support and divisibility formulas. Fix any desired sign sequence on A union B, and any finite starting list of beta bits. Ignore epsilon, gamma and i (or regard their prescribed signs as part of the desired target). Process the cells in increasing integer index n beyond the largest prescribed order. If the current beta contribution to the sign at n is wrong, set beta(n+1)=1, otherwise set it to0. Take every other not-yet-assigned bit as0. The modulus n+1 is even, is 14 mod30, is not divisible by17, and is allowed by the neighbor clock. It contributes at n through n+1, and cannot change ANY earlier index n'<n since all n'-1,n',n'+1 are smaller than n+1. Later assignments likewise do not change the earlier values. This defines one fixed infinite abstract beta sequence, not a different finite model at each N, reproducing the prescribed signs at every sufficiently large index on the cells.

This construction does NOT assert that these bits are realized by the elliptic divisibility sequence of J. It is a rigorous counterexample to any attempt to deduce full separation solely from 17-primary exclusion, the Lambert-series formulas, and the fact that each individual clock is periodic. In particular a pointwise finite product of 17-free clocks need not be approximable in conditional density by finite products. The actual EDS relation between distinct primitive order coefficients is indispensable. It also explains why simply extending the finite split-prime cutoff cannot justify a full conclusion.

Executed BigInt/JS arithmetic for the constant and a finite interpolation replay on all392 indices in the two cells up to100000, prescribing the 547-style ideal seed (-1 on A,+1 on B). The algorithm used199 nonzero beta bits, all even and 17-free, and reproduced all392 signs after all assignments. The general construction is proved above; the finite replay is illustrative only. No actual EDS bits generated or new prime factorizations. The next substantive arithmetic target is a nontrivial bound on the parity-weighted primitive mass H_N, or a joint estimate that rules out the necessary combined budget U_N+H_N. Independent human review and CI pending.