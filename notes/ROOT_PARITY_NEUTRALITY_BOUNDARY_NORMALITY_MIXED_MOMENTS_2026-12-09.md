# Toward boundary normality: Re z > 4/3 actual transfer, mixed moments and exact boundary derivatives

AI-authored; independent review pending. Continues 55e2ac6 and 93cd25a. No undamped actual tail transfer, actual regular-part limit or neutral infinitude/finitude proved. No new neutral index. Main and PR83 unchanged. Actual local Python calculations on existing certified quotient_tail3m.csv (53701 coordinate rows, 107402 eligible points); no new prime scan. Replay code commit c0e9cb7442e3f5a49b99313fce736878e09185cf combines the two executed calculations; integer local weights exact, logs/damping values rounded. New theoretical results below. All use prior eligible-field and all-level transitivity results pending review.

## 1. Haar spectrum holomorphic across zero

On ambient affine group and on its open subgroup Gamma, previous bound E|c_r| <= C 12^omega(r)/r² implies sum r^a E|c_r| finite for every fixed a<1. Thus F(z)=sum c_r r^-z converges normally as an L1-valued holomorphic function on Re z>-1. Derivatives of every fixed order are given there by termwise differentiation, including at0. On true Gamma for either branch, E c1=1 and E c_r=0 for r>1 by all-level Burnside and Mobius, hence E F(z)=1 throughout Re z>-1. No intrinsic first-moment singularity at z0; ambient L2 covariance zeta(1+2 Re z) diverges there, not a contradiction. The L1 absolute-series threshold is sharp: for primes ell outside finite exceptional support, event dim(D/ell D)=1 has probability asymptotic ell^-2 (linear A has eigenvalue1 with one-dimensional kernel, u lies in image with probability1/ell), conditional E_v |c_ell|=2(1-1/ell). Thus sum ell E|c_ell| diverges. This concerns absolute L1 convergence of the expansion, not an impossibility of analytic continuation of an averaged function beyond -1.

## 2. Improve actual damped transfer threshold under GRH to 4/3

Use actual prime-degree-one reductions as in 93cd25a, and write D=G/H, I=|D|, K=|D/<q>|, q=Q-epsilon T mod H. Write invariant factors of D as a|b; full g-torsion in J(F_p) for every g|a, since a quotient (Z/g)^2 of rank-two G forces a full g-torsion subgroup. At good p large, p not dividing #G (even #G, Hasse <2p). Primitive c_r vanishes unless r|b; number of characters of order r bounded by r*gcd(r,a). Together with earlier rank-two pointwise majorant,
 |c_r| <= min(r*gcd(r,a), tau(r)K).
For a dyadic rational-prime interval X<p<=Y<=2X, let P_g be the primes where full J[g] rational. Non-CM open linear image gives [Q(J[g]):Q] >>_epsilon g^(4-epsilon). Under GRH for these torsion fields, completely split prime estimate from Dedekind prime ideal explicit formula gives
 #P_g <<_epsilon X/(g^(4-epsilon) log X)+sqrt X log^C X
uniformly g<=sqrt(3X), outside fixed bad primes. Use log disc/degree << log²(2g) from ramification at fixed bad primes and g, standard discriminant bound. Fixed field L degree24 means counting degree-one places increases upper bounds by at most24. References: Jones et al, Cyclic reduction densities for elliptic curves, https://doi.org/10.1007/s40993-023-00463-9, particularly their full-torsion splitting and discriminant estimates (HTML abstract and proposition excerpts consulted). For large g, no GRH needed: #G=k g², p≡1 mod g by Weil pairing, Hasse implies p=k g²+h g+1, k<<X/g² and |h|<<sqrt X/g. Summing over g>=X^(1/3) up to sqrt(3X), #possible triples O(X^(3/2)*sum g^-3)=O(X^(5/6)). This counts all g, not merely primes.

Two consequences:
 (i) sum_(X<p<=Y) (1/p) sum_(g<=X^(1/8), full g torsion) g << 1/log X+X^-1/4 log^C X.
 (ii) for R>=X^(3/10), the set U_R of p with some g in (X^(1/8),2R] and full g torsion satisfies
 #U_R << X^1/2 min(R,X^1/3) log^C X.
Proof (ii): for g<=min(2R,X^1/3), sum full-split main terms O(X^(5/8+epsilon)) and errors O(sqrt X min(R,X^1/3)log^C X); main absorbed because R>=X^.3. For g>=X^1/3 use Hasse count above if range reaches it. All bounds uniform in Y.

