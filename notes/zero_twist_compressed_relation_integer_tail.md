# Zero-twist tail: unconditional integer transfer for compressed ordinary relation lattices

2026-12-16. Status: Proof given, AI-derived, independent review pending. Continues zero_twist_growing_exceptional_baseline_absorption.md at head 85df6a0. Named inputs: fixed algebraic discriminant targets and independence of P and each target (PR92 TORUS_EXCEPTIONAL_MASK_AND_RARE_ORDER_TAIL); local simple-root identification and exceptional baseline decomposition (PR93 sections45–47); canonical height bounds. The aligned short-relation estimate in PR92 TORUS_PRIMARY_ALIGNED_SHORT_RELATIONS is a profinite phase estimate, not the actual-integer transfer below. PR92 TORUS_LIFTED_LATTICE_GCD_COLLISION_REPULSION already identifies the lifted first-block shortest-vector barrier; the parallel case is explicitly retained below. No generalized-GCD conjecture or new prime-density assumption. No full sign-infinitude theorem, main and PR83 untouched.

## 1. Rectangular log-prime budget

Let A range over the fixed finite collection of algebraic points above roots of D(1-z), with either ordinate sign. Outside the fixed bad primes, for an accessible degree-one reduction at p, A=[h]P modulo p, with h mod r and r=ord(P mod p). The ordinary relation lattice is
    Lambda(p,h,A) = {(a,b) in Z² : a+b h = 0 mod r}.
Use h and A together to label a prime-hit; for each prime there are at most twelve possible h. Fixed fields and their degree-one places can be counted with a fixed multiplicity. If a nonzero vector (a,b) lies in Lambda, the nonzero characteristic-zero point [a]P+[b]A reduces to O. Nonvanishing follows from the archived independence. Canonical height comparison gives log norm of its denominator ideal O(1+a²+b²), uniformly in the fixed target set.

For any real X,Y>=1, sum over the O(XY) nonzero integer vectors with |a|<=X, |b|<=Y and the fixed targets. A union bound on their denominator prime divisors gives
    sum_{(p,h,A): exists nonzero relation in rectangle} log p
       << X Y (X²+Y²).                                      (1)
All primes are included, with no magnitude ceiling. Multiplicities from places and targets are bounded. At a simultaneous exceptional depth-two hit all these relations reduce to O modulo p², which improves only the constant in (1); no fictitious saving in the exponent. Importantly (1) applies even when target order m=r/gcd(r,h) is comparable to r, not just the previously controlled small-target sectors.

## 2. Actual-index tail for r<=N

Fix exponents a0,b0>=0 and let gamma=a0+b0+2 max(a0,b0). At a hit of ordinary order r require a nonzero relation with
    |a|<=r^a0, |b|<=r^b0.
For r in [R,2R), (1) gives logarithmic prime-hit mass O(R^gamma). Since r<2p by Hasse for p>=5, log p >> log(2R). Each hit congruence contains at most N/r+1<=2N/r indices in [1,N] for r<=N. Its contribution to the count of integer indices is therefore bounded by
    O(N R^(gamma-1)/log(2R)).
For any cutoff T(N)->infinity, the union over T(N)<r<=N has o(N) incidence if gamma<1, by summing dyadic blocks. A quantitative bound is O(N T^(gamma-1)/log(2T)) with constants depending on the exponents.

At the boundary gamma=1 impose additionally that the rectangle has dimensions X(R),Y(R)>=1 with X Y (X²+Y²) << R/(log(2R))^eta for a fixed eta>0. Then the dyadic sum is O(N/(log(2T))^eta), still o(N). In particular, writing lambda for the shortest Euclidean nonzero relation length, the entire sector
    T(N)<r<=N, lambda<=r^(1/4)/(log(2r))^eta
has o(N) incidence for every eta>0. This is an actual-index estimate, not a Haar assertion or a prime-bounded computation.

## 3. Actual-index tail for r>N: the nonparallel relation

At an ACTUAL hit index n<=N, h=n mod r, so r divides a+b n. A short relation is called nonparallel here if a+b n !=0 in Z. (Parallel means it is a multiple of (-n,1); see section4.) If r>N and a0<1, a nonparallel relation in the above rectangle gives
    r<=|a+b n|<=r^a0+N r^b0.
For all sufficiently large N this implies r/2<=N r^b0, hence
    r <= (2N)^(1/(1-b0))
