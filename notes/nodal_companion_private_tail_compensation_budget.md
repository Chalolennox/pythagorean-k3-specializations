# Reduction-order split on the fourth-sign reversal pairs: exact compensation budget

2026-12-16. Continues 9f96ab8, nodal_companion_combined_variable_gap_transfer.md. Owner requests continuation of private inherited tail research. Executed fresh local NumPy/Pandas replay of the fixed cutoff 999983 on all million indices. No new prime scan or factorization. Main and PR83 unchanged. No unconditional full-tail bound or positive companion infinitude.

## 1. Exact order split and incidence criterion

Use the disjoint variable-gap pairs P_N of the preceding note, with G_n=-1, G_m=+1, both indices odd, gap k, and all reduction orders <=T frozen. After discarding o(N) pairs by the combined envelope, choose R>=T as in that theorem, so the inherited support with r_p>R is private to each endpoint. Write the entire original sign as w=L_T I_{T,R} H_R where I contains T<r_p<=R and H contains r_p>R. The small fixed-prime factors are included in L_T. All products here are full, not prime-cutoff products. Then v_n v_m=-I(n)I(m)H(n)H(m). Let A_N count pairs with I(n)I(m)=+1, B_N count pairs with H(n)H(m)=-1. The number of companion-positive endpoints is at least max(0,A_N-B_N) because each mid-agree pair except high-disagree gives opposite companion signs, and pairs are disjoint. Equality need not hold, since other pairs may also contribute. This is a one-sided sufficient criterion, not a prediction of A_N or B_N.

Each high-disagree pair has an odd number of eligible high-order private primes, in particular at least one. With h_p the number of eligible residues modulo the exact order r_p (<=12 outside the fixed bad set), let E_N be the set of eligible primes of order >R which hit at least one retained endpoint. The disjointness of the pairs implies
 B_N <= sum_(p in E_N) h_p (floor(N/r_p)+1).
The same upper bound holds even if shared support has not yet been discarded, since a shared prime cancels in the pair and counting all hits is an upper bound. A sufficient incidence criterion for positive upper companion density is therefore, along infinitely many prefixes,
 A_N/N - 2 sum_(p in E_N, R<r_p<=N) h_p/r_p - N^(-1) sum_(p in E_N,r_p>N) h_p > epsilon >0.
For r_p>N each residue has at most one occurrence among n<=N, so use the sharper count rather than floor(N/r)+1. In particular under eventual companion negativity the left side has limsup <=0. On any subsequence with A_N>=a N, a>0, this yields a dichotomy: either the reciprocal-order incidence mass sum_(R<r<=N) h_p/r_p is >= a/4-o(1), or the total h_p for r>N is >= aN/2-o(N). The latter requires >=aN/24-o(N) distinct very-high-order eligible primes, each p>N/2 by Hasse, on the matched endpoints. Also B_N<=12(N/R+1)#E_N, so at least (A_N-O(1))/(12(N/R+1)) distinct high-order primes are required under eventual negativity. These are necessary compensation budgets, not estimates of the actual sums. The intermediate agreement itself remains unknown; the variable-gap privacy theorem excludes shared-prime compensation but does not imply independent private parity. Prior section90 small-target and short-relation incidence exclusions may be applied to E_N after removing their o(N) affected pairs; the same bound then concerns the surviving generic orders only. The full middle-order product includes primes above ANY finite prime cutoff; the diagnostic below does not measure it.

## 2. Executed fixed-cutoff diagnostic, separately by reduction order

Rebuilt exact per-index counts in all three inherited components from the 11894 prime-hit rows p<=999983, and asserted equality with every stored component count and original truncated sign. For each of the three disjoint pair sets at gaps120,3360,55440, split prime factors by r>R for R=0,100,1000,10000,100000,1000000. Shared eligible primes were counted directly by residue collisions h+k in the same p hit set, NOT inferred from equality of signs. Here 'private' means no common ELIGIBLE prime of order >R among the included primes; no statement about ineligible raw F support or omitted p.

At R=0 there are respectively 0,6,688 pairs with any shared eligible prime, and total shared-prime incidences 0,6,697. At R=10000 and R=100000 every selected pair is private at all three gaps. At R=100000:
gap, pairs, low-order agreement, high-order disagreement, no high-order eligible hit at either endpoint, total high-order eligible incidences, deterministic agreement lower bound
120,38424,21142,2655,35671,2855,18487
3360,38299,21008,2635,35570,2829,18373
55440,36299,20168,2522,33687,2704,17646.
Full truncated inherited agreement counts 20841,20777,19940 are unchanged from preceding experiment. High-order negative pair frequency ~6.9%, versus low-order agreement ~55%. The deterministic union lower bound A-B is ~48% of pairs, without any independence assumption. The incidence-only bound A minus total high-order eligible incidences gives 18287,18179,17464 respectively. These are exact within the fixed cutoff, not bounds on the real omitted tail. Order R is distinct from prime cutoff X; R=1000000 includes every active prime order in this dataset, as the replay verifies.

For R=100000, the number of included high-order hits in the three components at source and target (summed across endpoints) respectively:
gap120: (1430,783,642);
gap3360: (1399,790,640);
gap55440: (1347,752,605).
All three components contribute to high-order incidence, and the total matches the counts above.

One further unconditional *finite-prefix* obligation for a hypothetical all-negative full companion: a pair with opposite truncated companion signs contains one truncated positive that must be flipped by omitted primes; a both-positive pair requires two endpoints to be flipped. Since the pairs are disjoint, the total numbers of omitted eligible incidences necessary to make every matched endpoint negative are at least 38479,38341,36386 respectively (using prior both-positive counts 8819,8782,8223). Eventual negativity does not imply every endpoint in this finite sample is negative; these are counterfactual finite-prefix budgets only. In the all-prime asymptotic argument such obligations hold after the unknown onset, with O(1) loss in endpoint counts.

## 3. Reproduction and next obstacle

Actually executed code in local container, now archived as code/verify/pr93_private_tail_order_split.py; condensed results notes/data/pr93_private_tail_order_split.csv. Full CSV order_split.csv and component breakdown components.csv supplied in chat. No new full root-number evaluations, no full CI or independent review. All-pair high-order privacy in the finite model is consistent with the combined-envelope theorem, but not an independent proof for arbitrary primes. The remaining analytical task is to bound the reciprocal-order mass and the very-high-order incidences of the actual generic eligible support, jointly with a positive middle-agreement bound. Fixed-cutoff data do not supply these estimates, even when the counted high-order tail appears sparse. Do not extrapolate the ~7% finite high-order disagreement to the all-prime tail.
