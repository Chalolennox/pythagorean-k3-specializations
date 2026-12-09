# Primitive spectrum: exact zeta covariance and damped actual transfer

AI-authored; independent review pending. Continues 93cd25a and bbe984a. No proof of the undamped actual tail transfer or of exact-neutral infinitude/finitude. No new neutral index. Main and PR83 unchanged. Actual local Python computations using the previously certified quotient CSV through 3m; new replay code commit d3c7eb21ca4faa91c5786304bb176407a4339e8a (combined form of two executed scripts). Consulted literature search results for non-CM rank-one primitive point and higher-rank reductions, especially Jones-Pappalardi-Stevenhagen arXiv:2304.03964 and Akbary-Ghioca-Murty, Reductions of points on elliptic curves. No theorem from these papers claimed to close our remaining large cyclic window.

## 1. Exact obstruction to prime-wise cancellation

Write D=G/H, q=image of Q-epsilon*T. c_r=sum of chi(q) over characters of D of exact order r. If D/ell D has dimension1 over F_ell, ell odd, then c_ell=ell*1_(q in ell D)-1. Summing over all C_p eligible elliptic points yields
 C_ell(p)=ell A_ell(p)-C_p,
 A_ell(p)=# eligible Q in H+ell G.
For good p, C_p<=12. Thus if ell>12, C_p>0 and D_ell nontrivial cyclic, C_ell cannot vanish: negative =-C_p if A=0, positive >=ell-12 otherwise. Cancellation across eligible conjugates at an individual prime is impossible in this sector. T in ell G for odd ell, so these raw prime-order terms identical for both branches. More generally c_r multiplicative in coprime r for each point, and odd r terms identical on both branches; even composites still depend on the dyadic q. This does NOT imply the full large-order tails agree.

Actual test: use /tmp/quotient_tail3m.csv from prior certified run, no new scan. For each p<=3m and prime ell>=13 with ell^4>p, ell^3<=p², ell|I, and cyclic primary quotient D_ell, aggregate c_ell over both signs of eligible Q. All identities above pass (285 prime/ell pairs). Numerical table: p range, pairs, positive pairs, negative pairs, eligible point incidences, A incidences, positive weighted sum C_ell/N, absolute negative weighted sum, signed sum:
(0,100000],30,1,29,82,2,.0007631257631257631,.0023391754551182957,-.0015760496919925327
(100000,1000000],121,0,121,292,0,0,.0008023482901545856,-.0008023482901545856
(1000000,2000000],76,1,75,200,2,.00006655537129577761,.00013841552846324576,-.00007186015716746815
(2000000,3000000],58,0,58,162,0,0,.00006659881925890096,-.00006659881925890096
(1000000,3000000],134,1,133,362,2,.00006655537129577761,.0002050143477221467,-.0001384589764263691
(0,3000000],285,2,283,736,4,.0008296811344215407,.003346538092995028,-.002516856958573487.
Two positive examples (p,ell,C,A,C_ell,N): (26237,13,6,2,20,26208), (1081859,37,2,2,72,1081806). Largest ell3823. These are raw primitive prime-order contributions, NOT the complete signed remainder (composite r and small-prime cofactors not included). Numerically negative in every displayed interval; no extrapolation to asymptotics.

## 2. Exact Riemann zeta covariance on the ambient affine group

Use ambient G=GL2(Zhat) semidirect (Zhat² x Zhat²), Haar A,u,v independently uniform in their coordinates. The true joint affine Galois image Gamma is open by prior joint Kummer theorem. Fix r. Let lambda run over primitive row vectors in (Z/r)^2, equivalently characters of exact order r on Zhat². Then
 c_r(A,u,v) = sum_(lambda primitive, lambda A=lambda, lambda u=0) exp(2pi i lambda v/r).
