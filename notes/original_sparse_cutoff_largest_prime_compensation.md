# Original-branch sparse cutoff and largest-two-prime compensation budget

2026-12-17. Proof given, AI-derived, independent review pending. Checked PR93 head 9091c1f7c3458bb749b3f08be2e0126e8371fa64, nodal_companion_inherited_norm_triple.md, nodal_companion_very_high_order_mass_audit.md, zero_twist_growing_exceptional_baseline_absorption.md and folded_protected_smooth_pair_guard.md. User proposes eventual negative original sign as hypothesis, exact small cutoff percentage, then largest-prime exclusions. This note treats the ABSOLUTE original branch sign, not the split-versus-ordinary relative product. Uses the established canonical nP root formula W=(-1)^#eligible with p>=5,p!=23 (fixed small places included in that formula); eligibility for t modulo p is D(t)=0 and chi_p(2t(1-t^2))=+1, counted ONCE per eligible prime, not weighted multiplicity. No eventual-negativity contradiction or Problem H conclusion. Main and PR83 untouched.

## 1. An exact sparse cutoff on a fixed original-branch progression

Execute full finite orbit enumeration at every prime 5<=p<=3541, p!=23. Store exact order and all eligible residue classes. For the active primes p<1483 take M=lcm(2, all their orders)=65079936171330232152. On C={n=23+Mk:k>=0}, every active prime p<1483 is frozen and the only negative factor is p=83. Thus W_1482=-1 on C. The next active prime p=1483 has order761 and hits n=50,711 mod761; gcd(M,761)=1. In k-coordinates its two classes are 215,377 mod761. Thus W_1483=+1 on exactly a fraction delta=2/761=.00262812089356 of C. This is an independently constructed progression for the original branch, not an identification with any earlier cutoff/recurrence or a claim of this fraction on the full odd orbit.

Assume W(n)=-1 for all n>=n0. Let H_Y(n) count distinct eligible primes p>Y, and let P1(n)>=P2(n) be the two largest distinct eligible primes, using 1 for a missing factor. Exact pointwise identity:
    H_Y(n) mod2 = 1_(W_Y(n)=+1) (n>=n0).
In particular H_1483 is odd on exactly the seed classes of C and even outside them. An actual largest-prime restriction follows:
    {P1>1483>=P2} subset {k=215 or377 mod761}
apart from finitely many indices. Its upper conditional density is at most delta. More generally for every fixed cutoff Y, singleton omitted support is contained in the positive truncated set, even if the total support of omitted primes is very large. On the complement of the seed at Y=1483, a nonempty omitted tail requires at least two distinct eligible primes greater than 1483. This uses eventual negativity, not a random-parity assumption.

## 2. Exact later shell imposes a large compensating population

The only nonempty additional hit classes on C through 3541, in k-coordinates (p,period,residues), are:
1483,761,215 377
1747,899,45 798
2131,1031,157 761
2179,1075,876 1026
2293,97,45
2551,625,464 488
2851,1451,961 990
3539,1787,193 227 1730 1764
3541,5,1.
All other primes through 3541 contribute identically +1 on C except for the frozen p83. These are exact distinct-prime hit classes, not approximations by first valuation. The prime 3541 has original order1780, gcd(M,1780)=356. Its duty 1/5 is independent of the seed by CRT (periods 5 and761 coprime).

Outside the seed and with p3541 active, conditional fraction 759/3805=.199474375821, eventual negativity forces at least TWO eligible primes >1483. A sharper calculation uses the entire shell: the fraction outside the seed with any prime in (1483,3541] is
   B=24056305669207785963/110878343830989813125=.21696126437346908.
On this whole fraction the second-largest eligible prime is >1483, under the hypothesis.

In particular restrict to the protected class D where p3541 hits, seed absent, and no other shell hit in (1483,3541). The exact fraction on C is
    d=37010091502107595872/190710751389302478575=.19406400128201476.
On D the only eligible primes <=3541 are 83 and3541, so W_3541=+1. Under eventual negativity, EVERY sufficiently late n in D must have an odd number of eligible primes >3541; in particular P1>3541 and P2>=3541. This is an actual largest-prime witness obligation on a specified positive-density set. Counting all positive truncated classes instead of just D gives
    delta_3541=40723810370333219152/190710751389302478575=.2135370453614475.
