# Response to the logarithmic projective moment request (M_log)

AI-authored, no human review. **No proof of (M_log) and no proof of the signed block bound.** This note separates what is proved, what follows under a stated hypothesis, what is only heuristic, and what fails. It answers items (i)-(iv) of the request on PR #83 (comment 7351439752). Problem H stays open.

## 0. Depth of review

Read in full: the request and `KUMMER_LOGARITHMIC_PROJECTIVE_MOMENT_2026-12-02.md`. Read in part: `KUMMER_CONDITIONAL_JOINT_SUPPORT_PCC` (first ~6 kB), `KUMMER_PCC_UNIFORMITY_OBSTRUCTION` (first ~4.5 kB), `KUMMER_PCC_FREQUENCY_LEAKAGE_AND_AVERAGED_ZERO_CRITERION` (first ~7 of 9.7 kB), `KUMMER_ONE_SIDED_SMOOTH_EXPLICIT_FORMULA` (first ~6 of 7.3 kB). Not read: the other ~30 Dec 2 notes (repeated-rough, barrier, joint-support sieve, isogeny-invariance, narrow-window notes). No Magma, no Lean, no certificate re-run. Exact check done: `KUMMER_ORDER_BOUNDED_2000` lists 57 active (d,p,c) triples; my independent 10^7 table gives the same 57 with nothing extra on either side, max p = 104681 < d^2, and my hypothesis-(M) ratio on d <= 2000 is 1.2280 at (Y,T)=(512,51), matching the owner's figure.

## 1. (i) Zeros: low, central, and uniformity at degree about q^2

