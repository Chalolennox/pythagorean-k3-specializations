# Sharp logarithmic prime-level cutoff and full marked-semiprime reduction

AI-derived, independent review pending. Continues c69f8b6 and c79489c. New smoothed GRH prime-level estimate without a log-loss, sharpening the lower boundary of the negative cyclic window to X^(1/4)/(log X)^delta for ANY fixed delta>0. This removes the entire mixed logarithmic gap and all repeated-prime residuals with either positive valuation. Also a bounded-small-cofactor positive prime-index endpoint refinement. No general negative or positive tail closure, no finite regular-part limit, no exact-neutral infinitude/finitude. Main and PR83 unchanged. Actual local Python checks of rank-one and rank-two quotient expectations at ell=2,3,5,7,11,13 and 875700 elementary cyclic index switching cases passed. No new reduction-prime scan or Hecke zero computation. Uses earlier open affine image and GRH for the relevant Dedekind zetas; no extra spectral conjecture.

## 1. A smoothed explicit-formula upper bound with one log of the division level

For j=1,2 let N_l^(j) count cyclic index-l quotients of J(F_p)/<P> or J(F_p)/<P,Q-epsilon*T>, over the fixed eligible field L for j=2 (one may use the same L for j=1). At sufficiently large odd l, use the full local affine group from the previous open-image results. The permutation scheme has elements (lambda,z_1,...,z_j), lambda a nonzero row of F_l^2, z_i in F_l. Action is (lambda A^-1,z_i+lambda A^-1 u_i). Normalize its fixed-point count by (l-1)l^j. It is exactly N_l^(j): an invariant nonzero row annihilating the u_i has l^j offsets, and l-1 rows define the same quotient. Its normalized degree is l+1, independently of j. The exact ambient expectation is 1/((l-1)l^j), since GL2 acts transitively on nonzero rows and each independent translation is annihilated with probability 1/l. For the actual open image these formulas hold outside its fixed exceptional prime set, or an upper bound with a fixed factor suffices.

Each orbit field F has absolute degree n<=24(l^2-1)l^j and ramification supported on fixed S and l. Thus log |disc(F)| << n log(2l): the elementary local different bound d<=e-1+e v_p(e) for extensions of Q_p yields v_p(disc F)<=n(1+log_p n); sum over the fixed number of ramified primes. This argument is also valid for nonnormal fields, by the local decomposition. No additional log l is necessary for a single prime division level.

Fix nonnegative smooth phi with compact support in (0,infinity), phi>=1 on [1,2]. Under Dedekind GRH, the full smoothed prime ideal logarithmic-derivative sum in F is
 sum_(mathfrak P,k>=1) log N mathfrak P * phi((N mathfrak P)^k/X)
 <= X phihat(1)+O_phi(sqrt X (log |disc(F)|+n)).
Indeed shift the Mellin contour for -zeta_F'/zeta_F: pole at1, nontrivial zeros at 1/2+i gamma with rapid Mellin decay, their sum of absolute weights <<_phi log |disc(F)|+n by the standard zero-count upper bound on unit ordinate intervals; trivial zeros have nonpositive contribution since phi>=0 (for large X relative to support). The full prime-power count majorizes the degree-one prime counts, without estimating prime powers or higher residue degrees separately. Sum this over orbit fields with their positive normalization. The pole coefficients sum to the Haar expectation, and the weighted absolute degrees sum to [L:Q](l+1). Since p~N_p~X, log p>=log X, obtain for l<X^b with fixed b<1,
 sum_(eligible degree-one p~X) N_l^(j)/N_p
 << 1/(l^(j+1) log X) + (l+1) log(2l)/(sqrt X log X)
 << 1/(l^(j+1) log X) + l/sqrt X.
For j=1 the same bound holds over rational primes without eligibility by using the base Q and the rank-one affine group, which is open by projection. Alternatively use the fixed L degree-one bound when counting eligible pairs. Finite exceptional levels do not enter the rough ranges. This is an upper bound, not an asymptotic at the individual sharp cutoff; no general Artin holomorphy needed.

## 2. Upgrade the prime-semiprime residual lower cutoff

Retain the reduction from 18ffdfd: I=s r, 2|s, s<R=(loglog X)(logloglog X)^(1+eps), w_m<=s, r prime or semiprime with each prime >Z=X^(1/4)/(log X)^D, r<=Y=X^(2/3)(loglog X)^kappa, kappa>1/3. All omitted errors are summable under GRH. Put V=X^(1/4)/(log X)^delta with any fixed delta>0. If V<=Z nothing to prove. Otherwise the event with some l|r in (Z,V] is bounded by R times the sum of section1 with j=1. Chebyshev prime counts/partial summation give sum_(l>Z prime) l^-2 <<1/(Z log Z), sum_(l<=V prime) l<<V^2/log V. Hence weighted mass
 << R/(Z log Z log X)+ R V^2/(sqrt X log V)
 << R/(Z log Z log X)+ R/(log X)^(1+2delta).
Both terms summable over X=2^k for EVERY fixed delta>0. Therefore all retained rough prime factors satisfy l>V, not just l>Z. This uses the sparse prime selector and positivity in the smoothed formula. It does not remove the full polynomial middle window. In particular no claim at delta=0 or above X^1/4.

## 3. Complete mixed and repeated marked-semiprime removal

