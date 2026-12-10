# Symmetric projective Kummer spectrum and collective smoothed tail criterion

AI-authored; independent review pending. Continues b5dc041 and d045e5a. No full GRH tail transfer, undamped finite regular part, or exact-neutral infinitude/finitude proved. Main and PR83 unchanged. Actual local Python enumeration for ell=2,3,5,7,11 passed; no new arithmetic prime scan or Hecke zero computation. Uses the earlier open joint affine image over fixed eligible field L, both branches, and GRH for appropriate Dedekind zetas. Collective spectral bounds below are explicitly ADDITIONAL hypotheses, not consequences proved from GRH.

## 1. Exact symmetric positive majorant; no stabilizer twists necessary

For ell outside fixed exceptional set, G_ell=GL2(F_ell) semidirect (V x V), V=F_ell^2. Write g=(A,u,v), with v the branch target Kummer vector. For each slope [a:b] in P^1(F_ell), chi_[a:b](g)=#solutions (1-A)x=au+bv minus 1. The previous monomial argument gives ell+1 inequivalent irreducible characters of degree d=ell^2-1 (scalar choice of representative has no effect). All are real permutation-minus-trivial characters; all are induced from nontrivial linear characters. Define
 Sminus=chi_[1:0]/ell,
 Splus=(1/ell) sum_(slopes) chi_[a:b],
 h=1_(det(1-A)=0), delta=1_(A=identity),
 M=Sminus+h/ell, R=Splus+h/ell+delta.

Let W=V/(A-I)V, j=dim W, r=rank of the images of u,v in W. The number of slopes satisfying au+bv=0 in W is (ell^(2-r)-1)/(ell-1). For such slopes fixed count is ell^j; otherwise zero. If j=0, R=0; if j=1, R is ell when r=0, zero otherwise; if j=2, R is ell*(ell^(2-r)-1)/(ell-1). Thus exactly
 R=ell*(ell^(j-r)-1)/(ell-1)=ell*N_ell^(2),
where N_ell^(2) counts cyclic index-ell common lattice quotients. For good degree-one primes, H=J(F_p)/<P,Q-epsilon*T> gives j-r=dim H/ell H, so R>=ell*1_(ell|K). This is invariant under GL2 acting on the pair (u,v), and does not require q=0. In addition M>=0 on all elements; on A!=I it equals 1_(ell|I_p). Therefore M+delta>=1_(ell|I_p) everywhere. On A=I, M equals ell if u=0, zero if u!=0. Nonnegative functions stay nonnegative after taking Frobenius powers or averaging over inertia at ramified places. We only use M for the A!=I negative tail; complete linear splitting already removed by prior estimates.

Haar orthogonality gives E Sminus=E Splus=0, E|Sminus|^2=1/ell^2, E|Splus|^2=(ell+1)/ell^2, E(Sminus Splus)=1/ell^2. The full GL2 eigenvalue-one probability is (ell^2-2)/((ell-1)^2(ell+1)), and E delta=1/|GL2|. Hence E M=(ell^2-2)/(ell(ell-1)^2(ell+1)), E R=1/(ell(ell-1)). This matches prior N_r^(2) estimate with exact constant. Exact ambient formulas are not asserted for the finitely many entangled primes.

In the notation a_rho of the character expansions, the degree-weighted squared coefficients are exactly Vminus=(ell^2-1)/ell^2 and Vplus=(ell+1)(ell^2-1)/ell^2. For ell in (L0,2L0], their sums are asymptotic in order to L0/log L0 and L0^2/log L0. The degree-weighted absolute coefficient sums instead have orders L0^2/log L0 and L0^3/log L0, reproducing earlier triangle GRH thresholds. Across sufficiently large distinct ell all local factors are independent in the actual open adelic image, and inflated nontrivial representations from different factors are distinct irreducibles. This gives Haar orthogonality, not actual zero covariance.

## 2. Warning about phase zero in published PCC

