# Reversed recurrence construction and order-based exclusion (2026-12-04)

Follow-up to RECURRENCE_COMPATIBILITY_CHECKS_2026-12-04.md and SPARSE_ELIGIBLE_MASS_COMPRESSION_2026-12-04.md. AI-derived, independent review pending. All statements below concern the original nP branch of J: y²=x³−2x²+2x, P=(1,1), t_n=1−x(nP), unless specified otherwise. Write S_n for the eligible prime support, M_n=prod S_n, H_n for the primitive rational height and N_n for the prime-to-6 absolute sextic value. The canonical F.56 root number formula on this branch is W_n=(-1)^#S_n. The F.57(f) gap-two certificate gives S_{m-1} intersect S_{m+1}=empty for all regular indices m>=2. No proof of Problem H or of an infinite sequence of exact-support restarts is claimed.

## 1. Reverse the order of construction

Rather than find arbitrary shorter rational witnesses and subsequently test their recurrence admissibility, retain the middle coordinate t_m of the original state (t_m,t_{m+1}) and construct the alternate neighbor (t_m,t_{m-1}). On the regular locus t_m finite and nonzero, the equation I(t_m,r)=3 has exactly the two Vieta roots t_{m+1},t_{m-1}; they are distinct for m>=2 since x((m+1)P)=x((m-1)P) would imply 2P=O or 2mP=O. Here I(s,t)=s²t²−2st+4(s+t). This restart stays on the invariant level and reverses direction, following the original two-sided orbit; use the projective elliptic extension at the affine poles (in particular t=0 and infinity). After projecting through x(−Q)=x(Q), the reversed sequence eventually revisits the positive-index orbit. Neither the invariant nor returning to the orbit guarantees signature equality.

The canonical height identity gives log H(t_j)=2 hhat(P) j²+O(1) in the conventional half-x-height normalization. Thus log H(t_{m+1})−log H(t_{m-1})=8 hhat(P)m+O(1)>0 for all sufficiently large m. The ratio of log heights tends to 1, so this is strict height reduction, not a fixed-exponent power saving. By the gap-two theorem, equal exact signatures at the two neighbors are equivalent to BOTH signatures being empty. This is stronger than two positive root numbers. An infinite sequence of exact-support one-coordinate restarts would imply Problem H, but the construction alone does not establish such a sequence.

## 2. Finite-prime exclusion by construction (proved)

For every finite prime bound Y>=5 let L_Y=lcm{r_p: 5<=p<=Y, p prime}, r_p=ord(P mod p). Take m=k L_Y with positive integer k and m>=2. For all such p, mP reduces to O, so (m±1)P reduces to ±P; t_{m±1}=0 mod p and D(0)=−1 for D(t)=t^6−30t^4−24t²−1. Both full sextic supports, not merely the eligible supports, avoid every p<=Y with p>=5. Thus for each fixed Y infinitely many recurrence-compatible strict height reductions have empty truncated eligible signatures on both sides. One can equally use any finite prescribed set of good primes.

Quantifier caveat: for every Y, infinitely many m with no eligible p<=Y does NOT imply infinitely many m with no eligible prime at all. Surviving prime factors can grow with the index. The congruence construction uses no factorization of N_n, but also does not determine its global root number.

## 3. Order-based exclusion (proved given F.57(f))

For any prime p>=5 with r_p | 2m, the reductions of (m+1)P and −(m−1)P coincide. Consequently their projected parameters are identical in P^1(F_p). If finite, the sextic root test and the eligibility character are identical at these two parameters (the latter at a sextic root is nonzero by the established coprimality identity). If infinite, p divides the primitive parameter denominator and does not divide the homogeneous sextic, which is monic in the numerator. Thus membership in S_{m−1} and S_{m+1} agrees for this prime. The gap-two theorem excludes common eligible primes on nP, so neither membership holds:

r_p | 2m  =>  p not in S_{m−1} union S_{m+1}.

In particular if x(2mP)=a_{2m}/b_{2m}² in lowest terms with b_{2m}>0, good reduction implies p|b_{2m} iff r_p|2m. Hence

gcd(M_{m−1} M_{m+1}, b_{2m})=1.

