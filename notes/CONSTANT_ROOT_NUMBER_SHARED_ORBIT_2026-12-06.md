# Shared elliptic orbit: exact constant-root-number controls (2026-12-06)

Owner accepts simultaneous comparison. Follows CONSTANT_ROOT_NUMBER_COMPARISON_FAMILIES_2026-12-06.md. Choose the two sextic controls (rather than the quadratic twist example) for the closest polynomial comparison. Same original J, P, t_n=1-x(nP) for all three families, no new auxiliary curve. Verified primary paper Desjardins–Naskrecki arXiv:1911.02684v2 pp.8–10, Theorem 2.7, Table 2, formula (3). Positive control C+=27t^6+16 has W=+1 by theorem's worked example (generic rank 2); negative C-=1323t^6+38416 is Table 2 first row p=7,q=1, p²q⁴=4 mod9, sigma=0, W=-1 (generic rank 1). These signs are theorem deductions, not independent Tate-algorithm computations.

Exact BigInt replay in connector environment reconstructed t1..t12 via original recurrence with t1=0,t2=3/4, checked both homogeneous norm identities at all 12 and products of complete archived original factorizations (n=2..9,12); original signs from Euler's criterion at distinct primes, using f=1 on this branch. n1 sign +1 from original formula. n10,11 unresolved. No new primality proofs or factorization of large values. The accompanying Python script is a reconstruction, not separately executed.

n | t approximate | C+ | original | C-
---|---:|---|---|---
1|0|+|+|-
2|0.75|+|-|-
3|-4.444444444444445|+|-|-
4|-1.4025|+|-|-
5|0.9848723154794247|+|-|-
6|-0.6906040028543641|+|+|-
7|-12.267794608371652|+|+|-
8|0.5009972276138794|+|-|-
9|0.3234648040952034|+|+|-
10|-32.54808766719688|+|?|-
11|-0.3886881470667715|+|?|-
12|0.9262681264542727|+|-|-

For primitive (u,v), controls are N+=(4v³)^2+3(3u³)^2 and N-=49[(28v³)^2+3(3u³)^2]. At every p>=5 hitting either control, (-3/p)=+1, including 7 (and the unit conditions for the norm argument hold away from 7 in negative control). Formula (3) then gives higher-prime correction +1 at all p, regardless of valuations. Important: these are *normalized* corrections, not claims that every raw local root number w_p=+1; reciprocity absorbs the other local terms. In original system w_p=-chi at D hits, with distinct eligible counts. At n2, p4241 is eligible and congruent 2 mod3, so cannot divide either control polynomial at any primitive parameter. This is a concrete example of the difference in prime populations. Original D has irreducible sextic with multiplicative fibers, controls have additive potentially good fibers and j=0. Norm restriction alone is not a transferable identity for original D.

The same orbit can have arbitrary choice of these two fixed global signs, so the original real dynamics and conserved quantity cannot alone determine root numbers independently of the specialized family. The invariant identity we need must involve the actual coefficients/reduction types of our original family. This is not evidence that root-number constancy is impossible on original orbit. No main or PR83 changes.