Consulted Murty, Murty, Wong, The Chebotarev density theorem and the pair correlation conjecture (JRMS 33 (2018) 399-426), PDF https://www-math.nsysu.edu.tw/~pjwong/stuff/PCC-JRMS.pdf, visually inspected pp407-408, Proposition 3.1 and Conjecture 3.2. Their displayed pair-correlation function is P_T(Y)=sum_(|gamma|,|gamma'|<=T) 4/(4+(gamma-gamma')^2) exp(2 pi i (gamma-gamma')Y). The stated phase range includes Y=0. At Y=0 all summands are nonnegative. Partition ordinates into O(T) unit intervals, with counts n_j. Then P_T(0)>=(4/5)sum n_j^2 >> N(T)^2/T. For any fixed nontrivial Artin/Hecke L-function, the zero-counting asymptotic N(T) asymp d*T*log T as T->infty gives P_T(0)>>_rho T log^2 T. Consequently the literal bound in Conjecture 3.2 with r<2, including Y=0, cannot hold even for a fixed rho as T grows (regardless of c_rho fixed). This is the familiar coherent zero-density peak at zero phase, not a counterexample to a suitably restricted/centered pair-correlation hypothesis at positive phase. We do not invoke a uniform degree-improved PCC over a phase interval containing zero. The target below only concerns windows centered at log X, far from zero. Related literature: de la Bretèche, Fiorilli, Jouve, Moments in the Chebotarev density theorem: general class functions (ANT 19 (2025) 483-526), https://msp.org/ant/2025/19-3/ant-v19-n3-p03-s.pdf, text of Theorems 1.1/1.4 consulted. Their moment/variance results for Artin spectra do not prove our needed growing-family local upper bound.

## 3. Smooth local covariance hypotheses; positive coefficients discard trivial zeros

Fix a nonnegative smooth compactly supported phi on (0,infinity), with phi>=1 on [1/2,4]. Fix 0<e<log 2. For s real and chi a slope character, let
 Z_chi(s)=sum_(rho=1/2+i gamma nontrivial zeros) Mellin(phi)(rho) exp(i gamma s).
The zero sum is absolutely convergent for each field by rapid Mellin decay and standard zero count. Multiplicity included. Set Zminus_(L0)(s)=sum_(L0<ell<=2L0 prime) Z_chiP(s)/ell, and Zplus_(L0)(s)=sum_(ell) sum_(slopes) Z_chi(s)/ell. Finite exceptional ell can be removed; all fields over fixed L. These sums are real by conjugation symmetry (the characters real, phi real).

For each chi, define full smoothed logarithmic derivative sum Theta_chi(s) using prime ideals and all powers, at ramified primes traces on inertia invariants. By Artin formalism chi is nontrivial induced linear, its Artin L is entire Hecke, GRH gives nontrivial zeros on 1/2. The smooth explicit formula (Mellin contour shift) is
 Theta_chi(s)=-e^(s/2) Z_chi(s) - sum_(trivial zeros z<=0) e^(zs) Mellin(phi)(z),
for s sufficiently large relative to support of phi. The remaining zeros are real nonpositive integers, including possible zero at 0. The sum converges; moving far left uses functional equation and rapid decay, no pole of nontrivial L. Since phi>=0, each trivial zero term has a nonpositive sign. All coefficients of Sminus/Splus are positive. Therefore for upper bounds on these smoothed sums one can DROP the trivial-zero terms entirely. This avoids an artificial O(L0^2) or O(L0^3) trivial-zero error that would destroy the larger-level estimate.

For p in (X,2X] and |v|<=e, phi(p exp(-log X-v))>=1. For nonnegative M,R, their full smoothed sums dominate their degree-one prime sums weighted by log p; p~N_p~X. Thus can average over v in [-e,e] and use Cauchy-Schwarz to bound the spectral contribution without any derivative estimates or sup over phases.

Define the additional local covariance bounds, with constants uniform in X,L0 in stated polynomial ranges:
 Cminus(nu): integral_(-e)^e |Zminus_(L0)(log X+v)|^2 dv << L0^nu log^C X.
 Cplus: integral_(-e)^e |Zplus_(L0)(log X+v)|^2 dv << L0^2 log^C X.
Natural diagonal predictions have nu=1 and exponent 2 respectively, up to logs, from section1 and weighted individual zero count. These are hypotheses, not proved; no individual square-root-degree Hecke estimate needed. A one-sided bound for the negative of the averaged real zero sum would also suffice; full L2 merely a useful sufficient target.

## 4. Conditional entire negative tail from only P-slope collective covariance