This statement concerns eligible radicals. It does not exclude all ineligible factors when only r_p|2m (as opposed to r_p|m). The same reduction-order argument on nP+T gives exclusion except for the possible F.57(f) common prime 18637; the strict identity above is claimed only on nP.

## 4. Order-based construction and conjectures

Let m_R=lcm(1,...,R) for integers R>=2; alternatively take positive multiples of m_R. Both neighbor signatures avoid every prime with r_p|2m_R, including every p with r_p<=R, no matter how large the prime itself is. In particular the eligible support survives only at primes satisfying BOTH the necessary qualifying-root conditions of F.57 and r_p not dividing 2m_R. This refines the finite-size cutoff. It does not give a bound on the surviving mass. By Hasse's bound an unconditional sufficient size range is p+1+2sqrt(p)<=R, which implies r_p<=R; no exclusion based solely on larger size is asserted.

The following targets are conjectural, not consequences of the above proofs:

* (ER) Infinitely many m>=2 have S_{m−1}=S_{m+1}=empty. Equivalently, infinitely many nontrivial exact-support one-coordinate restarts on the original invariant level (for sufficiently large m these are strict height reductions). ER implies H, and is stronger than merely infinitely many empty signatures, since it asks for distance-two pairs.
* (ER-LCM) For infinitely many R with distinct m_R, both neighbor signatures of m_R are empty. This is a narrower proposed construction, stronger than ER; alternatively one can seek infinitely many distinct successful multiples k m_R for unbounded R. No evidence for the exact lcm subsequence at large R is claimed.
* (Tail-elimination target) Prove that the surviving qualifying primes with r_p not dividing 2m_R contribute no eligible factors at BOTH neighbors infinitely often. This is exactly the remaining ER-LCM condition after applying the exclusions. A bound forcing each surviving product to be 1 would suffice. A growing lower bound on the smallest eligible prime alone is insufficient without a competing upper bound.
* (OC) Infinitely many n admit m<n with S_m=S_n on nP (optionally require S_{m−1}=S_{n−1} too for two-coordinate signature compatibility). Such a restart by translation from an earlier state regenerates the same orbit. OC does not by itself imply H: equal nonempty signatures at arbitrary gaps are not excluded. If log M_n is comparable to n², the established common-radical estimate log gcd(M_n,M_m)=O((n−m)²) forces displacement of order n for OC. A power-saving version requires m/n bounded away from 1.

Keep the earlier SEM conjecture liminf log M_n/log H_n<2 and the separate exact rational compression (EC) conjecture distinct from ER and OC. SEM concerns mass, EC may leave the invariant curve, and neither by itself excludes eventual W=-1. A single-coordinate compatible restart needs both signatures empty, not merely parity agreement. If one only knows W_n=-1 eventually, ER is impossible by the gap-two theorem; this does not contradict arbitrary rational or two-coordinate compression.

## 5. Related algebraic avenue (not a theorem of compression)

For D(alpha)=0, K=Q(alpha), beta=alpha², and primitive u,v, Phi(u,v)=N_{Q(beta)/Q}(u²−beta v²). On nP write x(nP)=a²/b² so u=b²−a², v=b². Over K(sqrt(1−alpha)), u−alpha v=(b sqrt(1−alpha)−a)(b sqrt(1−alpha)+a). If that extension is quadratic, the rational norm of either linear factor is still Phi, by degree compensation. Thus this factorization alone gives no smaller eligible mass. The selective-norm target (open) is an independently constructed algebraic expression whose rational norm is divisible by M_n and bounded by O(H_n^(2−epsilon)) infinitely often. Such an expression would imply SEM (after slightly decreasing epsilon); no expression or existence theorem is supplied. The intermediate range between polynomial prime cutoffs and exp(sigma n²) remains uncontrolled, even with block uniqueness. No Chebotarev density-to-factor-mass inference is valid without further estimates.

## Status

Finite-prime and order-divisor exclusions are exact arguments; the latter depends on the existing gap-two certificate. Strict height reduction and invariant preservation hold by construction eventually. All global tail elimination, infinite exact-support compatible restarts and power-saving reconstruction conjectures remain open. No new numerical execution or primality certificates claimed. No changes to canonical paper or PR83.
