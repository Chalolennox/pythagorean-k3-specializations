# Interference-free fine-phase matching, targeted all-prime certificates, and joint positivity

2026-12-16. Continues 3c7cf77 and variable-gap envelope 9f96ab8. User requests continuing the common obstruction. Proof given for zero-incidence phase choices, growing congruence/real matching for joint positivity with arbitrary 13-coarse clocks frozen, and selective all-prime exclusion. No all-prime tail estimate, no infinitude claim. Main and PR83 unchanged.

## 1. Eight zero-interference phase shifts

Fix the user's prime cutoff999983. Excluding631, take the 29 eligible primes of reduction order divisible by169 from the previous exact scan. For source residue h=67 or271 mod338, shift by k=26u mod338, u=0,...,12. The conditional duty of any hit j mod r on target h+26u is gcd(338,r)/r if compatible, zero otherwise. Since all terms nonnegative, a zero sum means NO such prime ever hits ANY index of the target congruence, not merely no hits in the sample.

Executed exact Fraction sums (u: source67 target duty, source271 target duty):
0,1,2,3,5,8,10,11,12: 0,0 each;
4:0,3472/2712295;
6:1/45,0;
7:0,1/45;
9:3472/2712295,0.
Thus eight nonzero shifts have zero other included fine interference at both ends. In particular choose u=2, source67,271 and target119,323 mod338. All other included fine factors are +1 on all four congruence classes. This is stronger than the preceding averaged duty bound. It does not constrain unknown primes beyond the cutoff.

## 2. Growing congruence matching in the positive real sector

Write w=W(E), v=W(V), on odd n v=G w. Let ell denote 631 local sign. For each T>=26 choose K_T=lcm(26, all r<=T with 169 not dividing r). Its 13-adic valuation is exactly1. Choose a positive k_T multiple of K_T with k_T=52 mod338 and ||k_T theta||<1/T, possible by CRT and irrational rotation on a fixed progression. Can choose k_T>2. Choose thresholds N_T increasing and >=exp(k_T), and for N use the largest T with N>=N_T. Then T(N)->infinity arbitrarily slowly, k<=log N, ||k theta||->0. All low-order 13-coarse factors (r<=T,169 not dividing r) freeze exactly. Include fixed factors separately (periods at2,3,23 divide K_T). Every fixed finite 13-coarse product eventually freezes, but do not infer freezing the full infinite product.

For every n<=N-k in the negative ell classes and G_n=+1 with G_(n+k)=+1, match n to n+k. Target ell is +1; source and target congruences are disjoint, matching injective. The number of such pairs is ((1-gamma)/169)N+o(N) by real equidistribution on the two fixed source progressions, uniform interval discrepancy for the moving arc, and k=o(N). Here gamma is archived negative real mass .07685480233..., so pair density .0054623976193... . All the 29 other included fine clocks have sign +1 on both ends, irrespective of order. Freeze the 13-coarse clocks up to T, and divide out ell and these fixed 29 clocks. Let Z denote the full remaining product (no prime ceiling). On every pair,
 w_n w_(n+k)=v_n v_(n+k)=-Z_n Z_(n+k).
Thus agreeing tails give ONE SIMULTANEOUSLY positive specialization (both families at that endpoint) on each agreeing pair. If e_N counts disagreeing tails/N,
 #joint positive/N >= (1-gamma)/169-e_N-o(1).
This is an all-prime matching reformulation of the common fine-phase contrast test, now with growing freezing and combined-support theorem applicable. On omitting o(N) pairs, at order threshold R=(1+k²)loglog N all high-order raw supports are private. Under eventual negativity of either family every sufficiently late pair must have disagreeing tails. This remains possible from the support theorem alone.

The zero-interference property extends to arbitrary fixed additional coarse clocks without any statistical independence. For finite fixed cutoff alone choose T large enough to freeze every included coarse clock; then every pair reverses both signs, giving the displayed positive joint lower density for the TRUNCATED model. No assertion that such enormous gaps fit in the million-index sample.

## 3. Targeted all-prime exclusion beyond the previous order bound

Instead of testing every h in 1..r/2, for 169|r test only h compatible with a source phase, up to sign. These are h mod169 in {67,102}, and h odd if r even. For the target phases119,323 mod338 the analogous residues are {15,50,119,154}. These conditions are necessary and sufficient for a signed h to be congruent to at least one specified class modulo gcd(r,338); using both signs suffices since D only depends on x. Strip the proper-divisor denominators and primorial <=10000 from b_r as before. Exact x-only arithmetic and gcd with the homogeneous sextic test ALL remaining primes of exact r, not just those below a numerical prime ceiling.

Executed separate C++ runs. Source: all18 orders169..3042,126 gcds, all1. Source attempt through3380 timed out after completing3042; no assertion for3211 or3380. Target: all15 orders169..2535,184 gcds, all1. Thus at either end of the u=2 matching no eligible fine prime other than631 of order<=2535 can occur, even above the cutoff; source alone excludes all other fine hits through3042. Small primes<=10000 are covered by archived fixed-cutoff eligible scan; the certificate excludes raw hits for p>10000, not just eligible ones. Source/target tests are genuinely narrower than the earlier all-residue certificate through1014. No factorization of the orbit values, no testing omitted high orders. Review follow-up 2026-12-17: recompiled the actual consolidated repository C++ source (blob e421253087b3a2afe45f6d7701999e5abf6339f8), ran both modes to their stated bounds, and reproduced all 126 and 184 zero-gcd results in 31.09 s and 25.87 s respectively. The raw output and build commands are in notes/data/pr93_review_followup_order_circle_output.txt. These are exact finite computational observations with a reproducible proof procedure, not an independently human-certified result. No claim for larger orders.

## 4. Actual fixed-cutoff matching tests

Executed on the same million rows, no change to cutoff. Search even gaps divisible by lcm(26,1,..,T), not338, and real displacement distance<.015, with k<=500000; the first qualifying gaps for T=6,8 were35880 and185640. Their u are2 and3, both certified zero-interference. Retain source ell=-1, both G=+1 and no other included fine hit at target, disjoint endpoints. Exact results:
T,k,||k theta||,pairs,opposite original signs, both original positive, both negative
6,35880,.006137910669081368,5200,3131,1029,1040
8,185640,.011721244799100748,4366,2602,895,869.
Because G=+1 at both ends, the same counts apply to companion, and opposite signs ensure one joint-positive endpoint. The truncated joint-positive endpoint counts are5189,4392 respectively (opposite plus twice both-positive). Not an all-prime bound, not a full low-order freezing at these practical gaps. In particular T=6,8 are practical diagnostics rather than instances of the asymptotic T>=26 construction; no assertion that 23 divides these two freezing moduli. No full CI or independent review.

This advances the common criterion by removing all finite fine-phase interference at explicitly chosen shifts, isolating the actual infinite-tail compensation and obtaining new all-prime arithmetic exclusions. The unbounded generic private prime population remains the obstacle.
