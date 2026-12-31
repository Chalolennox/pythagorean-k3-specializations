# Joint shifted-order collision bounds and the generic two-prime obstruction

2026-12-17. AI-derived proof, independent review pending. Refreshed PR93 head 607828f840c1c31ac2e4f504bb5c732ae19b30a6. Continues original_shifted_target_residual_order_exclusion.md and original_sparse_cutoff_refined_order_exclusion.md. Uses their fixed shifted-target canonical-height estimate as an input. This concerns the absolute original nP branch and its eligible discriminant primes. No full root-number or Problem H conclusion. Main and PR83 untouched.

## 1. Exact simultaneous order and compatibility law

For fixed anchor a, progression n=a+Lk and any two distinct eligible primes with accessible target hits, write s_i=r_i/gcd(r_i,L), d_i=s_i/gcd(s_i,k). Let S=lcm(s_1,s_2), D=lcm(d_1,d_2), G=gcd(s_1,s_2). Prime-wise comparison of valuations gives the identities
    D=S/gcd(S,k),
    gcd(d_1,d_2)=G/gcd(G,k),
    lcm(s_1/d_1,s_2/d_2)=S/D=gcd(S,k),
    gcd(s_1/d_1,s_2/d_2)*gcd(d_1,d_2)=G.
Thus S/D divides k and S<=KD for 1<=k<=K. More generally the lcm formula holds for any finite number of simultaneous primes. This does not force S small if D is comparable to S. If the individual k-hit residues are b_i mod s_i, simultaneous occurrence is possible iff b_1=b_2 mod G, and then exactly one residue mod S contributes at most K/S+1 hits. This is exact CRT, not independence. In particular if S>K and S/D>K the pair is impossible; if S/D<=K the pair can still hit once. The latter cannot be dropped in an actual-integer upper bound.

## 2. A uniform joint critical-sector deletion

Fix beta,gamma>=0 with 2 beta+gamma<1. Consider pairs of distinct eligible prime-hit classes on the same progression with
    min(d_1,d_2)>=B>=5, max(d_1,d_2)<=2 min(d_1,d_2),
    s_i>=d_i^3/(log(2d_i))^beta for i=1,2,
    gcd(s_1,s_2)<=(log(2 min(d_1,d_2)))^gamma.
Restrict also to pairs with either S<=K or max(d_1,d_2)<=K^(1/6). Then the number of indices k<=K affected by ANY such pair is
    O_a,beta,gamma( K/(log(2B))^(1-2 beta-gamma) + K/(log(2K))^2 ).
The bound is uniform in L, and does not require a prime cutoff. In particular it is o(K) when B,K->infinity. If desired the comparability factor 2 may be replaced by any fixed constant, with changed implied constant.

Proof: partition by dyadic minimum shifted order T<=min(d_i)<2T, so both d_i<=4T. The fixed-target height bound gives total log-prime-hit mass O_a(T^3) for all d in [T,4T]. In the displayed sector p>r/2>=s/2 implies log p>>log(2T). Hence there are O_a,beta(T^3/log(2T)) candidate prime-target-place hit classes in this block, irrespective of L. Each compatible pair has
    S=s_1 s_2/G >> T^6/(log(2T))^(2 beta+gamma).
For S<=K, the +1 in the CRT count is at most K/S. The union bound over all pairs is therefore
    O(K/(log(2T))^(2-2 beta-gamma)).
The dyadic sum converges in the tail since 2-2 beta-gamma>1, and is O(K/(log(2B))^(1-2 beta-gamma)). For S>K retain only max(d_i)<=K^(1/6); each pair hits at most once and the dyadic sum of pair counts O(T^6/log(2T)^2) is O(K/log(2K)^2) (geometric summation, or split at T=K^(1/12)). This proves the claim. It counts all eligible support incidences of this type, irrespective of valuation or sign. No assumption about independence between distinct primes or between dyadic blocks is made.

