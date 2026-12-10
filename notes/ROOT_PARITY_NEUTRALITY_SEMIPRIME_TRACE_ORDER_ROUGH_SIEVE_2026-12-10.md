# Shifted-trace and group-order rough sieves for the prime/semiprime negative residual

AI-derived, independent review pending. Continues 18ffdfd and e41650d. New GRH-only summable subpopulations of the negative discrepancy, unconditional Hasse/Brun–Titchmarsh mixed-sector bound, and a lower-tail sieve for the number of medium prime factors of the reduction order. No general semiprime or single-prime closure, no full exposure transfer or exact-neutral infinitude/finitude. Main and PR83 unchanged. No new reduction-prime scan or Hecke-zero computation. Local exact Python checks of six trace densities, three Bernoulli-thinning identities (including survival probabilities for every subset size), and three harmonic-product truncations passed. Uses preceding rank-one index/endpoint results and their GRH assumptions, and GRH for the torsion-field Dedekind zetas in Zywina's large sieve. No additional spectral covariance hypothesis.

Notation: X<p<=2X, J fixed non-CM curve y^2=x^3-2x^2+2x, N=N_p=p+1-a_p, d=ord(P mod p), I=N/d, P=(1,1). On the previous negative residual I=s r, 2|s, 2<=s<R=(loglog X)(logloglog X)^(1+eps), w_m<=s, r either a prime or product of two primes with multiplicities, each >Z=X^(1/4)/(log X)^D (fixed sufficiently large D), and r<=Y=X^(2/3)(loglog X)^kappa for kappa>1/3. Eligible pairs have bounded multiplicity (<=12 per branch). All weighted conclusions refer to sum Delta_-/N on these residual pairs, not positive discrepancy.

## 1. Uniform growing-cutoff rough-value sieve

For the full GL2(F_q) image, q odd outside a fixed exceptional set, define forbidden conditions tr(A)=2 or det(1-A)=0. Their proportions are respectively
 delta_tr(q)=(q^2-q-1)/((q-1)^2(q+1)),
 delta_N(q)=(q^2-2)/((q-1)^2(q+1)).
The trace formula follows from q^3 matrices of given trace, of which q(q+1) are singular when trace is nonzero (distinct eigenvalues 0,2). Both delta/(1-delta)>=1/q for q>=3. The N formula is the standard eigenvalue-one count already used in the earlier Zywina note. Serre open image ensures independence and surjectivity outside one fixed finite set, over Q. These are conditions on rational primes, so the eligible field is not needed for this sieve.

Use Zywina, The large sieve and Galois representations, Theorem 3.3(ii), Remark 3.4(ii),(iv), pp.13-14 (PDF page images actually inspected), https://pi.math.cornell.edu/~zywina/papers/LargeSieve.pdf . For |G_q|<q^4 take r=s=4 in his notation, giving numerator Li(x)+O(Q^13 sqrt(x) log x). With Q=X^b, fixed 0<b<=1/30, and x=2X, this is O(X/log X). Constants uniform in the chosen allowed sets. For q<=H or excluded fixed q allow all elements; for H<q<=Q exclude the indicated forbidden condition. Here H>=3, H<Q, and H can vary with X. The denominator is at least the sum of 1/n over squarefree n<=Q with all prime factors >H and outside the fixed exceptional set. By decomposing squarefree n into excluded part and remaining part,
 sum_(n<=Q) mu(n)^2/n <= prod_(q<=H or exceptional)(1+1/q) * sum_(n<=Q, n squarefree, all allowed primes) 1/n.
The left side is asymptotic (6/pi^2) log Q; the product is O(log H) by Mertens. Thus uniformly
 # {p~X: no q in (H,Q] divides a_p-2 (respectively N_p)} << X log H/(log X)^2.
The zero a_p-2 case is not included in the rough-value condition and can be handled separately: Zywina Theorem 1.5 type 1 applied to trace=2 gives under GRH a power-saving count (n=1, exponent 1-1/8 up to logs). For N_p there is no zero case. These bounds are upper bounds for all rational primes and hence for any fixed bounded eligible multiplicity. No use of joint affine Kummer spectra.

## 2. Two complete semiprime subclasses removed under GRH

