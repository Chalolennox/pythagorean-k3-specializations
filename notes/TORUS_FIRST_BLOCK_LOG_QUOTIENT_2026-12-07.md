# First-block elliptic logarithm collisions and a sparse-count criterion for the rare tail (2026-12-07)

AI-authored proof given and executed finite diagnostic, independent mathematical review pending. Continues TORUS_PRIMARY_PHASE_AND_TARGET_RARE_TAIL and TORUS_EXCEPTIONAL_MASK_AND_RARE_ORDER_TAIL. Original nP branch. No proof of the large-prime rare-tail bound, full K variation, or Problem H.

## 1. Exact moving-prime quotient

Exclude p=2,3,23. For a rational simple sextic target A in J(Q_p) accessible modulo p, choose h mod r=r_p with A=hP mod p. Put s=depth([r]P), and alpha_p=log_J([r]A)/log_J([r]P) in Q_p. Both logarithms are defined in J_1 and the denominator is nonzero. As p does not divide r (prior rational two-torsion/Hasse lemma), for every integer n=h mod r, unit derivative of D at the target and etale t-coordinate give
    v_p(F_n)=depth(A-[n]P)=s+v_p(n-alpha_p).
This equation is on the chosen reduction disk; off it the selected target does not describe a hit. If alpha_p is not integral then e<s, constant. If alpha_p is integral, the rare sign R_p is negative exactly when k_p=(-2t_n/p)=-1 and v_p(n-alpha_p) is odd positive, by the previous exact depth law. At a regular prime s=1, alpha_p is always integral and square hits are equivalent to n=h mod r AND n=alpha_p mod p. At an exceptional prime a negative rare sign still requires those two congruences, but the quotient must be computed at precision s+1 rather than merely modulo p². There is no independence assertion about the finite discrete logarithm h and local logarithm quotient alpha_p.

For p>N, each target determines at most one n in 1..N through the latter congruence; the former is a collision check. Since p and r are coprime the CRT defines a unique class modulo pr. Its least nonnegative representative is nonzero because the target is affine. A first-block collision means this representative lies in 1..p-1. At regular primes it is an exact square hit, but exact parity requires a further valuation check. At exceptional primes it is necessary for the rare correction, not for the deterministic baseline. At p>n such a collision forces alpha_p to be a p-adic unit and equal depths for the two marked points at their reduction orders.

## 2. Actual executed diagnostic

Stdlib Python scan code/verify/torus_first_block_log_quotient.py. Full affine orbit walk modulo p² up to the first point reducing to -P, so all accessible classes and exact r are enumerated. Compute the formal parameter of [r]P modulo p² by the final inverse chord slope, also cross-check via binary multiplication. At each target Hensel-lift t and y separately, compute formal parameter of [m]A via binary multiplication to the exact reduction order m=r/gcd(h,r). On this depth the logarithm equals the formal parameter modulo p². Therefore alpha_p mod p is (r/m)*(z([m]A)/p)/(z([r]P)/p). Independently cross-check the resulting CRT index by translating hP by k[r]P in its formal disk. Every first-block hit is additionally checked with the modular division-polynomial recurrence. The archived script includes a modulo-p³ replay of the hit; this additional modular check was executed separately on the identical recurrence. No factorization of orbit integers needed.

Executed through 10000:
TOTAL 1226 regular 1224 exceptional 2 target_hits 358 negative_target_hits 198 first_block 0 negative_first_block 0

Executed through 20000:
EXCEPTIONAL 29 12 hits 0
EXCEPTIONAL 797 136 hits 0
FIRST_BLOCK 14051 1383 267 461 3033 3033 negative True
TOTAL 2259 regular 2257 exceptional 2 target_hits 710 negative_target_hits 376 first_block 1 negative_first_block 1

For the unique witness p=14051,n=3033, modular division-polynomial replay:
 t mod p² = 118588533; D(t) mod p² = 0
 t mod p³ = 2722686576323; D(t) mod p³ = 2119812362937 = 10737*p²
 t mod p⁴ = 7753550751351217; D(t) mod p⁴ = 28844410216609384
 (-2t/p)=-1 (Euler criterion residue 14050).
Thus v_p(F_n)=2 exactly and R_p(n)=-1, since p is regular. This is a genuine example with p>n, not just a potential collision. The two exceptional primes have no target hits in the scanned range; the supplied script reports exceptional primes separately and does not implement higher-depth quotients if an exceptional hit exists beyond the scan. No asymptotic extrapolation.

## 3. Weaker precise sufficient hypothesis for eliminating the entire large-prime rare tail

Let B(X) count distinct primes p<=X admitting at least one accessible negative-character first-block collision as defined in section 1, including exceptional primes with integral alpha_p. One may count prime-target pairs instead, changing the upper bound by at most a fixed factor. A sufficient hypothesis is
    B(X)=o(sqrt(log X)).                                     (FB)
Indeed the canonical height of P gives log |F_n| <= C n² (adjust C for small n). A negative rare contribution at p>N, n<=N implies p²|F_n, hence p<=exp(C' N²) for fixed C'. For every prime at most twelve target classes can each give at most one n<=N, so the number of indices affected by any such prime is <=12 B(exp(C' N²))=o(N) under FB. This removes ALL the very-large-prime rare corrections, without upper restrictions on r or m and with no separate independence assumption. FB is not proved. A sufficient stronger weighted hypothesis is sum_{p with a collision} (log p)^(-1/2)<infinity: finite terms contribute o(sqrt(log X)), and for the tail, B(X)/sqrt(log X) is bounded by the remaining weighted mass. For a heuristic where the p residue is uniform independent of the finite residue, at most (p/r+1) of the p residues meet a first-block condition, hence probability <=1/r+1/p per accessible target. This is not an estimate on actual primes; especially no conclusion from the heuristic if r is small. If orders are comparable to p it suggests log-log growth of collision counts, well below FB.

Under FB the growing-cutoff rare product has the same two positive limiting sign frequencies as the full rare product on actual indices (by the previous unconditional small-prime approximation). The deterministic exceptional masks remain an independent unresolved obstacle, and even controlling them would not settle the varying constant-radicand component of W. No new theorem on the exceptional baseline, no proof of FB, no full root-number conclusion. Main and PR83 unchanged.
