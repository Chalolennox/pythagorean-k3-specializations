# Archimedean obstruction to raw collective covariance; exact centering and uniform finite-level moment

AI-derived; independent review pending. Continues 8dfdae0, c897877. IMPORTANT CORRECTION: the uncentered collective covariance hypotheses in that note are incompatible with the explicit formula in part of their required ranges. Replace them by centered hypotheses below. New GRH-only uniform moment for finite-level weights and sharper logarithmic residual window; no full actual tail transfer, regular-part limit, exact-neutral infinitude or finitude. Main and PR83 unchanged. No new arithmetic prime scan or Hecke zero computation. Exact local Python tests of the real-place counts and finite conditional expectation ran PASS. Fixed eligible field L of degree 24, both branches. Assumes preceding open affine image; GRH for the specified Dedekind zetas wherever used. The archimedean formulas themselves do not require GRH.

## 1. Exact archimedean multiplicities for every sufficiently large odd ell

L=Q(t,y,b), D(t)=g(t^2), g(s)=s^3-30s^2-24s-1, y^2=(1-t)(1+t^2), b^2=2t(1-t^2). By exact signs g(-1)=-8, g(-1/10)=1099/1000, g(0)=-1, g(30)=-721, g(31)=216, g has precisely two negative and one positive real roots. D has two real roots t=+/-sqrt(s0), s0 in (30,31). At t positive both radicands are negative; at t negative both are positive. The established degree24 then gives r1(L)=4, r2(L)=10.

For odd ell outside fixed exceptions the degree ell^2 affine torsor of each nonzero projective slope is transitive. Let F be its point field over L. Complex conjugation at any real place of L has linear eigenvalues +1,-1 on J[ell] (determinant -1 by Weil pairing, involution), and the affine involution has a fixed point since 2 is invertible. Exactly ell of the ell^2 torsor points are fixed. Therefore r1(F)=4ell, r2(F)=12ell^2-2ell. The monomial nontrivial character chi has Artin L-function zeta_F/zeta_L, completed entire as earlier. The order of a Dedekind zeta at zero is r1+r2-1, at negative even integers r1+r2, at negative odd integers r2 (functional equation and nonvanishing on Re>1). Consequently the trivial-zero multiplicities of EVERY slope character, including P, are exactly
 a_ell=12ell^2+2ell-14 at 0,-2,-4,...,
 b_ell=12ell^2-2ell-10 at -1,-3,-5,... .
Their sum is 24(ell^2-1). Equivalently these are the exponents of Gamma_R(s),Gamma_R(s+1). No numerical zeros needed. Standard references for functional equation and archimedean factors: https://openmaths.org/courses/NT-CFT/artin-l-functions-conductors-and-discriminants.html (section5), https://openmaths.org/courses/NT-ADL/NT-ADL-10.html (Theorem10.2, Corollary10.4, Theorem10.6).

Let phi be the same nonnegative smooth compactly supported test on (0,infinity), Mellin transform phihat. Define the EXACT deterministic contribution
 T_ell(s)=a_ell sum_(j>=0) phihat(-2j)e^(-2js)+b_ell sum_(j>=0) phihat(-2j-1)e^(-(2j+1)s).
For s large relative to support this converges and T_ell(s)=a_ell phihat(0)+O_phi(ell^2 e^-s). Put T_L^-=sum_(L0<ell<=2L0) T_ell/ell; T_L^+=sum_(ell)(ell+1)T_ell/ell. Uniformly s=log X+O(1), T_L^- >> L0^2/log L0 and T_L^+ >> L0^3/log L0, with matching upper orders. Here L0 denotes the division-prime scale, not the base field.

## 2. Rigorous obstruction to the uncentered covariance targets

Under GRH, exact smoothed explicit formula for each nontrivial monomial chi:
 Theta_chi(s)=-e^(s/2) Z_chi(s)-T_ell(s),