If r=l1*l2 and r|p-1, then r|a_p-2. Since r>Z^2=sqrt(X)/(log X)^(2D), Hasse yields a_p=2 or a_p-2=k r, 0<|k|<< (log X)^(2D). With H a sufficiently large constant times (log X)^(2D) and Q=X^(1/30)<Z, every prime dividing r is >Q and none in (H,Q] divides k. Section1 gives count O(X loglog X/log^2 X), including the separately bounded fixed trace. This works also for l1=l2, where condition means l1^2|p-1.

If instead r|d, then r^2|N=s r d. Write N=k r^2 with k<< (log X)^(4D). Use section1 with H a sufficiently large constant times (log X)^(4D) and forbidden det(1-A)=0, obtaining the same count. Both populations consequently have negative mass O(R loglog X/log^2 X), summable on dyadic X. The previous complete torsion splitting argument did not remove these classes in their entirety (in particular nonidentity unipotent Frobenius or cyclic higher valuation). These are genuine upper bounds even without the Kummer accessibility conditions.

Generalization covering some of the single-prime residual: fix 0<alpha<1 and delta>0. For any divisor r|I with all prime factors >X^delta and r>=sqrt(X) exp(-(log X)^alpha), either r|p-1 or r|d implies a_p-2=0 or the appropriate cofactor of a_p-2 or N is <=C exp(2(log X)^alpha). Take H=C exp(2(log X)^alpha) and Q=X^b with b=min(1/30,delta/2), and apply section1. Count O(X/(log X)^(2-alpha)), negative mass O(R/(log X)^(2-alpha)), summable. In particular single-prime residual with l above this threshold and either l|p-1 or l|d is removed. The sector l dividing neither remains.

## 3. Distinct mixed semiprime: elementary Hasse/Brun–Titchmarsh

Suppose distinct l1,l2>Z, r=l1*l2<=Y, l1|d and l2|p-1 (or reversed). Then l1^2*l2|N. For dyadic bands l_i~L_i within the residual range, N has O(X/(L1^2 L2)) possible multiples for each pair (if the modulus exceeds the maximum Hasse group order there is no contribution; otherwise the +1 is absorbed). For each N the rational prime p is confined to an interval of length H0=C sqrt X by Hasse and to p=1 mod l2. Since l2<=Y/Z=X^(5/12+o(1)), the short-interval Brun–Titchmarsh bound gives O(sqrt X/(L2 log X)) primes per N. The number of prime pairs is O(L1 L2/log^2 X), because both scales are polynomially large. Thus
 # triples (p,l1,l2) in these bands << X^(3/2)/(L1 L2 log^3 X).
This is unconditional and counts overlaps harmlessly. Source: classical Montgomery–Vaughan short-interval Brun–Titchmarsh, already used in notes/KUMMER_REPEATED_ROUGH_BRUN_TITCHMARSH_2026-12-02.md.

If r>=W=sqrt X/(log X)^a, 0<=a<2 fixed, sum this bound over the two factor bands, starting at Z up to constants. Write L_i comparable to 2^i Z, i>=0. At fixed i+j=n there are <=n+1 bands, each with product comparable to 2^n Z^2. If W>Z^2, the minimum n is O(loglog X) and geometric summation gives O((1+loglog X)/W). If W<=Z^2, sum all bands O(1/Z^2)<=O(1/W). Consequently total mixed count << X (1+loglog X)/(log X)^(3-a), negative mass << R(1+loglog X)/(log X)^(3-a), summable for a<2. This removes the mixed population with r>=sqrt X/(log X)^(2-eta) for any eta>0 (eta<=2). The remaining mixed population below this threshold is a logarithmically narrow band, since r>Z^2. No claim about the generic distinct mixed valuations with neither assigned condition.

For repeated l1=l2=l, previous Hasse congruence lemma and BT apply directly to negative weights: if v_l(d)+v_l(p-1)>=2 then one of l^4|N, (l^3|N and p=1 mod l), (l^2|N and p=1 mod l^2) holds. For l~L>Z each has count O(X^(3/4) log^C X) after summing dyadic L, by the earlier lemma (or the first/last via section2). For v_l(d)+v_l(p-1)>=1, use l^3|N or (l^2|N and p=1 mod l). Counting multiples of N and BT as before gives O(X^(3/2)/(L^2 log^2 X)) for l~L, l<=sqrt Y. If l>=sqrt[4](X)/(log X)^a for 0<=a<1/2, sum geometric series to obtain negative mass O(R/(log X)^(2-2a)), summable. This is an adaptation of archived repeated-rough results to the current different weight and wider semiprime window, not a new general square-divisor theorem. Repeated case with both valuations zero, and part of the log boundary with exactly one valuation positive, remain open.

