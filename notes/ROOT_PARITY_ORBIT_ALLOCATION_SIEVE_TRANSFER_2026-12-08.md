# Actual orbit allocation: square-coordinate mass and exact CRT density bound (2026-12-08)

AI-authored, independent review pending. Continues ROOT_PARITY_RATIONAL_CONIC_ALLOCATION_SIEVE and ROOT_PARITY_NORM_TRANSLATION_RECURRENCE_SIEVE. Original nP branch. New unconditional numerical upper natural-density bounds for norm-only success, and fixed-field normalization of candidate harmonic mass; no asymptotic density-zero, finitude or infinitude assertion on orbit.

## 1. One more square-coordinate condition

The rational conic has t=2rho/(1-rho²), h=(1+rho²)/(1-rho²), P(rho,1)=0 at a candidate hit. Its degree-12 root field K and independence of -3,d=rho(1-rho²) were previously established. Add z=1-t. The actual orbit requires z to be square (and h²=1+t²). Fresh executed C++ scan over good primes p<=100000 produced all eight sign combinations for (-3,2t,z) at simple sextic roots with 1+t² square, hence degree-one places of K. Here 2t/d=4/(1-rho²)², so use 2t instead of d. Codes bit4 for -3 nonsquare, bit2 for 2t nonsquare, bit1 for z nonsquare:
 code | p | t | z
 0 | 229 | 52 | 178
 1 | 19 | 2 | 18
 2 | 307 | 39 | 269
 3 | 19 | 17 | 3
 4 | 113 | 88 | 26
 5 | 83 | 32 | 52
 6 | 83 | 33 | 51
 7 | 149 | 129 | 21
All radicands units at good hits; each t has two finite rho roots from the conic. Prior discriminant verification ensures these roots are simple. Thus three independent squareclasses, extension degree 8 over K. Define T_p as number of signed candidate points of J with 1+t² and z both square and both norm characters -1. It equals number of conic roots with code 6: two conic roots and two signed J points for each t. Chebotarev by degree-one primes of K as in previous note gives sum_{p<=B} T_p/p=(1/8)log log B+O(1). This is an exact fixed-field candidate harmonic coefficient, not an orbit accessibility theorem.

The image of the rational 2-isogeny dual descent map on J(F_p) has index two (finite-field isogenous curves have equal point counts and the isogeny kernel has two rational points). On nonzero affine x the descent kernel is x square; P belongs to it. Thus I_p=#J(F_p)/r_p is even. Let h_p=|H_p|<=T_p be actual accessible forbidden hit classes. If I_p=2, h_p=T_p. In general the exact mass correction is
  mu(B)=sum h_p/r_p
       =2 sum T_p/#J(F_p)+sum (I_p h_p-2T_p)/#J(F_p).
The first term is (1/4)log log B+O(1) by Hasse and bounded T_p. The second may be positive or negative. If accessibility were full and I_p=2, this restores the rational-conic sieve dimension 1/4. No control of this correction as B->infinity is proved; positive harmonic mass of candidate points alone is insufficient.

## 2. Exact finite replay

Extended existing /mnt/data/norm_translation_avoidance.cpp to print clocks, compiled C++17 -O3, executed B=100000,N=1000000. Results 371 active primes, 758411/999999 finite-window survivors, mu=.270816141654924. Earlier cutoffs reproduced. Independent candidate scan, C++17 -O3, enumerated all t and square-coordinate candidates, walked P to O and counted #J by character sum. Its emitted 371 clocks matched first scan line-for-line (diff empty). Counts:
 conic forbidden roots 2502, sum roots/p .252426455897475;
 square-z potential points 1248 on 589 primes, sum T_p/p .143314932267994;
 accessible points 780, sum h_p/p .112769028600925, sum h_p/r_p .270816141654924;
 283 of 589 potential primes have index 2, all reached; their actual clock mass .211333043640510;
 364 of 371 active primes reach all their potential points, 7 partially; 218 of 589 potential primes reach none.
Index parity checked for every candidate prime and h_p=T_p checked at index2 primes. Counts are cutoff observations, not asymptotic probabilities.