Proved or taken from the owner's notes (not rechecked beyond reading):
- Uniform zero density: log A_chi >= (q^2-q)/2 * log q (owner, frequency-leakage note section 2) and the Hasanalizade-Shen-Wong count give N_chi(T) >> q^2 log q at fixed T. So, per projective direction, about q^2 log q ordinates lie in a unit interval.
- One-sided: low zeros |gamma| <= pi/(2 log 3X) and central zeros contribute nonnegatively (owner's Certificate 2). They therefore cannot hurt the *one-sided* target. They carry no sign in the *second moment*; a multiplicity-m_0 central zero contributes m_0 M(1/2) sqrt(X) and GRH alone only bounds m_0 by about the log-conductor, which is q^2 log q / loglog. A second-moment proof needs a multiplicity or clustering input at that scale (the Fiorilli-Jouve zero-multiplicity hypothesis is of this type; I read only the abstract and cannot say whether it is uniform in the degree).

Why the zero side cannot give (M_log) when q^2 >> log X (my analysis; not previously written down):
- Pointwise GRH gives |E_xi| << sqrt(X) q^2 log q, hence sum_xi |E_xi|^2 << X q^5 log^2. The target X q^3 (log X)^a loses exactly a factor q^2: square-root cancellation among about q^2 zeros.
- X is confined to one dyadic window, so t = log X moves over an interval of length log 2. The zero spacing is about 1/(q^2 log q). Averaging in t cannot resolve the zeros unless the t-window has length >~ q^2 log q, which for q ~ sqrt X means X^{exp(X)}-type ranges. Plancherel or Gallagher in t is therefore not available inside a dyadic block: E_xi(X) is one sample of a q^2-term trigonometric sum.
- A group large sieve over the characters costs |G_q| ~ q^8 (reaches only q <= X^{1/8}). Sharp, and the weights log(Nv) w are fixed, so nothing is gained.
- Formal use of MMW Theorem 5.3 with c_chi = 1/n is invalid (owner's obstruction note, Certificate 1: the y = 0 pair sum is >= N_chi(T)).

Status: failed approaches; no proof.

## 2. (ii) Prime squares and higher powers

E_{q,xi} sums over primes. The explicit formula computes the prime-power sum, so |E_xi - (zero sum)| is the prime-square and higher part. Trivial bound: sum over p <= sqrt(3X) of |Theta_xi(Frob_p^2)| log p << q^2 sqrt(X) per xi, which is again the size of the pointwise GRH bound and a factor q too big for the per-xi scale sqrt(X) q implied by (M_log). Fixing this needs equidistribution of Frob_p^2 at height sqrt(X) in a group of order about q^8, i.e. a second Chebotarev statement. I checked nothing beyond this trivial bound. Not resolved.

## 3. (iii) What the projective spectrum does allow: an exact prime-side form

This is hand-derived from the owner's description of Theta_xi as the augmentation character of the division torsor {D : qD = R_xi}, R_xi = uP + vU. It is elementary, not machine-checked.

For a degree-one prime p of F, Frob_p fixes D exactly when D is F_p-rational, so
  Theta_xi(Frob_p) + 1 = #{D in E(F_p): qD = R_xi} = |E(F_p)[q]| * 1[R_xi in qE(F_p)].
Hence Theta_xi(Frob_p) = 0 unless q | N_p. With r_p = rank of E(F_p)[q]:
- r_p = 1: the map (u,v) -> class of uP+vU in E(F_p)/qE(F_p) = Z/q is a linear functional on F_q^2. If it is nonzero its kernel is one direction xi_p, and Theta_xi = q-1 for xi = xi_p, -1 otherwise. If it is zero, Theta_xi = q-1 for all xi.
- r_p = 2 (E[q] inside E(F_p), Frobenius trivial mod q, density about q^-4): Theta_xi in {-1, q^2-1}.
So E_xi(X) = sum_{q | N_p} log p w(p/X) (pi_xi(p) - 1), and for r_p = 1 primes with nonzero functional
  sum_xi |E_xi|^2 = q^2 sum_xi S_xi^2 - (q-1) S^2 + (cross terms with r_p = 2),
where S_xi = sum of log p w over primes with q | N_p and xi_p = xi, and S = sum_xi S_xi. Equivalently q^2 sum_xi (S_xi - S/(q+1))^2 up to lower order.

Consequences (heuristic or conditional, none proved):
- Prime-side diagonal: p = p' gives about q X log X. This is q^2 below the target X q^3, so (M_log) with a = 1 is not the prime-random scale; it is the *zero-side* diagonal, which is the wrong scale to expect when q^2 log q >> log X.
- Off-diagonal: (M_log) says the number of collisions xi_p = xi_p' among primes p != p' with q | N_p, N_p' is at most S^2/(q+1) + O(X q log^a X). For q >= X^{1/4} the main term S^2/(q+1) ~ X^2/q^3 is already <= X q, so (M_log) there is a pure *upper bound on collisions*, i.e. on how often one single point R_xi is q-divisible mod p, among primes with q | N_p.
- Conditional reduction: if S(q) := sum over p with q | N_p of log p w << X q^-1 (log X)^b for the given q, then for q >= X^{1/3} (log X)^c the r_p = 1 part of (M_log) follows, using sum_xi S_xi^2 <= S^2. The remaining inputs are (a) this *first-moment* upper bound for primes with q | #E(F_p), and (b) a separate treatment of r_p = 2 primes (their weight is small but I did not carry it through). Under GRH the Chebotarev count for {g : det(g-1) = 0} (class size about q^3) is known only for q well below X^{1/3} (from memory, not rechecked), so (a) is itself unproved in this range.
- Average over q: sum over q in (Y,2Y] of S(q) <= (log 3X / log Y) * sum_p log p w trivially, which is the expected size times about log X. The trivial average bound loses exactly one log X. The second moment sum_q S(q)^2 reduces, via the large sieve for the multiplicity function m(n) = #{p : N_p = n}, to sum_n m(n)^2 = #{(p,p') : N_p = N_p'}, a Lang-Trotter-on-average problem for a single curve. I know of no unconditional bound of the needed strength.

Interpretation: for q^2 >> log X the question is not about zeros at all; it is a divisibility-statistics problem for ell-torsion of E mod p, with a Lang-Trotter-type second moment. This explains why the zero-correlation route looks hard and gives a concrete alternative target.

## 4. Signed block bound

sum over Q < q <= 2Q of q^-2 sum_xi E_{q,xi}(X) is the first moment of the single reducible character sum_xi Theta_xi. By the owner's one-sided formula only a lower bound on the zero sum is needed (low and central zeros favourable). But the explicit formula is an identity and F_q >= 0, so a lower bound for the zero sum is *equivalent* (up to lower-order terms) to the desired upper bound on the nonnegative prime sum. The reformulation is correct and I see no gain from it. Pointwise GRH is a factor Q too weak here as well.

## 5. (iv) Literature

- Fiorilli-Jouve, JIMJ 23 (2024), arXiv 2001.05428: GRH general bound on fluctuations of Chebotarev errors and a zero-multiplicity hypothesis. Abstract only; uniformity in the degree not checked.
- Nguyen, arXiv 2611.20347 (read through a fetched summary only): conditional on Artin's conjecture, a zero-density hypothesis and PCC, for fixed rho; no stated uniformity in degree or conductor; uses Chebotarev as input. Not usable for (M_log).
- Murty-Murty-Wong JRMS 33 (2018): the source of the PCC consequence; owner's note already shows the specialisation fails literally.
- Silverman math/0402016, math/0407415 for gcd/divisibility sequences (extreme tail, separate issue).
I found no published family-uniform second-moment bound for degree-q^2 Artin L-functions.

## 6. Summary

- Proved here: nothing new about (M_log). Hand-derived exact prime-side formula (section 3).
- Conditional: for q >= X^{1/3}(log X)^c, (M_log) follows from S(q) << X/q * polylog together with a treatment of r_p = 2 primes.
- Heuristic: the true scale of Sigma_xi |E_xi|^2 is probably far below X q^3 for large q; the zero-diagonal scale X q^3 log q is not sharp there.
- Failed: t-averaged Gallagher/PCC (dyadic window too short), large sieve (q^8), formal MMW substitution, trivial prime-square bound.
- Open: (M_log) for X^{1/4} <= q <= X^{1/2}; the odd-window lower half; the extreme tail (hypothesis (M)); human review of every certificate.