provided b0<1. Thus every prime-hit with such a relation is in a single rectangle of dimensions O(N^(a0/(1-b0))), O(N^(b0/(1-b0))). Since p>r/2>N/2, (1) bounds the number of these prime-hit classes by
    O(N^(gamma/(1-b0))/log N).                             (2)
Each congruence modulo r>N contains at most one actual index. Therefore the entire nonparallel sector r>N, with NO upper cutoff on p or r, has o(N) incidence whenever
    a0 + 2 b0 + 2 max(a0,b0) <= 1.                       (3)
Equality is allowed thanks to the log N in (2).

A useful isotropic boundary refinement: require a nonparallel relation of Euclidean length at most
    r^(1/5) (log(2r))^beta,  0<=beta<1/5.
Then r<= (N+1) r^(1/5) log^beta(2r), implying
    r << N^(5/4) (log N)^(5beta/4).
For clarity, this inversion follows by monotonicity of r^(4/5)/log^beta(2r) for sufficiently large r and evaluation at C N^(5/4) log^(5beta/4) N. The common bounding rectangle has both dimensions O(N^(1/4) (log N)^(5beta/4)). Equation (1) then gives O(N log^(5beta) N) total log-prime mass, and dividing by log N yields
    O(N/(log N)^(1-5beta))=o(N).                         (4)
For r<=N the same threshold is strictly below r^(1/4)/log^eta r eventually, so section2 applies. Equivalently one may take length <=(r log(2r)/L(r))^(1/5) with L(r)>=1 tending to infinity: first the same argument at beta=1/5 bounds r=O(N^(5/4) log^(1/4) N), then for r>N replace L(r) by inf_{x>N} L(x)->infinity, giving log-prime mass O(N log N / inf L) and o(N) hits. No assumption of summability of the full exceptional baseline used.

## 4. Parallel case and polynomial-order window

It is essential NOT to use r<=|a+bn| when a+bn=0. For r>N the short vector may be the actual relation (-n,1), with no upper bound on r from it. If the relation length is <= r^(1/5) log^beta(2r), parallelity forces
    n <= r^(1/5) log^beta(2r).
Fix any epsilon>0 (epsilon<4 is enough for a nonempty window). For r<=N^(5-epsilon) this gives n=O(N^(1-epsilon/5) log^beta N)=o(N). Thus the entire compressed sector
    T(N)<r<=N^(5-epsilon),
    lambda(Lambda)<=r^(1/5) log^beta(2r), beta<1/5
has o(N) incidence, whether or not the shortest relation is parallel, by sections2–3 and the small-index count. Beyond this polynomial window the first-block parallel case cannot be discarded by this argument. Indeed for r>n²+1 the shortest vector is exactly +/-(-n,1): every independent vector has determinant with it a nonzero multiple of r, giving length >=r/sqrt(n²+1)>sqrt(n²+1). Thus at extremely large r the compressed threshold may hold automatically; omitting the parallel restriction would incorrectly claim to solve the generic first-block square-hit problem. This matches the earlier lifted-lattice rigidity barrier.

## 5. Consequence for the zero twist and remaining problem

Both an exceptional negative A_p baseline and a negative H_p rare correction require one of the accessible hit congruences. The estimates above count the union of ALL hits satisfying the stated relation conditions, and therefore apply simultaneously to either sign correction, independent of normalized units and prime exponents. In the enlarged hybrid of zero_twist_growing_exceptional_baseline_absorption.md, remove these compressed sectors from the omitted product: for baseline orders tending to infinity and the rare high-high sector, their effect on the actual integer signs is o(N). In the phase-compatible hybrid one must still absorb or retain fixed-order high-clock odd baselines separately; no claim of negligibility for fixed r. The .386 and .433 sufficient discrepancy margins for the respective hybrids are unchanged.

This controls a new generic-target subpopulation (m can be comparable to r), with no upper prime bound. The remaining exceptional and rare population may be well-rounded (shortest length near sqrt(r)), or may have extremely large r>N^(5-epsilon) and only the parallel short relation. Neither is controlled. The recent literature on generalized gcds of elliptic divisibility sequences (Silverman, arXiv:math/0402016; Barroero–Capuano–Turchet, arXiv:2205.05562) also does not give an unconditional uniform number-field estimate adequate for these remaining populations. The user-specific target is still the negative product incidence below .433, not a general elliptic Wieferich-prime count. No full sign-infinitude conclusion. This is an analytic proof using the archived height inputs; no new numerical prime scan or independent CI execution claimed.
