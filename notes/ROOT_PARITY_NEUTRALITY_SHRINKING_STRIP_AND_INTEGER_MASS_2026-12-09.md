# Shrinking strips and integer-mass neutrality interpolants

AI-authored; independent review pending. Continues 9185e13 and 5397d0d. Strong neutrality (empty eligible support); all-one interpretation is conditional on the earlier convention that the three positive norm factors cover that support. No new exact neutral index or proof of infinitude. Main and PR83 unchanged.

## 1. Shrinking-strip lower count for the original weighted function

Let Z be the original weighted entire function, a_n=Z(n)=sum eligible p^-2, and N(X,delta) count zeros with multiplicity in 1/2<=Re z<=X+1/2, |Im z|<delta (integer X). Let M_B=lcm(d_p: p<=B and R_p nonempty). At n=9+j M_B, n positive, all p<=B terms vanish since 9 is known neutral. Hence a_n<=sum_{p>B}p^-2=O(1/(B log B)), by Chebyshev's prime counting bound and partial summation. By uniform local theorem of 5397d0d, for B sufficiently large each such n has a pair (real double or simple conjugate) in a disk of radius O((B log B)^-1/2), with uniform constant, and disks are disjoint. Hasse gives d_p<=p+1+2sqrt(p), so M_B divides lcm(1,...,ceil(B+1+2sqrt B)). The classical Chebyshev estimate log lcm(1,...,m)=O(m) yields log M_B=O(B). For each fixed 0<eps<1, choose B=c_eps log X with c_eps sufficiently small that M_B<=X^eps for large X. Counting the above progression up to X gives
 N(X,C_eps/sqrt(log X log log X)) >>_eps X^(1-eps).
This is unconditional (given the established local theorem and neutral seed), genuinely shrinking strip, but far wider than exp(-C X^2) needed to isolate exact zeros of weighted Z. Does not prove infinitely many neutral indices.

Actual Python math.lcm computations on previous /tmp/neutral_active_100k.json (642 active primes from prior exact BSGS, not regenerated this turn) give:
B=83: M=39, log10 M=1.5910646070;
149:1092,3.0382226384;
197:25116,4.3999504744;
307:4093908,6.6121380788;
1000: 13 digits, log10 M=12.7571787078;
10000:125 digits,124.8013366584;
100000:1090 digits,1089.2639517998.
These illustrate growth of exact period, not a proof of a lower bound for M_B.

## 2. Unweighted count and polynomial separation

Let c_n be number of distinct eligible primes at n, so c_n=0 iff a_n=0. Use c_0=0, c_-n=c_n. At nonzero n, c_n<=omega(F_n), and log |F_n|=O(n²) by elliptic canonical height comparison. Product of k distinct primes >=(k+1)! gives c_n=O((1+n²)/log(2+|n|)). This argument requires no knowledge of factorization or orders.

Define G(z)=sum_{m in Z} c_m sinc(pi(z-m))^4, where sinc(w)=sin(w)/w with removable value. Normal convergence on compacts follows from c_m=O(m²) and fourth power decay; entire, real nonnegative on real axis, even. Bound on horizontal strips and for large z from sum (1+m²)/|z-m|^4 after separating nearest integer gives exponential type <=4*pi with polynomial growth factors. At integer G(n)=c_n. At noninteger real x every active summand strictly positive. At neutral n, factor
 G(n+w)=sinc(pi w)^4 [c_n+w^4 B_n(w)], B_n(w)=sum_{m!=n}c_m/(n+w-m)^4.
B_n(0)>0, so real zeros exactly neutral integers, multiplicity four.

For nonreal zero, sum c_m/(z-m)^4=0, and each term has positive real part if |Re z-m|>cot(pi/8)|Im z| (argument modulo pi of z-m is less than pi/8). If all active distances >= this bound, all real parts nonnegative and some strictly positive because infinitely many active m (p83 alone). Therefore some active integer n has |Re z-n|<cot(pi/8)|Im z|, and |w|=|z-n|<csc(pi/8)|Im z|. For |Im z|<1/12 this n is unique and |w|<1/4. In particular c_n>=1. At |w|<=1/4,
 |B_n(w)| <= (4/3)^4 sum_{k!=0} c_(n+k)/k^4 = O((1+n²)/log(2+|n|)).
To see refined bound, for |k|<=|n|/2 apply c_(n+k)=O(n²/log(2+|n|)); for |k|>|n|/2 use O(1+n²+k²), whose tail is O(1/|n|); handle bounded n separately. Thus 1<=c_n=|w|^4|B_n(w)| and
 |Im z| >= C (log(2+|n|)/(1+n²))^(1/4)