Let H_ell=1_(A!=I, ell|I). H_ell<=M_ell everywhere. At good unramified prime powers with norm n~X (including higher-degree places), h_ell!=0 implies ell divides #J(F_n), hence at most O_delta(1) ell in (L0,2L0] when L0>=X^delta. Thus sum h_ell/ell <=O_delta(1/L0) pointwise. Full Chebyshev sum of the fixed base field O(X) gives total O(X/L0). Ramified primes above fixed bad set and ell contribute O(log^C X) in total after summing 1/ell (each field L fixed, per ell at most O(log X) before weighting). Combining smoothed positivity, section3, and Cminus(nu):
 sum_(ell, degree-one X<p<=2X) H_ell/N_p
 << 1/(L0 log X)+X^-1/2 L0^(nu/2) log^C X.
This needs no complete-splitting contribution for the large L0 range. In prior 93cd25a the negative discrepancy was reduced to cyclic missing primes in X^(1/4-eta)<ell<=X^(2/3+eta), with w_m<=m^2<=X^(eta/4); all A=I cases are already covered by full splitting estimates. If Cminus(nu) holds on that band for any fixed nu<3/2, choose eta sufficiently small so -1/2+(2/3+eta)*nu/2+eta/4<0. Multiply the above bound by m^2, sum O(log X) bands, get power-saving. Hence GRH + this single P-slope collective hypothesis proves full dyadic summability of Delta_-. The natural diagonal hypothesis nu=1 more than suffices, but even nu=4/3 suffices. No H_0 per-character assumption, no higher-dimensional stabilizer twists, no covariance involving Q needed for this negative conclusion. As before this implies actual exposure regular part has extended-real limit in R union {+infinity}, not necessarily finite.

## 5. Conditional positive transfer for unbounded cofactors

For the positive bound in L0<=X^(1/2-eta), improve the h/ell term over the elementary pointwise bound: let F(A)=#nonzero fixed vectors of A, then h/ell<=F(A)/(ell(ell-1)). This is a normalized positive permutation count of degree (ell+1)/ell <=2 and ambient mean 1/(ell(ell-1)). Under GRH for torsion orbit-field zetas, its complete smoothed Chebyshev sum is bounded by O(X/ell^2+sqrt X log^C X) with absolute constants uniform in ell. Likewise delta is the normalized regular character for the linear division field, degree 1 and expectation O(ell^-4). Full prime-power positivity holds for these majorants after inertia averaging. Summing ell gives O(X/(L0 log L0)+sqrt X L0 log^C X). Use R>=ell*1_(ell|K), section3 and Cplus:
 sum_(ell,p) R_ell/N_p << 1/(L0 log L0 log X) + X^-1/2 L0 log^C X.
For K<=X^alpha and some ell in (L0,2L0] dividing K,
 sum_(pairs in sector) K log^2(2I)/N_p
 << X^alpha log X/(L0^2 log L0) + X^(alpha-1/2) log^C X.
Thus for L0 asymp X^beta with strict alpha<2beta and alpha<1/2, the dyadic logarithmic moment is power-saving. In particular all pairs with K<=X^(1/2-eta), a divisor prime ell>=X^eta and K<=ell^(2-eta) (fixed small eta) are controlled under GRH+Cplus; sum O(log X) bands using K/ell<=min(X^(1/2-eta)/L0, O(L0^(1-eta))). No bounded-cofactor hypothesis and no q=0 restriction. This does not cover arbitrary smooth K, balanced large factors with no slack, or K>=X^1/2. In particular the large positive cyclic common-index tail beyond half still open. Main term log saving alone is not claimed sufficient on the equality boundary after summing bands.

## 6. Verification and limitation

Local exact Python enumeration at ell=2,3,5,7,11 used projected u,v in coker(A-I) with exact lift multiplicities. Independently counted span(u,v) to check R=ell*N_ell^(2), M+delta>=1_(ell|I), nonnegativity, and all five Haar moment/expectation formulas; all PASS. No numerical Hecke zero computations or additional arithmetic prime scan. The new results are exact finite-group identities and conditional analytic implications, not proof of the collective covariance hypotheses. At present these hypotheses are the specific remaining spectral gap; even the diagonal fixed-family long-time variance does not imply them for growing families at phase log X. Full half-exposure would still not alone imply infinitely many exact neutral integers.