For r=1 use trivial character and c1=1. This follows from D=Zhat²/((A-I)Zhat²+Zhat u), finite a.s. by prior proof. For translated branch v is shifted by a function of A, so conditional uniformity in v unaffected. Exact orthogonality in v gives E(c_r conjugate(c_s))=0 for r!=s. For r=s, conditional squared norm equals count of primitive lambda fixed by A and annihilating u. GL2(Z/r) acts transitively on primitive lambda; probability A fixes given lambda is reciprocal of number of primitive lambda; independent uniform u annihilated with probability 1/r because lambda is surjective. Thus E |c_r|²=1/r, exact for every r. Also E c_r=0 for r>1. Consequently for complex z with Re z>0,
 F(z)=sum_(r>=1) c_r r^-z
 converges in L² on ambient group and E[F(z) conjugate(F(w))]=zeta(1+z+conj(w)), Re z,Re w>0; E F(z)=1. In particular E|F(z)|²=zeta(1+2 Re z). Centered covariance subtract1. Ordinary Riemann zeta occurs here intrinsically in the division-order spectrum, not by imposed pairing of zero indices. This is a Haar identity, not a prime average or relation to RH.
 
L1 is stronger at the boundary: conditional on A,u, c_r=0 unless r divides exp D. Mobius formula and E_v w_e=1 give E_v|c_r|<=2^omega(r) on r|exp D. By local quotient tail bound and ambient independence Pr(r|I)<=6^omega(r)/r². Hence E|c_r|<=12^omega(r)/r²; sum r>Z O_epsilon(Z^(-1+epsilon)). Bounded Haar density transfers this to Gamma. Thus primitive expansion converges absolutely in L1 at z=0, where limit w. On ambient E w²=E I=infinity (expected number of all chars=sum_r 1/r). For actual Gamma, choose finite set S supporting congruence level of open subgroup, so Gamma factors into finite-prime part and full ambient factors outside S. Outside S covariance exactly zeta(1+z+conj(w))*prod_(ell in S)(1-ell^(-1-z-conj(w))) for spectrum restricted to r prime to S. Full w factors correspondingly; inside-S factor has positive mean (indeed 1 by prior all-level transitivity and L1 limit), so full second moment still infinite. This explains why a direct L² squeeze at z=0 is unavailable despite L1 convergence.

## 3. Positive damping and exact second zeta variable

For actual prime p, each eligible point has finite D, I=|D|. Define f_z=sum_(r|I) c_r r^-z (entire in z). Mobius inversion gives
 f_z=sum_(e|I) w_e e^-z prod_(ell|I/e)(1-ell^-z).
For real z>0 coefficients are nonnegative and sum to1 (Euler product telescoping); f_0=w_I=w, and 0<=f_z<=K, joint rank-two index majorant from 93cd25a. For Re z>1, exact identity
 f_z=(1/zeta(z)) sum_(m>=1) w_m m^-z,
since sum_(m:r|m) m^-z=r^-z zeta(z) and only finitely many c_r nonzero. For real z>1 this is averaging finite division levels with probability m^-z/zeta(z). The convex combination for z>0 equivalently chooses independent geometric cutoffs per prime ell, even where resulting global random level need not be finite. No monotonicity in z claimed for general q.

Let C_r^epsilon(p) be the eligible-point sum. Two-variable actual Dirichlet series
 F_epsilon(s,z)=sum_p p^(1-s)/N_p sum_r C_r^epsilon(p) r^-z.
Normally convergent for Re s>3/2, Re z>=0 (locally uniform, analytic interior), by 93cd25a, and F(s,0)=actual exposure series. For Re z>1 in this s domain,
 F_epsilon(s,z)=1/zeta(z) sum_(m>=1) m^-z F_m^epsilon(s).
Uniform rank-two bound justifies interchange. Both branches all fixed-level pole coefficients 1/2 by prior certificates. This makes ordinary zeta an exact averaging factor, not an independent theorem at z=0.

## 4. Actual regularized transfer under GRH

For any fixed delta>3/2, assume GRH for relevant Dedekind zetas and ordinary zeta. Uniformly Re z>=delta and X<=Y<=2X, let Z=floor X^(1/3). Apply previous finite-level explicit formula (degree24e², error O(e² X^-1/2 log^C X)) and signed Mobius cancellation for r<=Z. For r=1 main .5 integral_X^Y dt/(t log t); r>1 main zero. Total error
 O(X^-1/2 log^C X sum_(r<=Z) r^-delta sum_(e|r)e²)
 <= O(X^-1/2 log^C X sum_(r<=Z) r^(2-delta)).
