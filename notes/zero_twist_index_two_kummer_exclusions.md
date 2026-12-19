# Strengthen the well-rounded index-two window with finite 2- and 3-Kummer exclusions

2026-12-16. Proof given, AI-derived; independent review pending. Continues zero_twist_well_rounded_isogeny_weighted_tail.md at 8433180 and uses its degree-24 field L, its disjointness from Q(zeta8), and its weighted Mertens argument. New exact modular witnesses executed locally, archived in code/verify/pr93_index_two_kummer_exclusions.py. The requested all-prime estimate B(R) is NOT established. Main and PR83 untouched.

## 1. Extra 2-primary exclusion at p=15 mod16

Let J': Y²=X³+4X²-4X, R=(2,4), and hatphi:J'->J the dual 2-isogeny with hatphi(R)=+/-P. At p=15 mod16 choose a primitive sixteenth root of unity zeta in F_(p²). Since Frobenius inverts zeta, zeta+zeta^(-1) lies in Fp; put s=zeta²+zeta^(-2), s²=2. Then 2+s=(zeta+zeta^(-1))², and 2-s is a square too, since their product is 2=s². The three roots of J' are 0,-2+2s,-2-2s. All three differences between X(R)=2 and these roots (2,4-2s,4+2s) are squares. By the usual full rational 2-torsion Kummer criterion, R lies in 2J'(Fp).

Here p=3 mod4, so J has exactly one nonidentity rational 2-torsion point. The image of hatphi has index 2 and contains 2J, which also has index 2; hence these subgroups coincide. Thus P lies in 4J. Since J' has full rational 2-torsion its group order, equal to that of J, is divisible by 4; hence 4 divides I_p. These primes cannot have I_p=2. This excludes an additional class disjoint from the earlier p=1 mod8 exclusion.

The previous note proves L intersect Q(zeta8)=Q. Every nontrivial subfield of Q(zeta16) contains a quadratic subfield, and all its quadratic subfields are in Q(zeta8). Thus L intersect Q(zeta16)=Q. The weighted mean of a_p on p=15 mod16 is exactly 1/16 by prime ideal Chebotarev and partial summation; on p=1 mod8 it remains 1/8.

## 2. Odd-primary exclusion via finite torsor witnesses

For p≠3 of good reduction, if J(Fp)[3] is nontrivial and P belongs to 3J(Fp), then 3 divides I_p: the quotient J(Fp)/3J(Fp) is nontrivial and kills P. In particular I_p cannot equal 2. We use three disjoint congruence classes outside the excluded 2-primary classes:
    p=5 mod24; p=11 mod24; p=23 mod48.
All have p=2 mod3. If a nonidentity 3-torsion point exists, the mod-3 Frobenius has eigenvalues 1,2 by its cyclotomic determinant, so exactly two nonidentity 3-torsion points are rational and [3]Q=P has exactly three rational solutions if it has any.

Let L=Q(t0,sqrt(1-t0),sqrt(1+t0²)) of degree 24 from the previous note. At all but finitely many p its number of degree-one primes is 2a_p. For each of the three congruence classes c modulo d, we have an explicit prime p* and the following points, with t0 simple root and both radical units squares:
    p*     t0      nonzero T of order3      Q with 3Q=P    #J(Fp*)
    797     218     (199,231)                (67,520)        816
    1811    443     (201,728)                (735,1194)     1878
    15527   12996   (7707,9548)              (1049,11600)   15516
All curve equations, scalar multiplications, simple-root conditions, primalities and group orders checked by exact arithmetic. The witnesses are only witnesses of nonempty Frobenius conditions, not examples of actual exceptional accessible hits.

By Hensel and finite etale multiplication by 3 at p*, lift the target radical choices, T and Q into Q_p*. Choose the corresponding algebraic points over Q and put M=L(T,Q) for this congruence class (M may differ between the three classes). It has a degree-one prime over p*. Put C=Q(zeta_d). Frobenius zeta_d->zeta_d^c therefore fixes M intersect C; the corresponding element of Gal(MC/M) exists. This extension is abelian of degree at most phi(d). Prime ideal Chebotarev/Mertens in the FIXED number field M shows that the harmonic weight of its degree-one primes above rational p=c mod d is
    (1/[MC:M]) log log X + constant + o(1).
Prime ideals of higher residue degree contribute a convergent sum, and omitted finitely many primes do not affect the coefficient. For intervals Y<p<=X with Y->infty the constants cancel.

