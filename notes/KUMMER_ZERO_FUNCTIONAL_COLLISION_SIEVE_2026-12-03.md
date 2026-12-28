# Zero-functional endpoint collisions and auxiliary divisor sieve

AI-authored proof, independent review pending. Complements KUMMER_PRIME_SIDE_DECOMPOSITION_PROOFS_2026-12-03.md (0a91958), KUMMER_WEIGHTED_TRACE_POLYNOMIAL_SIEVE_2026-12-03.md (dc8e2e8), and KUMMER_JOINT_SUPPORT_VALUATION_ENDPOINT_SIEVE_2026-12-02.md. No full second-moment, weighted-tail, support-tightness, S2 or Problem H theorem.

## 1. Weighted endpoint target

For J:y²=x³−2x²+2x, P=(1,1), T=(0,0), write N_p=p+1−a_p and d_p=ord(P mod p). Work at good rational primes X<p<=2X and prime q in a band Q<q<=2Q with Q comparable to sqrt X (fixed comparison constants). Let z_{p,q} count eligible marked-point incidences U for which the q-primary part of J(F_p) is cyclic, q|N_p, and P,U in qJ(F_p). Use the fixed bounded candidate multiplicity (at most 12 when counting both signs). Put Z_q=sum_p z_{p,q} log p. All counts below are upper bounds, so omitting restrictions is legitimate. If I_p=N_p/d_p=cq, c<=C fixed, and U lies in <P,T>, then the q-divisibility conditions hold for odd q, and the inverse-square weight is O_C(Q²/X²). Restrict here to the cyclic stratum, with noncyclic/repeated cases handled separately as in the endpoint notes.

The dyadic weighted contribution W(X,Q) of these accessible incidences is at most O_C(Q²/(X² log X) sum_q Z_q). Hence at Q comparable to sqrt X a sufficient bound is sum_q Z_q << X/log^eta X for any eta>0. A sufficient second-moment hypothesis is sum_q Z_q² << X^(3/2) log^b X for any b<1: Cauchy–Schwarz with O(sqrt X/log X) q gives W << log^((b−3)/2) X, summable over X=2^j. In particular b=0 suffices. These are implications, not arithmetic moment estimates.

## 2. Diagonal and equal-order collisions (unconditional)

Expand sum_q Z_q² into same-p terms and ordered distinct-prime collisions. Each p has O(1) prime divisors q comparable to sqrt X in N_p by Hasse. Bounded multiplicity and the prime upper bound give same-p terms O(X log X).

For equal group orders define b_n=sum_{p~X,N_p=n} log p. Hasse confines p to an interval of length O(sqrt X) for fixed n; the short-interval prime upper bound gives b_n<<sqrt X. Also sum_n b_n<<X. Thus sum_n b_n²<<X^(3/2). Each n contributes only O(1) q, so equal-order distinct-prime collisions are O(X^(3/2)). Both estimates hold without GRH or accessibility.

## 3. Unequal-order collision reductions (unconditional)

Write N_p=mq, N_p'=m'q, so m,m' comparable to sqrt X. The zero condition implies [m]P=[m]U=O in J(F_p), and similarly for m', even for cyclic higher q-valuation (qG has order N_p/q). For each prescribed m',q the possible second-prime logarithmic mass is O(sqrt X) by Hasse and the short-interval prime bound. This does not exploit the marked points.

