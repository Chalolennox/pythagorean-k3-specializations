# Structure of the entire neutrality function

AI-authored; independent review pending. Continues c507d79. Actual local Python/SymPy/NumPy and C++ computations in this turn. No new neutral original index or proof of infinitude. Strong neutrality (all eligible support empty), not weak common-inert avoidance. All-one norm interpretation uses earlier convention of three positive norm factors covering eligible support; independent definitions of all three factors have not been recovered. Main and PR83 unchanged.

## 1. Herglotz representation

Let a_n=Z(n)=sum_{p eligible at n}p^-2, extended to Z by the orbit and a_0=0. R_p symmetric under negation, so a_-n=a_n. From pi²/d²*csc²(pi(z-r)/d)=sum_{m congruent r mod d}(z-m)^-2, locally normally convergent off Z,
Z(z)=sin²(pi z)/pi² * sum_{m in Z} a_m/(z-m)².
This follows by absolute convergence (a_m bounded by sum_{p>=5}p^-2 <=1/4). Define
H(z)=sum_m a_m(1/(m-z)-m/(1+m²)).
Normal convergence off Z from O(m^-2) regularization; derivative termwise gives Z=sin²(pi z)/pi² H'(z). H is a meromorphic Herglotz-Nevanlinna function because Im H(x+iy)=sum a_m y/((x-m)²+y²)>0 for y>0. See https://mathworld.wolfram.com/NevanlinnaFunction.html for general definition. It has simple poles exactly at nonneutral integers (residue -a_m); neutrality corresponds to a missing pole. H odd by symmetry, H' and Z even, both respect complex conjugation. H has no nonreal zeros, and on any interval between consecutive poles H'>0, with H tending from -infinity to +infinity, so exactly one simple real zero there. Those H zeros are NOT the neutrality zeros. Real zeros of Z arise from the sine-square factor at missing poles; nonreal zeros are critical points of H. This shows both the strength and the limitation of analogy with zeta.

## 2. Uniform local zero law

For a nonreal zero z=x+iy of Z, sum a_m/(z-m)^2=0. Taking real parts shows dist(x,Z)<|y|: otherwise every term nonnegative, some strictly positive (infinite active indices from p83). For |y|<1/2 this also shows nearest integer must be nonneutral, since all other distances exceed |y| when y sufficiently small (e.g. |y|<1/4). Thus no near-real noninteger zeros outside cones about nonneutral integers.

At integer n set h_n(w)=sum_{m!=n} a_m/(n+w-m)^2, b_n=h_n(0)>0, c_n=h_n'(0). Then
Z(n+w)= (sin(pi w)/(pi w))² [a_n+w² h_n(w)].
Uniform bounds b_* = 1/(83²*39²) <= b_n <= pi²/12 <1, since residue12 mod39 active at83 and for every n there exists m!=n in it within39. For |w|<=1/8,
|h_n(w)/b_n-1| <= (1-|w|)^-2-1 <=3|w|,
by positive weighted sum of (1+w/(n-m))^-2. If a_n=0, only double root w=0 in disk |w|<=1/8. If epsilon=sqrt(a_n/b_n)<=1/100 and nonzero, Rouche on |w|=2epsilon shows exactly two roots there: |w² h_n/b_n|>=4epsilon²(1-6epsilon)>epsilon². Also exactly two in |w|<1/8 by same estimate. No real roots because Z positive off neutral integers. They are simple conjugate pair. Each satisfies |w²+epsilon²|<=3|w|³<=24epsilon³, hence for upper root |w-i epsilon|<=24epsilon² (and analogous lower). More refined uniform expansion, from locally invertible w sqrt(h_n(w)/b_n) with real Taylor coefficients and uniform normalized bounds:
w_±=±i epsilon+(c_n/(2b_n))*epsilon²+O(epsilon³),
Im w_+=epsilon+O(epsilon³), Re w_+=c_n epsilon²/(2b_n)+O(epsilon⁴). Uniform constants follow by inverse analytic branch on fixed disk using Rouche for w²h or the analytic inverse function theorem with derivative uniformly close to1 on sufficiently small disk. First explicit 24epsilon² estimate suffices for numerical bounds.
Conversely if nonreal zero with |y|<=1/200, nearest integer n has |w|<sqrt(2)|y|<1/8, and epsilon²=|w|² |h_n(w)/b_n|<3 y², hence epsilon<1/100. This classifies every sufficiently near-real zero: exactly one pair for small nonzero masses, double real root for zero mass. In particular imaginary height is comparable to sqrt(a_n), uniformly in n, not just along selected recurrence subsequences.