For beta=gamma=0, the critical sector is comparable d_i, coprime residual periods, both s_i>=d_i^3. The separate one-prime height/period bound in a dyadic block gives O(K/log T), which is not summable over all dyadic scales. The joint bound gains a second logarithm. Thus this is a new two-prime deletion beyond the earlier single-prime s>=d^4 estimate, not a proof that either single-prime bound is sharp. It does not cover the sector with both S>K and max(d_i)>K^(1/6), or with large common divisor, noncomparable shifted orders, or s_i much smaller than d_i^3. In particular it does not address s_i=d_i.

## 3. Exact replay of actual joint witnesses

Reused the corrected finite eligible scan through 2m (9674 active primes, 22558 hit classes), no new prime enumeration. Executed exact CRT conversion and all joint order identities on the first K=200000 positive progression indices at each anchor. A row is a distinct unordered pair incidence at an actual k, not the number of distinct indices carrying pairs or an asymptotic density.

At a=1,L=484224 (small shifted-order sector <=4 already excluded), the scan gives 9569 hit classes from 5346 primes, 96135 hit incidences on 76724 indices and 22510 unordered simultaneous distinct-prime incidences. Of these 18782 have both s_i=d_i, 20964 have coprime residual periods, 22101 have both s_i<d_i^2, 2758 have comparable shifted orders within factor2, and none have both s_i>=d_i^3. There are only two critical single-prime hit classes in the cutoff: (p,s,b,d)=(21611,10765,6459,5),(201119,12563,3695,17). Their first common positive k is 3182134, joint residual period 135240695 and joint shifted order 85, so no joint hit in this prefix. All 22510 pairs passed the exact four identities.

At a=23 use the fully frozen modulus Lstar=761*lcm(M,{r/761^v_761(r): eligible primes<=1m},{r/761^v_761(r):r<=10000}) from original_sparse_cutoff_refined_order_exclusion.md, bit length34891. Restrict to the shell (1m,2m]. The actual shell has 1177 hit classes from 682 primes, 1405 hit incidences on 1398 indices and exactly seven unordered simultaneous distinct-prime incidences (seven indices). All seven have both d_i=s_i and coprime residual periods; none has even one s>=d^3. The shifted order of any included class is >=10357. This finite sample is a diagnostic of the shell, not a full-tail density estimate and not a test of eventual negativity at these indices.

In particular the generic sector really occurs even with the previous all-prime frozen-order exclusion. On C*=23+Lstar*k, the two primes
    p=1037831, r=518862, h=319031, s=d=86477;
    q=1162907, r=582137, h=1271,   s=d=582137
hit simultaneously at k=9296 modulo S=50341461349 (for these specific hit classes). Here gcd(s_1,s_2)=1, D=S, S/D=1. Independently verified primality by trial division through integer square root, exact reduction orders by scalar multiplication and prime divisors, and eligibility by the sextic and Euler character at t=239004 and t=201742 respectively. These are distinct eligible primes exceeding1m, both r>10000, neither r divides Lstar, both d large and s<d^4. CRT gives infinitely many simultaneous occurrences of the specified pair, of conditional density 1/50341461349. They are not asserted to be the two largest prime factors or the only omitted factors; other hits may occur. This disproves a universal impossibility of two eligible primes under just the fixed restrictions. It does not disprove a sufficiently small upper density of unrestricted compensating pairs. In particular no contradiction with eventual negativity follows from these two factors alone, nor does this example survive arbitrarily enlarged moving frozen moduli.

## 4. Scope and remaining obstacle

The joint critical-sector deletion can be applied to both witnesses in the previous necessary compensation budget, at o(K) relative cost for a growing B and K. It supplies no upper bound for pairs with s_i=d_i, whose common-index divisibility condition is vacuous (S/D=1). A new bound on that generic sector, or a sign-sensitive restriction which is not a consequence of individual order and height conditions, is indispensable. The exact small seed percentage cannot itself bound the frequency of such even pairs. Finite cutoff pairs may still be compensated by further eligible primes outside the cutoff. No closure claimed.

Executed the exact local Python/CSV replays on both progressions, CRT and all joint identities, and independent small-prime trial-division and finite-field order/eligibility tests of the example pair. Archived consolidated replay code/verify/pr93_joint_shifted_order_pairs.py, commit 1997fb5434da72f48d7fe1b3db79880f96a60a5e; local equivalent portions were executed, not a separate post-commit combined run. No new large factorization, independent review or full CI.