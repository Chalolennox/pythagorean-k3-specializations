# Positive Euler regrouping at the real damping boundary: one-sided transfer and sparse support control

AI-derived; independent review pending. Continues bc517f3, c506640, 93cd25a and frontier audit 1aaafbe. New actual-prime theorem under preceding Dedekind GRH, finite-level mean 1/2 and open joint affine image: for EVERY fixed real z>0 the regularized exposure has a limit in R union {+infinity}, and finite convergence is equivalent to summability of an explicitly nonnegative positive-divisor tail. In particular excludes oscillatory and negative divergence at z=1, without rank-one index convergence, and controls sparse positive coefficient moduli beyond quarter-power. No finite limit at z=1 or z=0 established; not a new claim about Problem H. Main and PR83 untouched. Executed 20258 exact finite-quotient cutoff tests on 1882 targets at z=1,2, all PASS; no new elliptic prime scan or L-values.

## 1. Exact positive regrouping

Use D=J(F_p)/<P>=C_a x C_b, a|b, q=U mod <P>, U=Q-epsilon T, H=D/<q>=C_A x C_B, A|B. All eligible degree-one places with previous 1/2 normalization, bounded multiplicity, fixed bad primes omitted then restored. Let w_e=|D/eD| 1_(q in eD), c_r=sum_(e|r) mu(r/e) w_e, f_z=sum_(r|b) c_r/r^z. For real z>0, finite rearrangement gives
 f_z=sum_(e|b) w_e e^-z prod_(ell|b/e)(1-ell^-z).
Each term nonnegative. Define P_z(X,Z)=(1/2) sum_(eligible degree-one places X<p<=2X) (1/N_p) sum_(e|b,e>Z) w_e e^-z prod_(ell|b/e)(1-ell^-z).
For e|b and w_e>0, H surjects onto D/eD (q in eD), so e divides B, and w_e=e gcd(e,A) by c506640. At z=1 the positive summand is gcd(e,A)*phi(b/e)/(b/e) times the indicator q in eD. Thus positive support is on common divisibility, not simply the rank-one quotient exponent. In particular cyclic common quotient A=1 gives each positive summand <=1. Do not assert that e|B alone suffices for q in eD.

## 2. Exact-order common character majorant

Let k_e=# characters of H of exact order e. If e|b and w_e>0 then all characters of D/eD factor through H; since D/eD has exponent e, proportion of exact-order e chars is at least phi(e)/e by primary decomposition (local probability 1-ell^-t, t>=1). Hence
 1_(e|b) w_e <= (e/phi(e)) k_e.
This also holds when w_e=0 or e not dividing b. Use archived common-exponent character scheme of 16d8029/COMMON_INDEX_QUOTIENT_SELECTION_LOG_MOMENT: normalized positive permutation degree <=J_2(e)<=e², Haar mean <=C/e² (exact ambient 1/e², actual bounded-index comparison). Under relevant Dedekind GRH, uniformly e<=X^c0, fixed c0<1,
 M_X(k_e) << e^-2/log X + e² X^-1/2 log^C X,
 where M_X is 1/N_p weighted sum over eligible places (fixed normalization immaterial for upper bounds). Therefore for any fixed eta>0
 M_X(sum_(e|b,e<=Z) w_e) <<_eta 1/log X + X^-1/2 Z^(3+eta) log^C X
 using e/phi(e)<<_eta e^eta and convergent sum of e^-2+eta (take eta<1). No uniformity claim on k_e when e>=p; chosen cutoff <X. This estimate for w_e includes its crucial e|b support; summing unconditional w_e would lose the result.

## 3. Actual one-sided theorem on EVERY real z>0

Fix real z>0, choose fixed theta>0 with theta<1 and theta max(3-z,0)<1/2, Z=floor X^theta. For z<3 this is theta<1/[2(3-z)]; may take theta=1/8 universally. Let F_small=sum_(r|b,r<=Z) c_r r^-z. Since r=e k,
 f_z-F_small-sum_(e|b,e>Z) w_e e^-z prod_(ell|b/e)(1-ell^-z)
 =sum_(e|b,e<=Z) w_e e^-z sum_(k|b/e,k>Z/e) mu(k) k^-z.
Absolute value <= Z^-z tau(b) sum_(e|b,e<=Z) w_e, since k^-z<(e/Z)^z in omitted inner sum. Apply section2 and tau(b)<<_eta X^eta:
 normalized total error << X^eta Z^-z [1/log X + X^-1/2 Z^(3+eta) log^C X].