If least eligible prime is P_min(n), then 1/P_min² <= a_n <= sum_{m>=P_min}m^-2 <=1/(P_min-1), also a_n <= omega(F_n)/P_min² <= log|F_n|/(P_min² log P_min). Hence near-real imaginary height bounds follow, up to uniform positive constants. The precise scale depends on chosen weights; replacing p^-2 with p^-sigma for sigma>1 changes heights but not real zeros. The analytic machinery does not turn arbitrarily small mass into exact zero.

## 3. Finite-field computation and numerical localization at n7

Actual C++ compile/run of existing circle_root_sieve.cpp through100000 regenerated 9484 rows byte-identical to archive prefix. Actual Python BSGS over finite fields: among3078 primes with gamma-square sextic roots, 642 active primes on nP branch. For each candidate root t with nonzero square ordinate Y(1-t), compute d_p by first collision of giant steps [im]P against baby [j]P (m>sqrt(Hasse upper bound), first collision gives smallest positive i*m-j; if order<=m direct baby detection). Then solve discrete logs of target and its negative using same table; full range 0..d_p-1 checked. Exact modular arithmetic, not fitted frequencies. Reproduction code: code/verify/neutrality_function_spectrum.py, commit27186f7. First four active primes (p,d,R):
83,39,[12,16,23,27]
149,84,[16,68]
197,92,[33,59]
307,163,[3,37,126,160].
Finite weighted mean, unweighted incidence expectation:
B=83: 1 active, rho=1.4888097338380398e-5, exposure=.10256410256410256;
1000: 8, rho=1.6960475713242775e-5, exposure=.23841110656452802;
10000:74,rho=1.6979656740604754e-5,exposure=.34821595860830123;
100000:642,rho=1.697998817827001e-5,exposure=.4700374182793723.
Exposure=sum |R_p|/d_p, not union density. Weighted mean stabilizes much faster than unweighted exposure.

At n7 use exact a_7 from c507d79, approximately 8.774698148757036e-42 (no new factor certificate rerun). Finite-prime b_7=1.2230215872156108e-5 and c_7=2.7184566151017436e-6 numerical trig evaluation. Certified coefficient bounds by fixed-point rational sums with scale10^32 of 9404 terms with |m-7|<=10000 for p<=100000; floor each term, sum, upper error count/scale, remaining m tail bounded by 2C/K for b and 2C/K² for c, C=sum_{active}p^-2<.00024385763. Independently sieve ALL primes from100000 to30000000 (1848267 primes), sum ceil(scale/p²)/scale then add integer tail1/30000000. Gives total omitted weight <8.337476495e-7. Multiply by pi²/3<10/3 for b, 4zeta(3)<5 for c. Thus 1.2226819546e-5 < b_7 < 1.5054749905e-5. First-order root bound |w-i epsilon|<=24epsilon² rigorously gives 7.63e-19 < |Im z| < 8.48e-19 for pair near7. This is a certified enclosure with generous rounding, not direct floating root finding. Tighter bounds if complete archived 30m root table used as eligible superset: omitted weight <2.923989733e-7; b_7<1.3250254317e-5, 8.13e-19<|Im z|<8.48e-19. Tighter estimate conditional on archived table completeness beyond regenerated100k. No new primality verification of n7 factors this turn. No new neutral indices.

## 4. Fourier spectrum and finite-period complex zero count

Exact finite Fejer expansion:
K_{d,r}(z)=d^-1 sum_{j=-(d-1)}^{d-1}(1-|j|/d) exp(2*pi*i*j*(z-r)/d).
Fourier frequencies rational in (-1,1). Coefficients C(xi)=(1-|xi|)sum_{p:d_p*xi integer} (p²d_p)^-1 sum_{r in R_p} exp(-2*pi*i*xi*r) for |xi|<1. Absolute coefficient sum <=12 sum_p p^-2. Frequencies outside (-1,1) absent, not claiming type exactly2*pi (could be cancellations). Evenness gives real coefficients C(-xi)=C(xi). Mean rho=C(0) previously computed. This is limit-periodic entire function, uniformly convergent periodic approximants on horizontal strips. General background: https://encyclopediaofmath.org/wiki/Almost-periodic_function_on_a_group.