with positive uniform constant. For integer X large, zeros in 1/2<=Re z<=X+1/2, |Im z|<C' (log(2+X)/(1+X²))^(1/4) are exactly neutral real zeros, each of order4. This replaces exponential scale by O(X^-1/2 log(X)^1/4) separation, with suitable positive constant (not claiming an upper bound on the nonreal zero heights). More generally sinc^(2k) with integer k>=2 gives type<=2k*pi and separation C_k (log(2+X)/(1+X²))^(1/(2k)); proof identical with cone cot(pi/(4k)) and summable tails. Does not retain automatic almost periodicity. No assertion of shrinking-strip lower count for G or its higher powers.

## 3. Bounded indicator and fixed strip

Let beta_n=1 if c_n>0 and 0 otherwise. Define W(z)=sum beta_m sinc(pi(z-m))². Normal convergence, bounded on every horizontal strip, entire of type<=2*pi, even, same Herglotz representation as original Z with beta instead of a. At integers W(n)=beta_n; at noninteger real x W(x)>0; at neutral integers real zeros exactly double. At a nonreal zero dist(Re z,active integers)<|Im z| by positive real part argument for reciprocal squares. If 0<|Im z|<1/8, choose active n satisfying this, |w|<sqrt(2)/8<1/4. Since beta_n=1, square kernel factor gives 1=|w|² |sum_{m!=n}beta_m/(n+w-m)^2| <= |w|²*(4/3)^2*pi²/3 < 6/32 <1, contradiction. Thus in fixed strip |Im z|<1/8 all zeros of W are exact neutral double zeros. This removes shrinking-scale difficulty entirely for this alternative function, at cost of nonlinear non-additive coefficients that are not known almost periodic. It does NOT transfer lower counts for Z to W.

W is uniformly almost periodic on real axis iff binary sequence beta is periodic. Necessity: uniform almost periodicity gives precompact family of integer translates in sup norm; two different translates must be within <1, so their integer samples agree exactly and beta has nonzero integer period. Sufficiency: periodic beta gives periodic W by reindexing. Since beta_9=0, periodicity would immediately imply infinitely many neutral indices. Thus cannot just assume Jessen theory applies to W; the general AP machinery would here presuppose a strong arithmetic conclusion.

## 4. Continuous analytic bridge and obstruction to uniform limits

Let lambda>0 and beta_n(lambda)=1-exp(-lambda*a_n). These are bounded uniformly limit-periodic sequences, via continuous composition of the original uniformly limit-periodic sample sequence. Define W_lambda(z)=sum beta_m(lambda) sinc(pi(z-m))². It is entire limit-periodic on horizontal strips: interpolation is bounded from l-infinity to sup norm on each strip, as seen by separating nearest integer and summing inverse squares; finite periodic sequences interpolate to periodic functions. Real zeros are exact same neutral double zeros for every lambda. By dominated convergence of kernel sum on compacts, W_lambda -> W locally uniformly as lambda -> infinity. This is not in general global uniform convergence: if inf_{n:a_n>0}a_n=0, then for every finite lambda sup_n|W(n)-W_lambda(n)|=1. In particular if there are finitely many positive neutral integers, previous progression recurrence produces nonzero a_n ->0, so uniform convergence fails. Arithmetic height bound gives a_n>=exp(-C X²) whenever nonzero and |n|<=X; hence making sample error <=delta via crude uniform height bound needs a sufficient choice lambda>=exp(C X²) log(1/delta), not a necessary lower bound. This explains why replacing the coefficients removes the separation issue but not the arithmetic tail, and why locally uniform convergence is insufficient to pass Jessen density limits.

## 5. Actual exact reference computations

Fetched main:data/factorizations.json using GitHub connector, copied complete nP factorizations at n=2..9,12 for local exact Fraction computation. Recomputed nP by rational elliptic addition, primitive F, removed 2 and 3 powers, verified products of archived factors exactly, evaluated Euler(gamma) at each archived factor (not new primality proofs). Eligible counts:
n2:1 (4241)
n3:1 (307)
n4:1 (4372373)
n5:1 (12281)
n6:2 (6907,42860533277935211047396357)
n7:2 (346414885467478394713,1504836637469463028067)
n8:1 (55102940955616303821050453)
n9:0
n12:3 (83,18397,3022285517285783321).
Thus G(7)=2, W(7)=1 while original Z(7) is about 8.77e-42; G(9)=W(9)=0. No new neutral index. Unweighted and binary interpolation reveal the arithmetic gap lost to p^-2 weights. Still need lower zero count for alternative functions, or a uniform tail/recurrence estimate for weighted Z at arithmetic scale; neither achieved.