For gcd(m,m')>=G, fixing p,q,m first gives at most O(sqrt X tau(m)/G) choices of m' by summing over divisors of m at least G. Hence the collision mass is O_epsilon(X^(2+epsilon)/G), insufficient in general. Direct counting of all multiplier pairs gives the weaker O(X^(5/2)/(G log X)). No saving claimed.

For reduced ratio m/m'=a/b with a,b<=K, gcd(a,b)=1, fixing m forces a|m and m'=mb/a. Because the multipliers are comparable, b=O(a). Thus the number of m' is O(sum_{a|m,a<=K} a), also O(K²). Define
L_a(X)=sum_{p,q: a|N_p/q} z_{p,q} log p.
Then the collision mass for these ratios is
C_{<=K}(X) << sqrt X sum_{a<=K} a L_a(X) << K² X^(3/2).
More generally for a prescribed finite ratio set R and r_a=# {b: a/b in R in lowest terms}, the bound is sqrt X sum_a r_a L_a(X) << |R| X^(3/2). Fixed ratios are thus controlled at the target moment scale. For K=log^delta X, delta<1/2, the square root of this restricted collision mass, multiplied by sqrt(#q)/(X log X), is summable; likewise |R|<=log X/(log log X)^(2+epsilon). This is a contribution to a sufficient second-moment bound, not a separate prime-set exclusion: a restricted pair sum is not itself the square of a prime sum.

## 4. Small-modulus refinement (conditional)

Assume the linear adelic image of J over Q has finite index in GL2(Zhat), and Dedekind zeta GRH for the full a-division fields used in effective Chebotarev. These are explicit inputs; no new proof of the adelic input is claimed. The relevant a are at most a fixed power of log X. Since a|N_p/q implies a|N_p, and each p has boundedly many q and incidences,
L_a(X) << sum_{p~X:a|N_p} log p.
We can drop the large-q condition entirely for this upper bound.

For additive Haar M in Mat_2(Z_l), condition on the minimum valuation r of the first-row entries. For r<k this has probability (1−l^-2)l^(-2r), and det M is l^r times a uniform linear functional of the second row. For r>=k the determinant is automatically divisible by l^k. Consequently
Pr(l^k|det M) = l^(-2k)+(1−l^-2)sum_{r=0}^{k−1}l^(-2r)l^(-(k−r))
= (1+l^-1)l^-k−l^(-2k−1).
Since I−g ranges in a subset of all matrices as g ranges over GL2, divide by the invertible density (1−l^-1)(1−l^-2) to upper-bound the GL2 probability by l^-k/(1−l^-1)^2. CRT and finite-index comparison give Haar density of a|det(I−g) at most O(a^-1(a/phi(a))²). This is not a pointwise O(1/a) bound with an absolute constant.

Effective Chebotarev under the stated GRH for Q(J[a]) yields uniformly for a<=K=log^delta X
L_a(X) << X/a*(a/phi(a))² + sqrt X a^C1 log^C2 X
for fixed constants C1,C2. Indeed the degree is <=a^4, ramification is outside a and fixed bad primes, and the standard discriminant bound log |D|=O(a^4 log(2a)) suffices for a polynomial-in-a error; logarithmic prime weights follow by partial summation. Any standard GRH effective Chebotarev bound with polynomial dependence on these parameters suffices. Finitely many ramified p can be omitted, and p~X cannot divide a for large X. The a=1 case is elementary.

The average sum_{a<=K}(a/phi(a))² << K follows by expanding the multiplicative factor as sum_{d|a} h(d), where h is supported on squarefree d with h(l)=(1−1/l)^(-2)−1=O(1/l); the Euler product sum h(d)/d converges. Thus
sum_{a<=K} a L_a(X) << XK + sqrt X K^(C1+2) log^C2 X << XK.
The conclusion also holds for K<=log^D X with any fixed D>0 and variable integer K>=1. Therefore
C_{<=K}(X) << K X^(3/2)
under the stated inputs. This improves quadratic to linear dependence on K, without Chebotarev at aq.

For K=log^delta X, delta<1, the normalized square-root contribution to the sufficient second-moment criterion is O(log^((delta−3)/2) X), summable. At the boundary K<=log X/(log log X)^(2+epsilon) also suffices. Again these control selected collision terms, not all collisions or the actual prime mass in isolation. The remaining reduced ratios of large complexity are unresolved.

## 5. Scope and review

No arithmetic bound for the complete Z_q second moment has been obtained. The general unequal-multiplier collision term remains open. The conditional small-a estimate does not imply the corresponding large-q first moment, uniform joint support or the logarithmic projective moment. The weighted bounded-cofactor assumption does not discard density-zero exceptions in inverse-square weight. Proof only; no numerical rerun, independent review, or CI verification claimed. No PR83 modification.
