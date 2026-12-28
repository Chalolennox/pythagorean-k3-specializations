# Primary-phase finite certificate and a target-order bound for the large-prime rare tail (2026-12-07)

AI-authored proof given and executed finite computation, independent mathematical review pending. Continues TORUS_PRIMARY_ELLIPTIC_LOG_POWER_SEPARATION, TORUS_MASK_TARGET_ORDER_RESULTANT and TORUS_EXCEPTIONAL_MASK_AND_RARE_ORDER_TAIL. Original nP branch. No proof of full exceptional summability, full collective torus parity variation or Problem H.

## 1. Finite aligned order certificate (executed)

For ell=599 the certified p-adic root index alpha has alpha=574 mod599. For each r=599*d with d=1..8, enumerate u=574 mod599 in [1,r-1], reduce by sign to a=min(u,r-u), and compute the exact gcd of the valuation-preserving primitive part of |psi_r(P)| with the homogeneous sextic at aP. The division-polynomial recurrence and primitive stripping are as in TORUS_EXCEPTIONAL_ORDER_CERTIFICATE. At a good prime p>=5 other than 23 of exact reduction order r, denominator units at 0<a<r ensure this gcd detects exactly a hit modulo p. Removing factors at 2,3,23 is deliberate; no assertion about these fixed primes. The reflection a=min(u,r-u) is valid modulo p and for the exceptional depth-two condition because x(-Q)=x(Q). The algorithm needs no factorization of the large primitive integer.

The C++/GMP script code/verify/torus_primary_aligned_order_scan.cpp was created and compiled locally (g++ -O3, -lgmpxx -lgmp). Actual runs with arguments 4 and 8 completed. The latter stdout was:
ORDER 599 CLASSES 1 NONTRIVIAL 0
ORDER 1198 CLASSES 2 NONTRIVIAL 0
ORDER 1797 CLASSES 3 NONTRIVIAL 0
ORDER 2396 CLASSES 4 NONTRIVIAL 0
ORDER 2995 CLASSES 5 NONTRIVIAL 0
ORDER 3594 CLASSES 6 NONTRIVIAL 0
ORDER 4193 CLASSES 7 NONTRIVIAL 0
ORDER 4792 CLASSES 8 NONTRIVIAL 0
COMPLETE 8

All 36 gcds were 1. For these eight reduction orders there is no aligned sextic hit at any good prime outside the fixed exclusions, regardless of prime size. This is a new finite phase-restricted certificate, not a prime-bounded scan and not a bound for arbitrary r. Important: these orders all have v_599(r)=1, so their masks are already unchanged under the higher-depth translations delta_h for h>=1. The certificate is not a new asymptotic exclusion of masks responding to such translations. It verifies the initial phase and provides a replayable order-based method; the second primary layer begins at r=599² and has not been computed here.

## 2. Exact local depth comparison at a rare correction

Let p>=5,p!=23, n>=1 be a sextic hit with e=v_p(F_n)>0; let A be the corresponding simple Hensel target in J(Q_p). The unit derivative of D and the etale t-coordinate at the target give depth(A-[n]P)=e, with infinite depth interpreted if the difference is zero (independence excludes that). Put r=r_p, g=gcd(n,r), m=r/g, k=n/g. Then [m]A reduces to O, and
 [m]A-[k][r]P=[m](A-[n]P).
By the rational 2-torsion/Hasse argument p does not divide r, hence p does not divide m. The right hand side has formal depth exactly e. The formal depth of [k][r]P is s_p+v_p(k), by the formal logarithm. Therefore, with s_A=depth([m]A),
 if e>s_p+v_p(k), then s_A=s_p+v_p(k);
 if e<s_p+v_p(k), then s_A=e;
 if e=s_p+v_p(k), then s_A>=e.
These are exact consequences of the ultrametric equality/inequality in the formal group, not statistical estimates.

For a negative rare correction R_p(n)=-1, the earlier local law requires e=s_p+v_p(z-z_*) with v_p(z-z_*) odd positive (z is the index coordinate on the residue disk). Thus e>s_p. If p>n, then p does not divide k, so necessarily s_A=s_p. In particular, for a large-prime rare hit at a regular prime the target has exact depth one at its reduction order; for an exceptional prime the target has exactly the same exceptional depth as P. The required depth equality is stronger than merely accessibility or simultaneous depth at least two. This condition does not exclude all such primes or establish their statistical scarcity.

## 3. New unconditional sector of the large-prime rare tail

For each fixed target order m, every accessible prime p supporting such a target divides the norm of the denominator ideal of x([m]A) in the fixed target field. A is nontorsion (archived certificate) and the canonical height comparison gives log of that norm O(m²), uniformly over the finite set of targets. Thus
 sum_(p with a target of order m) log p << m²,
with the sum restricted to rational degree-one target places, no prime ceiling. As before one may count prime-hit pairs by allowing a factor twelve. For p>N and n<=N, every rare negative hit class is contained in one residue class modulo p*r_p. This period exceeds N. Hence at most twelve indices n<=N can be affected per p. Summing over m<=M gives
 # {n<=N: exists p>N with R_p(n)=-1 and target order m<=M}
 << (1/log N) sum_(m<=M) m²
 << M³/log N.
This applies at both regular and exceptional primes. For M=N^(1/3)(log N)^beta, any fixed 0<=beta<1/3, the bound is o(N). No bound on r_p is assumed. The previous order bound r_p<=T(N)=sqrt(N)(log N)^gamma (0<=gamma<1/2) also gives o(N) incidence. Their union therefore has o(N) incidence. The remaining large-prime rare tail is restricted to p>N, r_p>T(N), and target order m>M(N). In addition r_p divides m*n at every hit, so r_p<=m*N. The depth equality in section 2 is necessary throughout the residual sector. For sparse target-order families, replace sum_(m<=M)m² by the sum over that family; this is a direct refinement, not an estimate of actual target-order distribution.

For deterministic exceptional baseline classes with p>N and r_p>T, the same count of primes gives an upper bound O((N/T+1) M³/log N) on index incidence for target orders m<=M, because each class has period r_p. This is o(N) whenever T<=N and M³=o(T log N). The bound does not handle low-order deterministic masks or the full generic sector; cancellations are not needed for this upper bound.

## 4. Scope

The finite computation and new sector bounds do not close the generic aligned deterministic-mask regime, do not prove G or its primary-layer weakening, and do not settle the large-prime, large-order rare tail. The comparison of local depths is exact but not a substitute for a moving-prime distribution theorem. No additional numerical or transcendence theorem claimed. Main and PR83 unchanged.
