# Transfer to the elliptic orbit: conditional CRT component sieve and Fourier variance criterion (2026-12-08)

AI-authored deduction and fresh executed computation, independent review pending. Original nP branch, common-field norm-only translation, no sign assumption. Continues ROOT_PARITY_RATIONAL_CONIC_ALLOCATION_SIEVE and ROOT_PARITY_NORM_TRANSLATION_RECURRENCE_SIEVE. Related exact conditional CRT in ORDER_SIEVE_CENTRAL_TAIL concerns a different central-neighbor sieve; the present component bound handles arbitrary shared residual orders and the actual forbidden-prime masks. No proof of density zero, finitude or infinitude of successful indices.

## 1. Exact upper natural density by CRT components

For each good p=2 mod3 excluding 23, let r_p=ord(P mod p), H_p the forbidden residues (eligible sextic hits) and E_p the corresponding event on n. A true success avoids every E_p. For any finite collection and positive L, condition on n=c mod L and write n=c+Lj. Set g_p=gcd(r_p,L), d_p=r_p/g_p, and H_{p,c} the image of the compatible residues h=c mod g_p under the unique congruence j=(h-c)/g_p*(L/g_p)^(-1) mod d_p. If d_p=1 interpret this as a condition always true or false. The conditional probability e_p(c)=|H_{p,c}|/d_p is exact for uniform j modulo the residual LCM. Pair intersections similarly equal
    e_{pq}(c) = # {(h,k) in H_{p,c} x H_{q,c}: h=k mod gcd(d_p,d_q)} / lcm(d_p,d_q).
In computation equivalently apply CRT to original hit residues h mod r_p, k mod r_q, discard incompatible pairs, and count each compatible unique class z mod m=lcm(r_p,r_q) with conditional weight gcd(m,L)/m when c=z mod gcd(m,L). No independence assumption for such pairs.

Form graph on active clocks, edge if gcd(d_p,d_q)>1. Different connected components use pairwise coprime residual LCMs, hence are independent by CRT conditional on c. Within a component C, let Z_C=sum 1_{E_p}, mu_C=sum e_p, B_C=sum_{p<q}e_{pq}. The union probability is >= max(max e_p, mu_C-B_C, mu_C²/(mu_C+2B_C)), with zero fraction interpreted as zero, by single-event, second-order Bonferroni and Cauchy-Schwarz. Call this lower bound b_C(c). The true finite avoidance density is at most
    (1/L) sum_{c mod L} prod_C (1-b_C(c)).
The full success set has upper natural density bounded by this, since a finite mask sieve is periodic. No inference from a finite prefix count. This works even if one graph component is large, without enumerating its possibly enormous LCM. For a fixed finite collection, choosing L to absorb every common prime power gives exact independent singletons; the large L cost motivates the component bound.

## 2. Fresh scan and conservative rounding certificate

Actually compiled and executed C++ in container: g++ -O3 -std=c++17 norm_translation_clock_scan.cpp -o clocks; ./clocks 100000 > clocks.txt. Enumerates every good p<=100000 with p=2 mod3, finds all eligible roots using exact residue arithmetic, walks nP from P through -P to O, records all hits and exact order; no full sextic factorizations. P=(1,1), slope at P=1/2; other additions use (y-1)/(x-1); Hasse safety limit. First row p83 r39 H={12,16,23,27}; total 371 active clocks, independently reproduces prior 197 at <=50000. The Python conditional CRT script was executed on this output. To certify the upper bound without floating uncertainty, use scale S=10^12, round every conditional single probability down for lower mu and up for upper mu, every intersection up, take maximum of the rounded lower Bonferroni, Cauchy-Schwarz and single-event bounds, and round component survival products up after each multiplication. All array entries are bounded by S*371², far below signed 64-bit capacity; products for the rational Cauchy-Schwarz and survival calculation use Python arbitrary integers. Thus the final integer numerator over L*S is a rigorous upper bound.

B | clocks | L=1 upper | L=60 upper | L=2520 upper (decimal display)
1000 | 3 | .855948399433 | .855948399427 | .855948399427
5000 | 21 | .820485982867 | .820254573636 | .820208929384
10000 | 38 | .811990832459 | .811860094732 | .811764459530
50000 | 197 | .770468076910 | .770097870598 | .769862102521
100000 | 371 | .760065144050 | .759694503080 | .759415764607
At final L=2520 there are 119 components, largest 240; exact conservative bound =1913727726808756/2520000000000000. In particular upper natural density <0.759416. This is a finite-prime certified bound for the true infinite set of successes, NOT evidence of a lower bound. No asymptotic claim as B increases.