Both terms power saving for sufficiently small eta, by strict theta condition and z>0. Separately the signed finite-level estimate of 93cd25a yields
 M_X(F_small)=.5 integral_X^2X dt/(t log t)+O(X^-c),
 since the r>1 main terms cancel, and summed error <=X^-1/2 log^C X sum_(r<=Z) r^-z sigma_2(r) << X^-1/2 Z^(max(3-z,0)+eta) log^C X. All bounds uniform for partial upper endpoint Y in [X,2X] with the same cutoff X^theta, if P defined on that partial interval. Thus EXACT arithmetic asymptotic up to power-saving error:
 M_X(f_z)=.5 integral_X^2X dt/(t log t)+P_z(X,Z)+O(X^-c).
This proves the desired one-sided transfer for each fixed real z>0 (c depends on z,theta; not uniform toward z=0). On dyadic X=2^j errors sum absolutely, and P_z>=0. The regularized limit C_epsilon(z) exists in R union {+infinity}, finite iff sum_j P_z(2^j,floor (2^j)^theta)<infinity. For all real cutoffs use nonnegative f_z and main block increment tending to0. If limit infinite at dyadic endpoints it is also +infinity everywhere. This is not holomorphic convergence on Re z<=1; positive regrouping valid only as positivity for real z>0. At z=0 the factor Z^-z no longer decays; not covered. Prior bc517f3 finite limit for Re z>1 remains stronger there. For z=1 take any fixed theta<1/4, so whole obstruction is explicitly positive common-divisor mass above that cutoff. No need to assume rank-one harmonic incidence finite; the terms omitted in the Mobius inner sum are now controlled by the factor Z^-z and the supported finite-level moment.

## 4. Quantitative sparse positive support at z=1

For fixed beta>0, Y=X^beta, consider moduli e in (Y,2Y] in any deterministic sparse set S_X with #S_X<<_eta Y^(d+eta), 0<=d<=1. Assume beta<1 and moduli prime to residue characteristic for large X (automatic). The section2 majorant gives positive z=1 summand <=k_e/phi(e), even for noncyclic common quotient. Summing normalized GRH bound:
 M_X(sum_(e in S_X,e|b) w_e/e * prod_(ell|b/e)(1-1/ell))
 << Y^(d-3+eta)/log X + X^-1/2 Y^(1+d+eta) log^C X
 (renaming arbitrarily small eta). Power saving whenever beta(1+d)<1/2 with strict slack. Thus for perfect k-th power moduli (k>=2) positive coefficients controlled up to X^(k/[2(k+1)]-epsilon), since d=1/k. For squares cutoff 1/3, cubes 3/8, fourth powers 2/5, etc. All shapes of common quotient allowed; no need to bound A separately. This improves the generic positive DIVISOR coefficient cutoff 1/4 on those sparse families; not a solution of the near-quarter repeated-prime INDEX e=ell² with ell~X^1/4 (e~sqrt X). For cyclic common quotient, extreme e>X^(1/2+epsilon) is summably controlled by rank-two height since e|B=K and per positive coefficient <=1, number of divisors tau(b)=X^o(1). Also on A=1 any e with divisor d0 in [X^eta,X^(1/4-eta)] is summably controlled: sum archived joint quotient bounds for d0|K, multiply by tau(b) and use strict power slack. These last two are applications of old support estimates to the newly isolated actual positive tail, not new height or prime distribution results.

## 5. Exact residual, limitations and literature

Define h_p=largest divisor e of b with q in eD; existence of a largest follows by primary decomposition (local admissible exponents are initial intervals), and w_e>0 for e|b iff e|h_p. A|h_p|B. At z=1
 P_1 per-place tail = sum_(e|h_p,e>Z) gcd(e,A)*phi(b/e)/(b/e).
If h_p>Z, includes e=h_p of weight A*phi(b/h_p)/(b/h_p); upper bound A*tau(h_p). For cyclic D, h_p=K, but cyclic H alone does NOT imply h_p=B. Thus the remaining positive term is precise and directly weighted, not general rank-one convergence. For cyclic common quotient with large prime modulus e in (X^(1/4),sqrt X), no saving from the generic degree estimates/height; existing isolated joint support window remains a blocker. Large noncyclic weight near critical first Smith moment also not eliminated. Neither full convergence at z=1 nor a new power cutoff for generic cyclic primes is claimed. Literature search confirmed Kowalski's first invariant factor mean conjecture for non-CM curves remains a separate problem in references found (Freiberg–Pollack arXiv:1410.7212; Bell et al arXiv:1706.03422); no theorem supplying the missing common cyclic tail was found. Do not infer universal failure or success from that literature.

## 6. Verification

Actually executed /tmp/positive_boundary.py (archive replay separately): a=1..6, a|b<=24, all 1882 q=(x,y), all divisor cutoffs Z|b, z=1,2 exact rational arithmetic. Checked positive regrouping, supported w_e bound by k_e, e|B and w_e=e*gcd(e,A) when positive, nonnegativity, and exact omitted-inner-sum bound. 20258 cutoff cases PASS. These are finite algebra checks not GRH or prime distribution tests. Main and PR83 unchanged.