For 3/2<delta<3 this is O(X^(1/2-delta/3) log^C X); delta>=3 bounded by O(X^-1/2 log^(C+1)X).
For r>Z, pointwise |c_r|<=tau(r) K and r|I<=N_p<=3X. Thus sum_(r>Z)|c_r| r^-delta <=Z^-delta K tau(I)^2, and prior rank-two dyadic bound sum K/N_p << sqrt(X)/log X gives tail O_epsilon(X^(1/2-delta/3+epsilon)/log X). Choose epsilon sufficiently small. Both errors power-saving. Hence for some c_delta>0,
 sum_(X<p<=Y) (1/N_p) sum_r C_r^epsilon(p) r^-z
 = .5 integral_X^Y dt/(t log t)+O_delta(X^-c_delta).
Uniform for Re z>=delta. In particular the actual regularized constants C_epsilon(z)=lim_(X->infty)[sum_(p<=X) normalized damped weights - .5 loglog X] exist and are holomorphic for Re z>3/2, locally uniform limits. Subtract ordinary prime reciprocal main term using RH, then partial summation with p^(1-s) on each dyadic block; sum of block errors normally convergent for Re s>1-c_delta (or narrower, c_delta<1/2). Adding absolutely convergent ordinary prime-power corrections gives holomorphic regular part F(s,z)-.5 log zeta(s) in a neighborhood of s=1 for each Re z>3/2, defined initially where Euler log is valid. This proves a real, damped actual-prime transfer, not merely Haar.

At z=0 these estimates do not give convergence. For real z=0, X^(1/2-delta/3) is X^1/2, so damping cannot just be removed. Even an analytic continuation of limiting C(z) to z=0 would not by itself identify the limit of finite-cutoff C_X(0). Sufficient alternative: prove local boundedness of entire finite-cutoff C_X(z) on a connected open complex domain containing z=0 and intersecting Re z>3/2, then Vitali gives locally uniform convergence there, under GRH. No such uniform bound established. This is a precise normal-family target rather than assuming continuation alone suffices.

## 5. Why finite-level algebra/explicit formula alone is insufficient

In the open affine Gamma, any fixed finite-level cylinder can be modified at an auxiliary prime ell outside its finite support and outside S, taking D_ell cyclic of order ell and v nonzero in it. Then full w=0, while every fixed finite-level weight in that cylinder stays the same. Hence any continuous nonnegative function below full w vanishes identically (w=0 on a dense set), despite E w=1. More generally take any sequence of actual low-level Frobenius labels, and at each index choose an auxiliary ell beyond any prescribed growing finite-level cutoff, and alter just that coordinate in the ambient/open group to produce a nonzero q_ell. All finite-level statistics up to the prescribed cutoff remain identical but the full model weight is zero. These altered elements are NOT actual Frobenius elements of J at those primes (need not respect Hasse or Frobenius compatibility across ell), so this is NOT a counterexample to desired arithmetic theorem; it proves that finite-level control and Haar L1 convergence alone do not imply actual-prime transfer. Actual global arithmetic or stronger uniform spectral cancellation is necessary. No new theorem that GRH is insufficient in principle; only current finite-level proof strategy does not suffice.

## 6. Damped numerical data

Exact finite weights and convex combinations on previously certified 53701 x-rows (107402 eligible points), through 3m, using floating-point damping; verified every coefficient nonnegative, sum1 (tolerance1e-12), f0 equals exact full weight, fz<=K. Rounded regular parts at X=3m:
z, original, translated
0,-.7547648871,-.8398491282
.25,-.7144948019,-.7747422860
.5,-.6781369614,-.7251503857
1,-.6190310836,-.6516122712
1.5,-.5763120089,-.5999426380
2,-.5461421068,-.5632799885
3,-.5102360977,-.5190666118
at X=1m:
0,-.7537363309,-.8386778390
.25,-.7139039916,-.7740412658
.5,-.6776620137,-.7245830160
1,-.6186182455,-.6510978027
1.5,-.5759222498,-.5994518408
2,-.5457648602,-.5628161769
3,-.5098697016,-.5186488538.
These are numerical finite-cutoff values, not certified enclosures of constants. Above 3/2 existence conditional on GRH by section4; at or below 3/2 the preceding proof does not suffice. Smooth behavior through z=0 in finite data does not bound unseen tail.

Conclusion: exact local no-cancellation and shared odd-prime sector; exact ordinary-zeta covariance on Haar spectrum; actual-prime damped analytic continuation near s=1 under GRH for Re z>3/2. Undamped signed cyclic remainder and large positive index sector still open. No new neutral index or proof of either finitude/infinitude. No user input needed for identifying obstacle.