The omitted tail after 3541 must have exactly this conditional negative density, and exactly this periodic negative set except finitely many indices. Outside the 1483 seed, the fraction with positive W_3541 is .2114661475179997. All counts computed by CRT: the periods in distinct connected components of the gcd graph are coprime, with only the component {3541,2551,2179} non-singleton. Enumerate within components, combine exact rational parity/flag distributions. No statistical sampling.

The original sparse fraction is NOT conserved when the cutoff changes. For each cutoff the full tail is required to compensate the corresponding actual finite sign. Knowing the exact small odd-tail density at 1483 is not an upper bound on the support or incidence of primes >1483.

## 3. Apply actual-index exclusions to the largest-prime witness

For n<=N in D beyond n0 take the largest eligible prime p=P1. It lies in the genuine accessible sextic support, so outside fixed bad primes its hit residue is one of at most12 classes modulo r_p. If p<=X=N sqrt(log N) and r_p>R=N/(log N)^(1/4), the total number of affected indices in the ENTIRE prefix is
    <=12 pi(X)(N/R+1)=O(N/(log N)^(1/4))=o(N).
Since C has fixed positive density 1/M (albeit tiny), its conditional loss is o(1). Thus on lower conditional fraction at least d of C under eventual negativity, the largest eligible prime >3541 must satisfy
    p>N sqrt(log N) OR r_p<=N/(log N)^(1/4).
For the very-high-order sector r_p>N one can similarly replace the prime bound by N log N/L(N), L->infty slowly, via at most12 hits per prime. These are inherited incidence estimates applied to the largest-prime witness, not an upper bound on total tail discrepancy. On D, because p83 and p3541 already divide F, P1<=|F|/(83*3541); log|F|=O(n^2), so this height cap does not contradict the remaining enormous-prime range. The ordinary smooth-index guard cannot be applied to eligible split roots, whose hit classes are not divisibility of n,n+-1. Nor does absence of shared support across fixed gaps force equal parity at the endpoints.

There is an additional unconditional finite-exclusion escape test under the hypothesis, independent of C: for arbitrary fixed bounds Y,R,B, the eligible primes of size<=Y or base order<=R or possessing an accessible target of order<=B form a finite set. For base order use division denominators; for target order use the previously archived fixed nontorsion targets (their finitely many denominator ideals of [m]A, m<=B). Include finite exceptional primes as needed; no new target independence claim. Let L be a multiple of 2 and all their reduction orders. On n=1 modL none hits since F_1=-1. Under eventual negativity each sufficiently late such index requires an eligible prime outside all three bounds. This forces escape of some prime simultaneously in size, base order and target order, for arbitrarily large fixed bounds. It does NOT force escape of the largest prime in target order, nor a contradiction: there is no uniform upper bound on these quantities across n.

## 4. Precise contradiction criterion and limitation

On C, it would suffice to prove that the lower (or upper) conditional density of exactly one eligible prime above 1483 exceeds delta=2/761; or prove infinitely many such singleton indices outside the two seed classes directly. This is a largest-versus-second-largest criterion, avoiding the need for general parity equidistribution. Equally, any upper bound on the density of largest eligible primes >3541 below d would contradict eventual negativity by D. The exact shell counts prove that under the hypothesis a substantial second-largest-prime population is mandatory, but no available height, prime-count, Kummer or support bound shows its absence. In particular even tails can contain arbitrarily many primes, and there is no result here estimating eligible almost-prime values of the thin elliptic sequence. Cannot deduce contradiction by treating a largest prime above the cutoff as the only omitted prime or by assuming all low-order primes are below a fixed small size cutoff.

Executed local Python/SymPy exhaustive scan and exact Fraction CRT computation, archived code/verify/pr93_sparse_cutoff_largest_prime_budget.py, commit 88c4b17ff158e27c1148ed4732e633ef185d8d78. The original execution printed the exact fractions; added regression assertions are straightforward comparisons to those outputs. No new large integer factorization, independent review or full CI. No proof of positive-root-number infinitude.