## 3. Exact all-index density upper bound

Let E_p be the union of residue classes H_p modulo r_p, measured with normalized periodic density. For p,q, intersections are counted by generalized CRT: number of pairs a in H_p,b in H_q with a=b mod gcd(r_p,r_q), divided by lcm(r_p,r_q). No independence assumption. Use seed primes 83,149,197 with respective orders 39,84,92, seed period M=25116, hit lists (12,16,23,27),(16,68),(33,59). Let S_m be seed survivors restricted to n=0 mod m, m in {1,2,3,6,12}, with probability normalized on that progression. For a cylinder n=a mod r, its mass intersecting S_m is
 m*g/(r*M) * #{c mod M: c=0 mod m, c avoids seed, c=a mod g}, g=gcd(r,M).
CRT merges each pair of remaining hits into a cylinder or empty set. Consequently Bonferroni gives upper bound mass(S_m)-sum mass(S_m intersect E_p)+sum_{p<q} mass(S_m intersect E_p intersect E_q), summing all remaining 368 clocks. Actual exact Python Fraction computation on both matching clock outputs, rounding UP to eight decimal places:
 m | seed mass | first | second | upper (rounded up)
 1 | .8559483994266603 | .10376782233970568 | .006441380964954258 | .75862196
 2 | .8534798534798534 | .10722461343136823 | .006635618969891516 | .75289086
 3 | .8277591973244147 | .09286593182428435 | .005590920411682585 | .74048419
 6 | .8461538461538461 | .1098197933254954 | .007169584378568307 | .74350364
 12 | .8461538461538461 | .08296604907465444 | .003933653557185109 | .76712146
The finite sieve is periodic, so each bound is a genuine upper natural density for full successful indices relative to that progression. It does not assert that the finite periodic set is exhausted by the first million indices. All-index density upper bound .75862196 unconditionally relative to local law. No new full sextic factorizations.

## 4. A precise second-moment transfer criterion

For all-index periodic measure write w_p=h_p/r_p, mu=sum w_p, Z_B=sum 1_{E_p}, and C_B=sum_{p<q}(density(E_p intersect E_q)-w_p w_q). The exact variance is mu-sum w_p²+2C_B. Hence survivor density delta_B<=Var(Z_B)/mu² (or the sharper one-sided variance bound Var/(Var+mu²)). If mu diverges and C_B=o(mu²), delta_B->0, proving zero upper natural density for complete translations. It suffices to bound only the positive excess: C_B<=o(mu²). No full independence required. At B=100000 exact Fraction calculation yields mu=.270816141654924, C_B=.00042111143731239143, variance=.2599038991214089. This small observed excess cannot be extrapolated.

For a finite interval 1<=n<=N, each single cylinder count differs from N times periodic mass by at most 1. Each pair intersection has at most 144 cylinders. Thus first and second raw moment errors after normalization are O(k/N), O(k²/N), respectively, for k active clocks. If B<=N^(1/2-epsilon), then k<=B and errors vanish; variance error also vanishes since mu<=k. Conditional variant on fixed arithmetic progression is obtained by dividing each r_p by gcd(r_p,m) and retaining compatible hits, then using the same formulas. If the actual accessible mass is >=c log log B and C_B=O(mu), this gives O(N/log log N) upper bound, not the rational-base log-power rate. The two required asymptotic estimates remain open here; the fixed-field candidate coefficient alone proves neither. A stronger log-power transfer would need higher-order control or a sieve on the order-side. No external uniform Chebotarev or GRH estimate asserted.

## 5. Reproduction

code/verify/orbit_allocation_scan.cpp reproduces the independent candidate scan with clock output and count assertions (formatting/comments and assertions added to executed source). code/verify/orbit_allocation_density.py reproduces exact Fraction calculations with command-line path; run with emitted scan file. The [archived scan](data/pr92_orbit_allocation_scan.txt) and [density replay](data/pr92_orbit_allocation_density.txt) reproduce all five upper bounds. The 371 clock rows, after removing the clock prefix, match the [independent scan](data/pr92_norm_translation_clock_scan.txt) byte for byte. No main or PR83 changes.
