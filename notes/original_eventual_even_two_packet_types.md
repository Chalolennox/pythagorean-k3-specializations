# Original branch: consequences of eventual even zero multiplicity

2026-12-20. AI-derived proof given; independent review pending. Complements original_euclidean_accumulation_cubic_parity.md (eventual odd parity) and vertical_multiplicity_nested_prime_accumulation.md. The multiplicities here are auxiliary Euler-factor zero multiplicities, not analytic ranks.

On nP write F_n=u^6-30u^4v^2-24u^2v^4-v^6, gamma numerator A_n=2uv(v^2-u^2). Let A(n) be the eligible primes p>=5 dividing F_n with (A_n/p)=+1; I(n) the p>=5 inert mod4 primes dividing F_n to odd depth. Then W_n=(-1)^|A(n)|, and (-1)^|I(n)|=(-1)^n sign(F_n); see original_sextic_symmetric_difference_parity_carrier.md.

1. Exact opposite-parity anchor. At 2P=(1/4,-5/8) (with P=(1,1)), t=3/4, F_2=-97543=-23*4241 and A_2=168. Both factors prime by trial division through their square roots. Euler criterion gives 168^11=-1 mod23, 168^2120=1 mod4241. Thus A(2)={4241}, I(2)={23}; both of these primes have depth one. (The y coordinate is obtained by the usual tangent formula.)

2. Suppose |A(n)| is even for every n>=N0. For ANY finite prime set S containing 23,4241, there exists an even return progression n=2 mod L on which both anchor primes have depth one and their respective eligibility fixed, and no p>=5 in S outside these two divides F_n. Proof: freeze the anchor's finite local data by sufficiently small p-adic open subgroups of J(Q_p). The homogeneous primitive sextic divisor condition is locally constant, including at primes where necessary to use the infinity chart. At 2P all these primes are good for J except 2; the return modulus may also be made even. Every late n on this progression therefore has an ODD number of eligible primes outside S. In particular infinitely many distinct eligible primes would necessarily occur, and their contribution has relative density 1 on this return progression. This proof does not factor any of the new orbit values.

3. Two disjoint packet types. Both real signs of F recur on this progression. Since n is even and I(2) has cardinality one, for every late n in the return progression,
    (-1)^|I(n) outside S| = -sign(F_n).
The two fresh prime sets (outside the fixed anchor support) thus have these parities:
    sign F    eligible   inert odd-depth   symmetric difference
       +         odd          odd                  even
       -         odd          even                 odd
Choose an index beyond N0 in either desired arc, then enlarge S to contain ALL divisors of its F_n and repeat the return to 2P. This gives an infinite succession of raw prime packets, pairwise disjoint outside {23,4241}, with arbitrary prescribed choices of real sign and the displayed parity type. The construction is conditional on eventual even eligibility; the real rotation and finite congruence construction are exact. Analogous opposite-anchor escape under eventual odd eligibility uses n=1, as in original_euclidean_accumulation_cubic_parity.md.

4. Limitation. The fresh packets need not have individually growing eligible multiplicity. The argument neither proves nor refutes eventual even eligibility (or eventual odd eligibility). Unbounded raw inert count on each arithmetic progression, established in vertical_multiplicity_nested_prime_accumulation.md, does not establish nonconstant eligible parity. If one could prove that the eligible primes outside some finite cutoff contribute an even number infinitely often on the corresponding odd-anchor return progression, that would exclude eventual evenness. The converse orientation is the original positive-root-number infinitude problem. Eventual evenness itself would already give infinitely many positive original root numbers. No rank or BSD claim. No changes to main or PR83.