For finite prime cutoff period M=lcm of active d_p, Fourier Laurent polynomial in w=exp(2*pi*i*z/M), degree K<=M-1 in both directions. If highest coefficient nonzero, multiplying by w^K gives polynomial degree2K, nonzero constant, hence exactly2K zeros with multiplicity in 0<=Re z<M (count vertical translates correctly: each nonzero w has unique z in that strip). Real zeros exactly2 times number of surviving residues. Nonreal pairs count K-survivors. For first four nested truncations largest d unique, highest coefficient nonzero checked by exact SymPy remainder of sum X^r modulo cyclotomic Phi_d, all four nonzero. Actual NumPy residue sieve:
p<=83 M39 survivors35 K38 nonreal pairs3;
p<=149 M1092 survivors956 K1079 pairs123;
p<=197 M25116 survivors21498 K24843 pairs3345;
p<=307 M4093908 survivors3418182 K4068792 pairs650610.
This finite exact count is not an infinite function global zero count. As B grows real zeros disappear only by activation of a previously missing pole; near a missing pole small added mass splits double root into pair. All known neutral roots stay real for every cutoff. Jensen on disks centered at a fixed nonzero point gives O(R) total zeros for full entire function by exponential type, but not a lower bound for exact real zeros.

## 5. Profinite limiting distribution and near-real zero density

a_n extends to continuous nonnegative A on profinite integers Zhat: a uniformly convergent sum of locally constant terms p^-2 1_{n mod d in R_p}. For any continuous test function f, mean over positive n<=N of f(a_n) tends to integral f(A) dmu (Haar probability): uniform periodic approximation, exact means for finite period. Define alpha_B=Haar measure of avoiding p<=B, an exact finite residue density. alpha_B decreases to alpha=mu(A=0) by continuity from above. Natural upper density of exact neutral positive indices <=alpha; alpha=0 would imply zero density, NOT finitude. For every continuity threshold t>0 of distribution, density of a_n<=t exists and equals mu(A<=t). Taking t down to0 gives alpha. Exact zero density need not equal alpha; exchange of limits is the unresolved tail.

For small delta>0 let P_delta(N) count integer centers 1<=n<=N with a conjugate near-real zero pair (or double neutral root) in disk |z-n|<1/8 and both imaginary parts <=delta in modulus. By uniform local theorem, a_n<=b_* delta²/4 ensures pair (including double real) in strip, whereas pair in strip implies a_n<=3 delta² for sufficiently small delta (b_n<1). Hence iterated limit as delta down to0 of upper and lower asymptotic densities of P_delta both equals alpha, by sandwich with continuity thresholds. For every FIXED positive small delta, positive lower density of P_delta holds: choose cutoff B so sum p>B p^-2<=b_*delta²/4 and n multiple of M_B; at those n no low-p hit. This gives lower density >=1/M_B>0. If exact neutral indices finite, infinitely many near-real pairs occur in every fixed strip. No contradiction or claim alpha>0. All this gives an analytic interpretation of finite sieve limit, not a way to exchange limits.

General countermodel: a_n=2^-v2(n) for n!=0, a0=0, obtained as sum of positive periodic weights 2^-k on single residue 2^k mod2^(k+1), k>=0. Same symmetry, entire kernel sum, Herglotz representation, near-real pairs, no positive neutral integer. Stronger countermodel: enumerate positive integers n, choose distinct huge d_n>2n such that sum2/d_n<1/2, use residues +/-n mod d_n with summable weights 2^-n. Every nonzero integer hit, 0 not hit, but alpha>=1/2 by union bound. Thus even positive profinite zero mass plus all above general analytic properties do not imply infinitely many integer zeros. This is not an arithmetic model of the actual J; it identifies what must be proved using its particular residue structure. Exact all-one infinitude remains open.