Choose any fixed 0<delta<1/2, e.g. delta=1/10. All retained factors exceed V. A factor l is called marked if l|d_p or l|p-1 (both allowed). Repeated factor r=l^2 with l marked: either l^3|N (if l|d) or l^2|N and p=1 mod l. On a dyadic l band L0>=V, with l<=sqrt Y=X^(1/3+o(1)), Hasse confines p to an interval of length O(sqrt X) for each possible group order. In the first case the number of possible N is O(X/l^3) if any; modulus-one short-interval Brun–Titchmarsh gives O(sqrt X/log X) primes per N. In the second case O(X/l^2) possible N, and BT in progression 1 mod l gives O(sqrt X/(l log X)) primes per N, since l<=X^(1/3+o(1)). Sum over O(L0/log X) prime levels, yielding O(X^(3/2)/(L0^2 log^2 X)) in either case. Geometrically sum over bands from V, multiply by R/X for negative weight, giving O(R/(log X)^(2-2delta)), summable. Thus every repeated-prime residual with v_l(d)+v_l(p-1)>=1 is removed. The counting bound is unconditional once the cutoff/residual restrictions are imposed.

For distinct l1,l2 both marked, choose an assignment of marks to d or p-1. Mixed assignment l1|d,l2|p-1: as in c69f8b6, count N multiples of l1^2*l2, then p=1 mod l2 in Hasse interval. Since l2<=Y/V=X^(5/12+o(1)), BT applies, yielding O(X^(3/2)/(L1 L2 log^3 X)) in each pair of dyadic factor bands. Summing all bands independently from V (geometric in each coordinate) gives weighted mass O(R/(log X)^(3-2delta)), summable. There is now NO logarithmic product gap.

Both marks d: N divisible by (l1*l2)^2. The same bound O(X^(3/2)/(L1 L2 log^3 X)) follows by counting group-order multiples and modulus-one BT, and is likewise summable. This part no longer needs the previous rough-order Galois sieve beyond the GRH reduction that led to the sharpened cutoff.

Both marks p-1: the previous shifted-trace rough sieve already controls this entire population under GRH. An alternative elementary count for a_p!=2 uses r|a_p-2, hence V^2<r<=C sqrt X. Given pair l1,l2, there are O(X/r) possible N and O(sqrt X/r+1) integers p in its Hasse interval congruent 1 mod r, even when BT with modulus r is unavailable. Sum over O(L1 L2/log^2 X) pairs in a band to get O(X/log^2 X * (sqrt X/(L1 L2)+1)). With each l_i>V and product <=C sqrt X, each factor <=C sqrt X/V, so there are only O((1+loglog X)^2) pairs of bands. The count is O(X (loglog X)^2/(log X)^(2-2delta)). Multiply by R/X; summable for delta<1/2. The fixed trace a_p=2 is controlled by the previous GRH fixed-trace estimate. This alternative does not require the shifted-trace large sieve.

Consequently the distinct semiprime residual MUST have at least one unmarked prime factor (l does not divide d and l does not divide p-1), modulo absolutely summable GRH error. Repeated residual MUST be unmarked. Not claiming that one marked and one unmarked is now controlled; this is a genuine outstanding class. Single-prime residual also has improved lower cutoff but its generic middle range remains.

## 4. The same sharp estimate on part of the positive tail

For j=2, suppose actual accessible q=0 and I=K=s l, s<R, l prime. For l<=B=floor(c log X), I divides m=lcm(1,...,B) eventually: if l<=R then I<R^2<B; otherwise gcd(s,l)=1 and both s,l divide m. So positive discrepancy requires l>B. If l<=Vplus=X^(1/6)/(log X)^delta, bound Delta_+<=I<=R l and N_l^(2)>=1. Section1 gives total positive discrepancy
 << R/(log X) sum_(l>B) l^-2 + R/sqrt X sum_(l<=Vplus) l^2
 << R/(B log B log X)+R/(log X)^(1+3delta).
Summable for any fixed delta>0. This sharpens the near-1/6 endpoint for prime common indices with small cofactor only, not for general indices and not the large positive tail. No additional conjecture beyond GRH and earlier open-image input.

## 5. Audit of multiplication switching

The prior medium-factor theorem suggests multiplying P by a divisor a of d. Exact order is d/gcd(a,d), and I([a]P)=I(P) gcd(a,d). For any large l with gcd(a,l)=1, l|I([a]P) iff l|I(P); indeed the entire l-primary subgroup/quotient is unchanged. At level l, the Kummer vector for [a]P can be taken as a*u, and fixed-point counts of (1-A)x=a*u and (1-A)x=u are identical by scalar change of x. Thus such multiplication creates exactly the SAME Artin character chi_l,P, not independent spectral samples. Also the naive denominator budget for a switched point grows with canonical height hhat([a]P)=a^2 hhat(P); when a|d, the order falls by a, so the height of the tested multiple [d/a]([a]P) is exactly that of [d]P. These observations rule out the simple switching/counting argument, not all uses of the medium divisors. No claim that uniform cyclic count is impossible.

The recent literature search found no theorem providing the needed generic rank-one estimate: Akbary, Ghioca, Murty, Reductions of points on elliptic curves (Math Ann 347), and Cojocaru/Murty-type squarefree-order results are not applied as a generic non-CM rank-one tail estimate. Search results on CM squarefree orders and additional PCC hypotheses do not close this problem. The proof here uses only the explicit formula, prior quotient schemes and classical short-interval BT. Actual arithmetic prime distribution remains the obstacle.

## 6. Verification

Local Python enumerated GL2 and counted fixed nonzero covectors for l=2,3,5,7,11,13, including explicit u checks at l=2,3,5 (12456 (A,u) pairs in total). Rank-one means 1/2,1/6,1/20,1/42,1/110,1/156 and rank-two means 1/4,1/18,1/100,1/294,1/1210,1/2028, all exact. A separate 875700 finite cyclic index checks for gcd(a,l)=1 confirmed the elementary switch identity. No new reduction-prime scan, no numerical Hecke zeros. New bounds await independent review.