where Z is the nontrivial-zero sum of 8dfdae0, Theta full prime ideal and prime-power logarithmic-derivative sum. The sums over slopes/ell have the same identities. At ramified primes use trace on inertia invariants, equivalently class-function inertia average; chi permutation minus trivial implies trace >=-1. Positivity of previous M=Sminus+h/ell gives Sminus>=-h/ell. At every unramified good prime power of norm n~X, h_ell implies ell|#J(F_n); if L0>=X^delta then at most O_delta(1) ell in the band. Hence the full smoothed sum Theta_L^- >= -O_delta(X/L0+log^C X), uniformly s=log X+v, |v|<=e (fixed). Bad primes of fixed base field and ramified ell contribute at worst O(log^C X) after summing 1/ell. Therefore
 Z_L^-(log X+v) <= O(sqrt X/L0+X^-1/2 log^C X) - c L0^2/(sqrt X log L0).
For L0 asymp X^beta, beta>1/3, the negative term dominates uniformly in v. Thus
 integral_(-e)^e |Z_L^-(log X+v)|^2 dv >> L0^4/(X log^2 L0).
For such beta, an uncentered upper O(L0^nu log^C X) is impossible whenever nu<4-1/beta. In particular nu=4/3 is impossible for beta>3/8; at beta=2/3 the forced exponent is 5/2. Thus the proposed raw negative covariance hypothesis cannot cover the needed window, even on GRH. The previous sufficient implication was formally conditional on an inconsistent hypothesis; it is not a viable proof target.

For the positive spectrum, R=Splus+h/ell+delta_A>=0. Use h/ell <= F(A)/(ell(ell-1)), F(A)=#nonzero fixed vectors, normalized permutation degree (ell+1)/ell; delta_A normalized regular permutation degree 1. Under GRH for torsion orbit-field zetas, the full smoothed sums of these two positive majorants, summed over ell, are O(X/(L0 log L0)+sqrt X L0 log^C X), by prior estimates (prime powers included, ramification compatible with inertia averages). Thus Theta_L^+ is bounded below by the negative of this quantity. For beta>1/4, the deterministic T_L^+ dominates both terms, yielding
 integral_(-e)^e |Z_L^+(log X+v)|^2 dv >> L0^6/(X log^2 L0).
In particular raw Cplus with exponent2 is impossible for beta>1/4. These obstructions are independent of any heuristic about pair correlation. The earlier observation that one can drop trivial zeros in an UPPER bound on Theta is correct; it does not justify dropping them in a bound on ABSOLUTE zero sums.

## 3. Corrected spectral formulation

Define centered sums
 Ztilde_L^pm(s)=Z_L^pm(s)+e^(-s/2) T_L^pm(s) = -e^(-s/2) Theta_L^pm(s).
This is an exact centering, not an assumed average or fitted constant. For the negative band L0<=X^(2/3+eta), eta<1/12, and positive band L0<=X^(1/2-eta), it suffices up to bounded absolute error to add the zero-at-origin term e^(-s/2)phihat(0) sum a_ell/ell (respectively sum (ell+1)a_ell/ell), because higher trivial zeros contribute O(L0^2/X^(3/2)) and O(L0^3/X^(3/2)) respectively. The previous collective tail implications now hold with Ztilde replacing Z in Cminus(nu) and Cplus. No proof of the centered mean-square estimates is supplied. These centered sums are exactly scaled prime-power discrepancies; their cancellation is genuine arithmetic content. More weakly, only the upper bound on -integral e^(v/2) Ztilde(log X+v) dv is needed by positivity, not a bound on the opposite sign nor pointwise control. Prior uncentered diagonal character-coefficient calculations are still algebraically valid, but alone predict neither centered nor raw actual zero covariance in the growing-degree regime.

## 4. New GRH-only actual finite-level uniform moment

This improves the negative-tail transfer independently of any spectral hypothesis. Let m=lcm(1,...,B), B=floor(c log X), c sufficiently small fixed. D=J(F_p)/<P>, I_m=|D/mD|, w_m=I_m 1_(q in mD), with q as before, and N_r^(1) the positive count of index-r lattice quotients of D. Then I_m divides m^2, and r|I_m implies N_r^(1)>=1. For any fixed 0<delta<1,
 w_m^(1+delta) = w_m I_m^delta <= sum_(r|m^2) r^delta w_m N_r^(1),
