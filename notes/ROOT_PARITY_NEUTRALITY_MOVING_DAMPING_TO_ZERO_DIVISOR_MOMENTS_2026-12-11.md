# Moving damping to zero via divisor-count moments and a boundary density estimate

AI-derived; independent review pending. Continues a527ce7, 6f272e0, 93cd25a, frontier audit 1aaafbe, current head 7866044. Owner specifically asks to proceed to zero without requiring closure at z=1 first. New uniform actual-prime moment bounds and moving-real-damping theorem under archived open affine image, finite-level mean 1/2 and Dedekind GRH. Error in positive regrouping is O(exp(-z log X/8)/log X) uniformly for ALL real z>=0; a restricted-set saving controls the small-supported truncation error at z=0 by fractional harmonic density of the large quotient exponent population. This reaches the microscopic scale z~1/log X, but does NOT prove the undamped leading coefficient or finite C(0), nor finite C(1), nor Problem H. No new assumption of independence across primes. Main and PR83 untouched. Actual local Python 40,000 greedy divisor partition checks and 800 exact capped geometric identities PASS.

## 1. Setup and archived inputs

For each branch and eligible degree-one place use D=J(F_p)/<P>=C_a x C_b, I=|D|, q=U mod <P>, H=D/<q>, K=|H|. Normalize M_X(F)=(1/2)sum_(eligible degree-one places X<p<=2X) F/N_p; mu_X(F)=(log X) M_X(F) is a finite positive measure of uniformly bounded total mass (bounded eligible multiplicity, PNT and Hasse). Fixed bad primes omitted, p does not divide I for sufficiently large p by rational 2-torsion and Hasse. All positive moment statements for each branch; no averaging with random targets. Write tau for number of positive divisors.

Use existing rank-one quotient estimate 93cd25a:
 mu_X(1_(d|I)) <<_eps d^(-2+eps)+sigma_1(d) X^-1/2 log^C X
 uniformly d<=X^c, c<1.
Use common exact-order character bound a527ce7:
 mu_X(k_e) << e^-2+e² X^-1/2 log^C X,
 and 1_(e|b)w_e <= (e/phi(e)) k_e, with w_e=|D/eD|1_(q in eD).
All C exponents may be enlarged by one for mu_X normalization; no issue. Use w_e<=e². Signed primitive finite-level formula gives for any real z>=0, Z=X^1/8 (real cutoff),
 M_X(F_small)=.5 int_X^2X dt/(t log t)+O(X^-c0)
 where F_small=sum_(r|b,r<=Z)c_r/r^z and c_r= sum_(e|r) mu(r/e)w_e. Uniform in z because |r^-z|<=1 and finite error X^-1/2 Z³ log^C X. Same for subinterval X<p<=Y<=2X, with main integral to Y. Use prior mean 1/2, not GRH alone. See a527ce7 and 93cd25a for normalized permutation scheme and fixed-level mean. Earlier fractional-index moment notes concern I^s and smooth-part tightness, not full arithmetic moments of tau(I), which are weaker and avoid the large single-prime problem.

## 2. All fixed divisor-count moments bounded for actual primes

For n<=3X put R=X^1/8. Separate prime factors with multiplicity exceeding sqrt R; their number is <=2 log(3X)/log R, bounded. Pack remaining prime factors, each <=sqrt R, into blocks d_i<=R by multiplying successively until the next factor would exceed R. Every completed block except possibly last exceeds sqrt R. Number of blocks plus number of large factors is bounded by an absolute constant L (e.g. 20 for sufficiently large X). Blocks need NOT be coprime. By submultiplicativity of tau,
 tau(n) <=2^L prod_i tau(d_i) <=2^L (max_i tau(d_i))^L
 (include d_i=1 if no small factors).
For every fixed t>0,
 tau(n)^t <= 2^(Lt) sum_(d|n,d<=R) tau(d)^(Lt).
Apply rank-one quotient bound and tau(d)^(Lt)<<_(t,eps)d^eps, sigma_1(d)<<_eps d^(1+eps) with arbitrarily small losses. Sum main converges, error O(X^-1/2 R^(2+O(eps)) log^C X)=power saving. Therefore
 mu_X(tau(I)^t)<<_t 1
 for EVERY fixed t>0, also tau(b) since b|I. This is bounded moment, not convergence of full divisor-count distribution, nor moment of I^t. In particular a single large prime factor gives no growing tau cost. No individual-direction convergence inferred.

## 3. Small supported weights have a bounded moment above one

Let S_X(p,U)=sum_(e|b,e<=Z) w_e, Z=X^1/8. For r=5/4, using 1_(e|b)w_e<=e² and the common character bound,
 ||1_(e|b)w_e||_(L^r(mu_X))
 <<_eps e^(-6/5+eps)+e^(2+eps) X^(-2/5) log^C X.
Indeed raise w_e to power r using w_e^(r-1)<=e^(2(r-1)); e/phi(e)<<e^small; first exponent (-2+2(r-1))/r=-6/5, second (2+2(r-1))/r=2. Minkowski and sum e<=Z give ||S_X||_(5/4)<<1 because 3/8<2/5. Combine with section2 Holder (5/4,5):
 mu_X(tau(b) S_X)<<1.
In fact mu_X((tau(b)S_X)^(9/8))<<1 by Holder exponents 10/9,10, using mu_X(S_X^(5/4))<<1 and mu_X(tau(b)^(45/4))<<1. Thus for any actual subset E of eligible places (may depend on p,U and indices),
 mu_X(tau(b) S_X 1_E)<<mu_X(1_E)^(1/9).