For every such rational p admitting a degree-one M prime, 3 divides I_p. For each degree-one prime of L above p there are at most 2*3=6 degree-one primes of M above it: each is determined by the reduction of the pair of marked points (T,Q), which has at most six possible values, using good reduction, finite etale equations and excluding fixed index/discriminant primes. This also follows from the embedding-count interpretation of fixed points of Frobenius in the separable extension. Thus the degree-one M prime count at p is at most 12 a_p. The weight of the a_p exclusion in each congruence class has liminf Mertens coefficient at least 1/(12 phi(d)). This is a lower bound from a nonempty Frobenius cylinder, not an independence assumption and not an assertion about Wieferich distribution. For the first two classes phi(24)=8 gives 1/96 each; for the third phi(48)=16 gives 1/192.

## 3. Combined weighted bound and half-order window

The total mean coefficient of a_p over all primes is 1/2 by the previous note. The five disjoint exclusions (the two 2-primary classes and the three 3-primary classes) have total coefficient at least 1/8+1/16+2/96+1/192. Therefore uniformly for X>=Y->infty,
    sum_{Y<p<=X,I_p=2} a_p/p
       <= (55/192) log(log X/log Y) + o(1).
For N^delta<=r_p<=N with I_p=2, repeat the previous actual integer count: p/r_p=2+o(1), p in [N^delta/2, 3N], and each prime has at most a_p(N/r_p+1) hit indices. The total +1 error is O(pi(3N))=o(N). Hence the limsup density of indices with any such hit is at most
    (55/96) log(1/delta).
At delta=1/2 this is 0.3971155721958... < .398. The exact rational log2 enclosure in the script certifies the strict comparison. The old coefficient 3/4 gave .51986 at delta=1/2. The new bound covers the entire sqrt(N)<=r_p<=N index-two window (all hits, including exceptional well-rounded lattices). It can even go down to any fixed delta>exp(-.433/(55/96))=.4696433... . With the stronger phase-compatible hybrid threshold .433115744, the bound at delta=1/2 leaves >.036 of the incidence budget for other omitted sectors. This does not prove a bound for those sectors, nor does it improve B(R) to a power saving. There is no use of a general upper bound for the number of Wieferich primes.

## 4. Weaker precise target for B(R), and remaining obstruction

Let B(R) count simultaneous exceptional prime-hit classes in [R,2R] with shortest ordinary relation length >=c sqrt(r) for a fixed c>0. The actual index condition (-n,1) in Lambda gives r<=(N²+1)/c². The bound B(R)=o(sqrt(R)) already suffices (no logarithmic rate required): the r<=N portion above a cutoff tending to infinity is O(N/sqrt(T)) using B(R)=O(sqrt R) and dyadic summation, and N<r<=O_c(N²) contributes o(N) by geometric summation of the uniform little-o bound. This is weaker than the previously proposed sqrt(R)/log^(1+epsilon) bound.

A sufficient alternative on the prime side is to count simultaneous exceptional primes E(X), with the accessible target condition and depth >=2 for both P and A, irrespective of ordinary reduction order. The prior height argument gives log p<<r for each such hit. Consequently E(X)=o(sqrt(log X)) implies B(R)=o(sqrt R), since p<=exp(CR) and there are at most twelve hit classes per prime. This is a conditional reduction, not a known Wieferich-prime theorem. Qualitative equidistribution alone cannot imply it, as the relevant condition is two simultaneous zero digits in a shrinking target. Katz's Wieferich past and future and Voloch's Elliptic Wieferich primes were consulted at the bibliographic/abstract level; neither supplies that quantitative bound.

The three new Kummer exclusions narrow a specific sector of the well-rounded problem but leave generic large-index exceptional classes, the lower-order range, and high-high rare corrections unresolved. Do not count the .398 incidence bound as a density-zero result or a proof of absolute sign infinitude. The original requested B(R) estimate remains open.

Observed local output:
797 218 (199, 231) (67, 520) 816 PASS
1811 443 (201, 728) (735, 1194) 1878 PASS
15527 12996 (7707, 9548) (1049, 11600) 15516 PASS
weighted mean <= 55/192 coefficient 55/96 half-order bound 0.39711557219577215 remaining margin 0.03600017180419745
The third witness discovered by finite C++ scan in p=23 mod48 and replayed in the standalone Python script. Independent human review and full CI not performed.