using the term r=I_m. At good p in (X,2X], m<X so p does not divide any such r. Prior 93cd25a product permutation scheme gives normalized degree m^2 sigma_1(r) for w_m N_r^(1); uniformly r<=m^2 under GRH its weighted prime sum equals Haar mean times dyadic prime integral plus O(m^2 sigma_1(r) X^-1/2 log^C X). In ambient model conditional on A,u the mean of w_m over uniform v is 1, and N_r^(1) depends only on A,u. Hence E_Gamma(w_m N_r^(1)) <<_epsilon r^(-2+epsilon) by bounded density. For epsilon<1-delta, sum of weighted means converges over all r. Total GRH error is
 << m^2 X^-1/2 log^C X sum_(r|m^2) r^delta sigma_1(r)
 << m^(4+2delta+epsilon) X^-1/2 log^C X
with divisor bounds (adjust epsilon). Choose c sufficiently small; error power-saving. Thus for both branches, over eligible degree-one places,
 sum_(X<p<=2X) w_m^(1+delta)/N_p <<_delta 1/log X.
This is actual-prime uniform integrability for finite weights only; it does NOT transfer to w or K.

Let mu_X(A)=sum_(eligible pairs in event A) 1/N_p. By Holder,
 sum_A w_m/N_p << (log X)^(-1/(1+delta)) mu_X(A)^(delta/(1+delta)).
In particular if mu_X(A) << 1/(log X (loglog X)^a) for any fixed a>2, choose delta sufficiently close to1 so a delta/(1+delta)>1. This makes the negative contribution summable over dyadic X. Any positive extra power of log X also suffices. This replaces the previous sufficient condition requiring a polynomial saving to compensate w_m<=m^2. Moreover the total contribution with w_m>(loglog X)^kappa is summable for kappa>1/delta, by Markov applied to this moment.

## 5. Logarithmically sharpened negative residual window

Use section4 instead of crude w_m<=m^2. In 93cd25a the first omitted prime-power r satisfies r=ell>B or ell<=B and r=ell^(1+floor(log B/log ell))<=B^2. For such r<=Z=X^(1/4)/(log X)^D, apply unweighted N_r^(1) counting. Their Haar sum <<1/(B log B) (prior lemma), normalized GRH error summed over r<=Z << X^-1/2 Z^2 log^C X. Choose fixed D large enough to give any desired power of log X saving. Then mu_X of this event <<1/(log X B log B)+O(log^(-D') X), which by section4 yields summable negative weight. All remaining A=I missing components are already controlled under GRH by 93cd25a full splitting estimate, not only noncyclic D_ell.

For ell>Y=X^(2/3)(loglog X)^kappa dividing I, d_p=N_p/I <<X^(1/3)/(loglog X)^kappa. The rank-one denominator count O(D0^3/log X) for d_p<=D0 gives mu_X << 1/(log X (loglog X)^(3kappa)). For any kappa>2/3 choose delta<1 sufficiently close to1 that 3kappa delta/(1+delta)>1. Then section4 yields summable negative weight. E.g. choose kappa=1 and delta=3/4.

Thus the negative residual now lies in the nonidentity cyclic missing-component window
 X^(1/4)/(log X)^D < ell <= X^(2/3)(loglog X)^kappa,
with only a logarithmic saving needed for the unweighted incidence, rather than a power-saving assumption. This does not close the polynomial window; it improves the boundary and the sufficient condition. The centered collective bound is still open. Related literature checked: Jones/Pappalardi/Stevenhagen, Locally imprimitive points on elliptic curves, Cambridge online 29 Jan 2026, and Akbary/Ghioca/Murty, Reductions of points on elliptic curves; the non-CM rank-one Artin-type tail remains unresolved in general. No new theorem in those references used to claim the middle window controlled.

## 6. Verification and conclusion

Actual local Python rational sign and affine involution enumeration at ell=3,5,7,11,13 verified fixed point count ell and both archimedean multiplicities. At ell=2,3,5,7,11 exact enumeration of u,v in cokernel dimension j=0,1,2 confirmed conditional E_v w_m=1 and E_v(w_m N_ell^(1))=N_ell^(1) at m=ell. These are finite checks, not numerical verification of the zero-sum obstruction; that obstruction is an exact proof. No new prime data. The raw covariance target is disproved, centered target remains viable but unproved. Finite-level uniform moment and logarithmic negative window are genuine GRH-only improvements. Full actual transfer and exact-neutral infinitude remain open.