Rank-two small subgroup lemma from 93cd25a implies for t>=1,
 #degree-one places (X<p<=2X, K>=t) << X²/(t² log X).
Hence on ANY set of M degree-one places in this interval,
 sum K/N_p << sqrt(M/log X),
by integrating min(M,C X²/(t² log X)) in t and N_p~X. (For M=0 trivial.) This restricted-set improvement is crucial.

Take Z=X^(3/10) and let r run in dyadic blocks R<r<=2R above Z, R>=Z. Use divisor bound: number of such r per place <=tau(I)<<_epsilon X^epsilon, tau(r) similarly absorbed into X^epsilon. Split by g=gcd(r,a)<=X^(1/8) or >X^(1/8).
 Small g: use |c_r|<=r g and (i). Weighted absolute sum with factor r^-delta / N_p << X^epsilon R^(1-delta) log^C X.
 Large g: primes in U_R, use |c_r|<=tau(r)K and restricted rank-two bound with (ii). Weighted absolute sum << X^(1/4+epsilon) R^-delta min(R,X^1/3)^(1/2) log^C X.
For delta>4/3 both terms power-saving uniformly R>=Z: second max at R=Z (delta>1/2), exponent 1/4+(3/10)(1/2-delta)=2/5-(3/10)delta<0. First also decays. O(log X) blocks absorbed. Thus tail r>Z power-saving. For r<=Z use prior GRH signed Mobius explicit-formula error
 X^-1/2 log^C X sum_(r<=Z) r^(2-delta)
 << X^(2/5-3delta/10)log^C X if delta<3, or X^-1/2 log^(C+1) X for delta>=3 (for delta>3 log unnecessary). Main r1 = .5 integral; r>1 mean0. Therefore on Re z>=delta>4/3 uniformly X<=Y<=2X,
 sum_(X<p<=Y) (1/N_p) sum_r C_r^epsilon(p) r^-z
 = .5 integral_X^Y dt/(t log t) + O_delta(X^-c_delta).
Both branches. Regular parts holomorphic in Re z>4/3 under GRH, and joint F(s,z)-.5 log zeta(s) holomorphic near s1 there by prior block argument. Earlier threshold 3/2 improved. First attempt using just first invariant factor a instead of gcd gave threshold15/11; above refinement supersedes. This is sufficient region, not a lower bound on true abscissa or proof of singularity at4/3. Cannot extrapolate to z0.

## 3. Exact mixed Haar moment and a single sufficient actual-prime inequality

The ambient joint index K counts characters of D annihilating v. Given A,u, expected K over uniform v is sum_r n_r/r, where n_r=#characters of exact order r. Earlier orthogonality/transitivity computation gives E n_r=1/r. Tonelli yields exact
 E_ambient K=sum_r r^-2=zeta(2).
For true Gamma, bounded density gives finite expectation; not necessarily exact zeta(2), because finite entanglement. Outside finite support the product of local factors is zeta(2) times the removed Euler factors.

More generally E_Gamma(K I^theta)<infty for 0<=theta<1. Proof: at ell let D_ell have invariant factors ell^u,ell^v,0<=u<=v,A=u+v. Lattice generated by two columns A_matrix-I and Kummer vector of P has index ell^A and contained in ell^u Z_ell². Number of lattices with this shape <=number of sublattices index ell^(v-u) after rescaling, <=2ell^(v-u). Each imposes 3 independent uniform-vector constraints of probability ell^-3A before conditioning linear matrix invertible (conditioning factor<=8/3). Shape probability <=6 ell^(-2A-2u). Conditional E_v(K_ell) <= sum_(k=0)^v ell^min(k,u) <=(A+1)ell^u, since n_(ell^k)<=ell^(k+min(k,u)). Multiply by ell^(theta A), sum over nonzero A and u<=A/2 to obtain local moment 1+O_theta(ell^(-(2-theta))). Independence ambient across ell gives convergent product for theta<1, and bounded density transfers. Translated v shifted by function of A leaves ambient uniformity unchanged. At theta>=1 ambient divergence follows E I=sum_r1/r=infty and K>=1; likewise true group outside finite support. Thus threshold sharp for this mixed Haar moment. In particular E K(log(2I))^A finite for all fixed A.