This is the new actual weighted uniform integrability estimate. Does not bound full K, I or all supported weights e>Z. No conditioning of Chebotarev on E.

## 4. Uniform positive-regrouping estimate including z=0

For all real z>=0 define
 f_z=sum_(r|b)c_r r^-z=sum_(e|b) w_e e^-z prod_(l|b/e)(1-l^-z).
At z=0 empty product=1 and nonempty product=0, so f_0=w_b=w actual exposure. Define P_z(X,Z)=M_X(sum_(e|b,e>Z) w_e e^-z prod_(l|b/e)(1-l^-z))>=0. As in a527ce7, the remainder f_z-F_small-positive_tail equals sum_(e|b,e<=Z) w_e e^-z sum_(k|b/e,k>Z/e) mu(k) k^-z. Pointwise it vanishes unless b>Z, and magnitude <=Z^-z tau(b)S_X. Put rho_X=mu_X(1_(b>Z)), uniformly bounded. Section3 gives uniform in ALL z>=0:
 M_X(f_z)=.5 int_X^2X dt/(t log t)+P_z(X,Z)
 +O(X^-c0+ e^(-z log X/8) rho_X^(1/9)/log X).
Same for partial block with same X cutoff, use rho_X full interval for error. In particular at z=0,
 P_0(X,Z)=M_X(w 1_(b>Z)),
 M_X(w 1_(b<=Z))=.5 int_X^2X dt/(t log t)+O(X^-c0+rho_X^(1/9)/log X).
This last identity is a conditional density transfer for small-exponent actual exposure, not the full undamped main term. No assertion rho_X tends to zero; rank-one rough gap precisely obstructs that. For z>0 the previous fixed-power error can be strengthened uniformly near zero by the exponential/log expression (for fixed z itself previous power-saving also follows).

## 5. Moving damping and actual zero boundary

Take z_X=c_X/log X with c_X>=0. For any c_X->infinity, no matter how slowly, error is o(1/log X), and summing blocks yields o(log J). E.g. c_X=logloglog X for sufficiently large X gives z_X->0 and leading lower bound along moving damped block sums:
 sum_(j<=J) M_(2^j)(f_(z_(2^j))) >= .5 log J+o(log J)
 (equivalently liminf normalized >=1/2). No matching upper bound since P_z>=0 not bounded. If z_X>=a loglog X/log X with any fixed a>0, remainder is absolutely summable since e^(-z_X log X/8)/log X <=(log X)^(-1-a/8). Thus full moving-damped regular part exists extended-real and is finite iff sum P_z finite on such sequences. This is an actual shrinking damping theorem, not analytic continuation or convergence of a fixed-z limit. At z_X=c/log X fixed c, error bounded by C exp(-c/8)/log X, uniformly in c>=0. At z=0 use rho_X factor.

Weaker boundary condition: if
 sum_(j<=J) rho_(2^j)/j=o(log J)
 (zero weighted harmonic density of large exponent b>p^~1/8), then weighted Holder gives sum rho_j^(1/9)/j=o(log J). Hence at actual undamped zero, leading coefficient 1/2 iff sum_(j<=J) P_0(2^j,Z_j)=o(log J) UNDER this negative-side condition. In particular undamped liminf leading coefficient >=1/2 under zero harmonic density, without assuming absolute harmonic convergence of the rough index population. This is a sufficient route weaker than requiring summability. It does not prove that density condition, nor positive-tail condition. The earlier positive-real one-sided theorem did not reach z=0 even conditionally with this fractional-density error. Important: no logical implication that leading coefficient at z=1, or moving-z lower bound, forces either condition.

## 6. Exact local critical scale and why passing to zero is nontrivial

Positive coefficients define a probability law on e|b: each l^v||b independently has exponent j<v with probability (1-l^-z)l^(-jz), and j=v with probability l^(-vz). This includes z=0 where e=b surely. Thus f_z is weighted average of w_e, 0<=f_z<=K and |f_z-w_b|<=K(1-b^-z)<=K z log b. On accessible targets w_b=I and b^-z I<=f_z<=I; otherwise f_z<=K(1-b^-z). Without full K moment this bound alone only gives a crude absolute actual transfer at z_X=o(X^-1/2/log X) using rank-two M_X(K)<<sqrt X/log X. That rate does not overlap the moving-damping control above. Do not conclude continuity of prime averages from pointwise continuity.

For cyclic quotient D=C_l with l large prime, exact
 f_z=1-l^-z if q!=0; f_z=1+(l-1)l^-z if q=0.
If log l/log X -> alpha>0 and z_X=c/log X, the inaccessible factor tends to 1-exp(-c alpha), whereas accessible f_z/l tends to exp(-c alpha). In particular z_X->0 with c_X->infinity restores the finite-level negative background on inaccessible points, but strongly damps actual positive spikes. At z=0 these are 0 and 1 respectively (after scaling accessible by l). Same factors multiply a bounded small-cofactor local component by CRT, which itself tends to its undamped weight. This is a structural explanation of nonuniformity at zero using actual local identities, not a statement of frequency of these primes. The precise unresolved arithmetic balance across critical scales is rank-one large quotient incidence and rank-two weighted accessibility. No new generic bound for either.

## 7. Verification and scope

Executed local container Python /tmp/neutrality/moving_boundary.py (separate replay commit): 40,000 integer greedy-block checks n<=10000, R=16,32,64,128; checked small blocks, bounds on count via product and tau submultiplicativity. 800 exact rational capped geometric local identities across four primes, small Smith types and t=l^-z treated as rational independent parameter including endpoints. All PASS. No fresh reduction-prime scan, L-values or marked modular ideals. Main and PR83 unchanged. Independent review pending.