## 4. New lower-tail sieve for medium prime factors of the reduction order

The rough-value sieve has a useful generalization to a population with relatively few medium prime factors, rather than none. Fix a sufficiently large A>0, H=(log X)^A, Q=X^(1/30), K0=ceil(C loglog X) for a sufficiently large absolute C, U=Q^(1/K0). Then H<U<Z eventually. Let B be the auxiliary primes q in (H,U], omitting fixed exceptional ones. For each subset S of B, apply Zywina's sieve with forbidden det(1-A)=0 only at q in S. Uniformly in S, denominator D_S >= sum over subsets of S of size <=K0 of prod 1/q (all products <=Q). Under normalized product weights on subsets of S (probability a q is chosen equals 1/(q+1)), expected number of elements is <=sum_(q<=U)1/q<=loglog X+O(1). By Markov and choice of K0, at least half the total weight lies on subsets of size <=K0. Thus D_S >= (1/2) prod_(q in S)(1+1/q).

Choose S randomly by including each q independently with probability theta in (0,1). This is just finite combinatorics, no independence assumption about actual Frobenius primes. Expected sieve upper bound is
 E_S #survivors <= C X/log X * prod_(q in B)(1-theta/(q+1))
 << X/log X * (log H/log U)^theta
 << X/log X * ((loglog X)^2/log X)^theta,
using Mertens. For any p~X with at most k distinct prime divisors of N in B, its survival probability is >=(1-theta)^k (all forbidden q dividing N must be omitted from S). Linearity of expectation therefore yields
 # {p~X: omega_B(N)<=k} << (1-theta)^(-k) X/log X * ((loglog X)^2/log X)^theta.
For any fixed c in (0,1), take k=floor(c loglog X), theta=1-c. Then
 # {p~X: omega_B(N)<=c loglog X}
 <<_c X (loglog X)^(2(1-c)) / (log X)^(1+eta(c)),
 eta(c)=1-c+c log c>0.
This is a GRH upper bound for a lower-tail exceptional set (not a claim of a full Erdos–Kac theorem). The same argument works with the shifted-trace forbidden condition and nonzero a_p-2.

On the previous residual I=s r, s<R<H and every prime of r>Z>U, hence omega_B(N)=omega_B(d). The above bound multiplied by R/X is summable for each fixed c<1. Thus one can impose on the remaining negative population that the reduction order d has more than c loglog X distinct medium primes in (H,U] (outside fixed exceptions), for any preassigned fixed c<1, after discarding an absolutely summable error. This is a necessary condition modulo summable mass, not a pointwise assertion for all primes. It is consistent with typical orders and does not prove the residual rare. It may be useful in a later switching argument on d.

## 5. Remaining populations and verification

Distinct semiprime: both factors dividing d, or both dividing p-1, removed under GRH; distinct mixed assignments removed unconditionally above the log-reduced sqrt boundary. Still unresolved the generic case in which at least one factor divides neither d nor p-1, and a thin logarithmic mixed product range. Repeated semiprime: full positive valuation sum>=2 and much of sum=1 removed; generic (0,0) open. Single-prime: large branch with divisor of d or p-1 removed above the near-sqrt cutoff, other cases remain. All remaining can be required to have many medium prime factors of d as in section4. No proof of the remaining middle-range density bound; no full negative or positive tail closure. The newly derived bounds cannot alone imply exact-neutral infinitude.

Exact local script enumerated GL2(F_q) at q=3,5,7,11,13,17, trace-2 proportions respectively 5/16,19/96,41/288,109/1200,155/2016,271/4608, all matching formula and odds>=1/q. Exact rational Bernoulli expectation over six primes for theta=1/5,1/2,3/4 and every forbidden prefix size 0..6, and three truncated harmonic products, all PASS. These verify finite combinatorics, not analytic prime counts. The analytic derivation uses published large sieve and classical BT. No additional arithmetic scan or numerical L-function zeros.