Define actual mixed moment (rational eligible points, no extraneous factor 1/2; equivalently half sum degree-one places):
 M_theta(X)=sum_(X<p<=2X) sum_(Q eligible) K_epsilon(p,Q) I_p^theta/N_p.
Sufficient condition for full normality across z0 under GRH: any theta>0 and M_theta(X)<<X^lambda with lambda<theta/6. Indeed for a>0 small so lambda<(theta-a)/(2(3+a)), choose b0>0 with b0(3+a)<1/2 and b0(theta-a)>lambda. For r<=X^b0, GRH signed formula uniformly Re z>=-a gives error O(X^(-1/2+b0(3+a)) log^C X); for larger r use |c_r|<=tau(r)K and r|I, sum |c_r| r^a <= K tau(I)^2 I^a 1_(I>X^b0), hence tail O_epsilon(X^(-b0(theta-a-epsilon))*M_theta(X)), power-saving. Thus regular parts converge locally uniformly on Re z>-a (restrict compact sets), actual full constants follow at0. Even polylog growth of M_theta suffices. This is a single positive mixed-index condition, strictly a sufficient route not equivalence. Its actual-prime bound NOT proved.

If goal is only actual regular part at0 rather than a complex neighborhood, much weaker logarithmic-moment sufficient condition: for some A>1,
 L_A(X)=sum_(X<p<=2X) sum_Q K_epsilon(p,Q) (log(2 I_p))^A/N_p << 1/log X.
Take m=lcm(1..floor(c log X)) with small fixed c, previous GRH finite-level explicit-formula error summable. Since w=w_m if exp(D)|m, and otherwise I>floor(c log X), |w-w_m|<=K implies discrepancy <= L_A(X)/(log(2 floor(c log X)))^A << 1/(log X*(loglog X)^A). Summable at X=2^j for A>1. This gives actual C_epsilon limit, no complex normality requirement. Could weaken log weight by iterated logs satisfying same summability condition. Neither moment bound over actual primes established. Literature on rank-one/rank-two reductions checked: Akbary-Ghioca-Murty Reductions of points on elliptic curves (Math Ann 347 (2010), 365-394), high-rank density-one result, not our weighted rank2 moment; Jones-Pappalardi-Stevenhagen Locally imprimitive points on elliptic curves https://doi.org/10.1017/S0305004125101795. No application claimed to close actual tail. The positive moment is a different, weaker target for zero than demanding local boundedness on complex disk, but it still includes difficult large cyclic index population.

## 4. Exact boundary derivative factorization

For actual prime and eligible point, multiplicativity over ell gives f_z(p)=product f_(ell,z). Let a=v_ell(I), W_j=w_(ell^j), W0=1. If q_ell=0, W_j=|D_ell/ell^jD_ell| is nondecreasing to I_ell; local f=sum_(j=0)^a (W_j-W_(j-1)) ell^-jz with W_-1=0, all coefficients nonnegative. f_(ell,0)=I_ell, f'_(ell,0)=-log ell sum_(j=1)^a j(W_j-W_(j-1))<=0.
If q_ell!=0, let h=max{j:q_ell in ell^j D_ell}<a; W_j positive for j<=h and zero later. Telescoping yields exact
 f_(ell,z)=(1-ell^-z) sum_(j=0)^h W_j ell^-jz.
Thus simple zero at z0, derivative log ell sum_(j<=h)W_j>0.
Consequently f_z for an eligible point has exact zero order equal to number of distinct prime divisors of ord(q) (zero order0 means nonzero). Only genuinely accessible points and false positives with exactly one failing primary component contribute to derivative f'_0: accessible term nonpositive, one failure positive, two or more vanish. Higher derivatives similarly involve only points with failure count <= derivative order. This is exact, not asymptotic. Normality of C_X(z) near0 would force convergence of all these signed derivative sums by Cauchy integral formula. Their absolute parts need not converge. This gives necessary tests, not sufficient tests merely from finitely many derivatives.