Actual exact Fraction pair-moment replay (separate command in container; consolidated script includes same loop):
B | mu=sum |H_p|/r_p | variance V | sum positive covariances | sum negative covariances | V/mu
1000 | .148112756808409 | .134297680549161 | 0 | -.001128098954186 | .906725952869010
5000 | .190990474063556 | .177591968153744 | .002135716748793 | -.002993545539532 | .929847255600019
10000 | .202426859891299 | .190459122736614 | .003410854221650 | -.003548973059022 | .940878709667726
50000 | .256704469892407 | .245707631547267 | .007082300412600 | -.006704359392344 | .957161484762032
100000 | .270816141654924 | .259903899121409 | .008001029519912 | -.007579918082600 | .959706085217699
The moments are for uniform index in the complete finite CRT period, not sampled indices. At 100000 pair intersection sum .03121457002367239 vs independent .03079345858636. Small net covariance in this finite range cannot establish its asymptotic size, and mean is much less than 1.

## 3. Precise analytic target from the dual large sieve

For finite clocks with r_p<=R, in a residue class c mod L, define
    mu_c=sum_p |H_{p,c}|/d_p,
    V_c=mu_c+2 sum_{p<q} e_{pq}(c)-mu_c².
The centered periodic function f_c(j)=sum_p 1_{H_{p,c}}(j mod d_p)-mu_c has exact Fourier expansion at distinct nonzero reduced fractions a/e mod1 with e<=R:
    F_c(a/e)=sum_{p:e|d_p} (1/d_p) sum_{h in H_{p,c}} exp(-2 pi i a h/e).
Parseval on the full common period gives sum |F_c(a/e)|²=V_c. All frequencies have circular separation >=1/R². The ordinary dual additive large sieve gives for any interval of X integers j
    sum |f_c(j)|² <= (X-1+R²) V_c
(or an absolute constant times this expression, sufficient). Every true success has f_c=-mu_c. Thus for N indices and X_c count in each residue class,
    S(N) <= sum_c min(X_c, (X_c+O(R²))*V_c/mu_c²)
with convention X_c when mu_c=0. This is an unconditional inequality for actual finite masks; it retains exact shared-order Fourier collisions, unlike the independent-prime product of the rational-conic sieve. For qualitative upper density one can use periodic averaging directly, S upper density <= V/mu² for L=1 or the conditional average. For a quantitative rate choose R<=sqrt(N) (L=1), or R²<=N/L for fixed L. In particular if mu(R) grows at least c log log R and V(R)=O(mu(R)) for the actual active forbidden clocks, then S(N)<<N/log log N. These hypotheses are NOT proved by the rational-conic Chebotarev harmonic coefficient 1/4, which counts candidate roots before accessibility and has different denominator p. Nor does this conditional second-moment rate reach N/(log N)^(1/4); higher moments or an alternative sieve would be required.

For L=1 the exact pair contribution to V is twice
    [gcd(r_p,r_q)*C_{pq}-|H_p||H_q|]/(r_p r_q),
where C_{pq} counts pairs of hit residues agreeing modulo gcd(r_p,r_q). Only common order factors contribute. This identifies a concrete two-prime correlation target, in addition to the still-unproved divergent accessible mass. Existing all-level sign-flip certificate fixes finite division data and does not give these actual accessible-order estimates. Conditional moments after freezing small order factors may be more suitable than absolute covariance. Even proving V=o(mu²) when mu diverges suffices for density zero. A zero-density set could still be infinite.

Literature checked in this turn: publisher HTML/snippets for Bhakta--Loughran--Rydin Myerson--Nakahara, The elliptic sieve and Brauer groups, doi:10.1112/plms.12520, and abstracts for Verzobio, Primitive divisors of sequences associated to elliptic curves, arXiv:1906.00632. Neither supplies the required estimates for our nonrational sextic target; no theorem from them applied. No new proof of global density zero or root-number variation. Main and PR83 unchanged.

Reproduction: code/verify/norm_translation_clock_scan.cpp and code/verify/norm_translation_conditional_crt.py. The C++ and conditional routine were executed in the container. The Fraction moment loop was run separately and is appended in the archived Python script; no claim of running the entire combined file as a single invocation.