Actual computation on 53701 certified rows (no new prime scan), using integer W_j and verifying local zero tests against ord(q), product f0 equals full w. Output ALL CERTIFICATES PASS. At cutoffs X, original derivative positive mass, abs negative mass, net; translated same:
1000,.29850932235316247,.13311916296654377,.1653901593866187,.2910313203297822,.05666524780102142,.23436607252876077
10000,.3777681172921452,.21431841721587191,.1634497000762733,.40805586917906234,.1240139159781914,.28404195320087094
100000,.48253232606261653,.32700211683658675,.15553020922602978,.5149593220493646,.21781582883501632,.29714349321434824
1000000,.5690422975310545,.40526631308925115,.16377598444180336,.599884094586065,.29624626730005366,.3036378272860113
2000000,.5919011786089087,.42597771722157324,.16592346138733544,.6226137233453662,.3148146861788011,.30779903716656515
3000000,.6048060729061013,.43770334133490485,.16710273157119648,.634776238789852,.3278731931092297,.3069030456806223.
Failure counts at3m (0,1,2,3,4): original(33010,61600,12016,752,24), translated(32960,61454,12208,768,12). 107402 points each. Signed derivatives stable in observed range; individual absolute parts grow; no asymptotic assertion.
Negative damping finite data X=1m, z=-.5,-.25,-.1,0,.1,.25,.5:
original -.831361229952,-.794513842818,-.770164045426,-.753736330853,-.737490284256,-.713903991562,-.677662013712
translated -1.103383590526,-.933606609209,-.871565221743,-.838677839038,-.810366724299,-.774041265791,-.72458301595
X=3m:
original -.844811879889,-.797544991951,-.771651208778,-.754764887059,-.738268079235,-.714494801944,-.678136961439
translated -1.110605512075,-.936332937316,-.87315529464,-.839849128249,-.811279467079,-.774742285978,-.725150385674.
For negative damping no positivity claimed; finite values only.

Normalized actual mixed moment M_theta(X,Y)/(loglog Y-loglog X), theta=0,.125,.25,.5,.75:
(10000,100000], original 1.2946809312,1.7104799002,2.3354591852,4.9248730121,12.8395644252; translated 1.2688815500,1.6730153840,2.2791231951,4.7812060101,12.4122913194
(100000,1000000], original 1.3192969337,1.8024046820,2.5777141072,6.2231230706,19.3443682745; translated 1.3216761536,1.8060723311,2.5859005546,6.2840564803,19.7934149273
(1000000,2000000], original 1.2614970295,1.6983335508,2.3882117799,5.5901983832,17.3588918996; translated 1.2541680505,1.6838341895,2.3589644668,5.4660273594,16.7932226543
(2000000,3000000], original 1.2728400938,1.7133955841,2.4111250119,5.7210091490,18.8317057082; translated 1.2727146425,1.7105537150,2.3976738379,5.5711335756,17.5776382753.
These are finite numerical mixed moments, not proof of uniform bounds. theta .75 much more variable than theta .125/.25. For entire (1m,3m] normalized theta .25 total 2.3964656462 original,2.3729084611 translated; portion from I>512 .1413479312,.1259443279 respectively. No tail cutoff extrapolation.

## 5. Why even right-half-plane convergence would not alone remove damping

Abstract analytic example B_J(z)=sum_(j<=J) exp(-alpha*j*z)/j, alpha>0. Locally normally convergent Re z>0, but B_J(0)~log J and no uniform bound on disk about0. This has actual cyclic-quotient mechanism in a synthetic finite-group model: at sparse blocks X_j=16^j choose prime ell_j~X_j^(1/3), set even cyclic group order N_p a multiple of ell_j within Hasse distance (nearest even multiple works). P subgroup index ell_j; compare q=0 vs nonzero in Z/ell_j. Damped weights differ exactly ell_j^(1-z). Choosing order X_j/(ell_j log X_j) distinct rational primes in (X_j,2X_j] gives block weighted difference comparable to ell_j^-z/log X_j; damped series converges Re z>0, undamped adds harmonic mass. For every fixed m, eventually ell_j does not divide m, and finite weights identical. Rank-two subgroup in positive population size N_p/ell_j~X_j^(2/3), count respects coarse rank-two height bound. This is NOT a construction of actual elliptic reductions or a counterexample to desired asymptotic; it identifies escape of mass compatible with coarse scale and fixed-level information. Cannot infer actual-prime transfer by analyticity or covariance alone. Need actual large-index bound, e.g. mixed logarithmic moment or signed tail convergence.

Conclusion: genuine new GRH actual damping region Re z>4/3, Haar holomorphy across0, exact mixed moment zeta(2) in ambient and finite threshold theta<1, weaker sufficient actual log-moment condition, boundary derivative data. No proof of uniform actual C_X near0, no full regular-part convergence or neutrality infinitude. No user input needed; unresolved mathematical estimate explicit.
