# Prime-side decomposition: proofs, the exact role of the zero-functional weight Z, and an audit of the 3 Dec embedding-degree notes

AI-authored (Claude, a language model), 3 December 2026. No human review. Everything marked **Lemma / Proposition** below is proved in this note by elementary algebra on finite abelian groups; the identities were also brute-force checked (section 6). Nothing here proves S(q) << X/q, F2 << X^2/q^3, a bound for Z, (M_log), Hypothesis (M), support tightness, S2 or Problem H. No change to PR83.

Relation to existing notes: the cyclic-stratum formulas E_xi = q S_xi - S + (q-1) Z and the sum-of-squares identity are in `KUMMER_PROJECTIVE_OCCUPANCY_AND_CYCLIC_OBSTRUCTION_2026-12-02.md` (owner) and `KUMMER_LOG_PROJECTIVE_MOMENT_RESPONSE_2026-12-02.md` (mine, with the Z term corrected in Addendum 51). What is new here: complete proofs including the rank-two stratum (E[q] inside J(F_p)); the exact comparison F_q versus 1[q | R_p] in every stratum; and Proposition 3, which says precisely which part of (M_log) the first-moment and collision statistics S(q), F2 control (all of it except Z) and which part they cannot touch (Z, i.e. the support count itself).

## 1. Setting

J: y^2 = x^3 - 2x^2 + 2x, P = (1,1). F is the candidate field, U an eligible point, p a prime of degree one in F (so P, U reduce to points of G := J(F_p)), q an odd prime, q != p, p good. For a direction xi = (u:v) in P^1(F_q) fix integer representatives (u,v) and put R_xi = uP + vU in G. The character Theta_xi is the one with L-function zeta_{F(D)}/zeta_F, qD = R_xi, so at such a Frobenius

  Theta_xi(Frob_p) = #{D in G : qD = R_xi} - 1,

and Theta_00(Frob_p) = |G[q]| - 1 (the permutation character on nonzero q-torsion). The joint-index majorant is F_q = Theta_00/(q^2(q-1)) + q^-2 sum_xi Theta_xi. Let R_p = [G : <P,U>].

## 2. Lemma 1 (local values) and Lemma 2 (majorant)

Let phi: F_q^2 -> G/qG, (u,v) -> uP + vU mod qG. It is additive and (G/qG being killed by q) F_q-linear. Write g = |G[q]|, so g in {1, q, q^2}.

**Lemma 1.** (a) If q does not divide N_p: Theta_xi = 0 for all xi, Theta_00 = 0.
(b) If g = q (q-primary part cyclic, q | N_p): dim G/qG = 1. If phi != 0 its kernel is one line, giving one direction xi_p with Theta = q-1 and the other q directions with Theta = -1. If phi = 0 then Theta_xi = q-1 for all q+1 directions. Theta_00 = q-1.
(c) If g = q^2 (E[q] inside J(F_p)): dim G/qG = 2, Theta_00 = q^2-1, and with k = dim ker(phi) in {0,1,2}: Theta_xi = q^2-1 on the directions inside ker(phi) (none, exactly one, or all q+1 as k = 0,1,2) and -1 on the others. (Here "rank phi" = 2-k.)

*Proof.* The set {D in G : qD = R} is empty if R is not in qG and is a coset of G[q] otherwise, so its size is g * 1[R in qG]. Since lambda R in qG iff R in qG for lambda in F_q^*, the condition depends only on xi, and R_xi in qG iff phi(u,v) = 0. (a) g = 1 and qG = G, so every count is 1. (b),(c) read off from linearity: ker(phi) is an F_q-subspace of F_q^2 and the directions in it are its lines. dim G/qG equals the q-rank of G, which is 1 or 2 in the two cases. QED

**Lemma 2.** F_q >= 1[q | R_p] in every stratum, with equality except when g = q^2 and phi = 0, where F_q = q+1. Precisely:
- q does not divide N_p: F_q = 0 = 1[q | R_p].
- g = q, phi != 0: F_q = 0 and q does not divide R_p; g = q, phi = 0: F_q = 1 and q | R_p.
- g = q^2, k = 0: F_q = 0, q does not divide R_p; k = 1: F_q = 1, q | R_p; k = 2: F_q = q+1, q | R_p.

*Proof.* Use Lemma 1. g = q: sum_xi Theta = (q-1) - q = -1 (phi != 0) or (q+1)(q-1) (phi = 0); add Theta_00/(q^2(q-1)) = 1/q^2: F = 0 or 1. g = q^2: Theta_00/(q^2(q-1)) = (q+1)/q^2; sum_xi Theta = -(q+1), (q^2-1) - q = q^2-q-1, or (q+1)(q^2-1) for k = 0,1,2, giving F = 0, 1, q+1. For the index: a subgroup H of a finite abelian group G has q not dividing [G:H] iff H + qG = G (Frattini/Nakayama on the q-primary part), iff the image of <P,U> in G/qG is everything, iff phi is onto: phi != 0 for g = q, and k = 0 for g = q^2. QED

Consequence: F_q is a nonnegative class function dominating the indicator of q | R_p at every unramified prime, rank-two included. This is the "exact nonnegative majorant" used in the owner's notes; the proof there did not display the rank-two table.

## 3. Proposition 1 (exact incidence identities)

Fix weights a > 0 on incidences (p,U) with p of degree one (a = log p times the smooth weight). Split the incidences with g = q into S_xi (weight of those with phi != 0 and kernel xi), S = sum_xi S_xi, and Z (weight of those with phi = 0). Let E_xi be the contribution to sum a Theta_xi of the g = q incidences (g = 1 contributes 0; g = q^2 contributions E^(2)_xi are added separately and are not part of the formulas below). Then

(i) E_xi = q S_xi - S + (q-1) Z.
(ii) sum_xi E_xi = (q^2-1) Z - S, i.e. Z = (S + sum_xi E_xi)/(q^2-1).
(iii) With m = S/(q+1): sum_xi E_xi^2 = q^2 sum_xi (S_xi - m)^2 + (q+1) ((q-1)Z - m)^2.

*Proof.* (i) Lemma 1(b): an incidence with kernel xi contributes (q-1)a to E_xi, one with another kernel contributes -a, a phi = 0 incidence contributes (q-1)a: E_xi = (q-1)S_xi - (S - S_xi) + (q-1)Z. (ii) sum over the q+1 directions, using sum S_xi = S. (iii) E_xi = q(S_xi - m) + ((q-1)Z - m), because q m - S = -m. The cross term vanishes since sum (S_xi - m) = 0, and there are q+1 directions. QED

Rank two: E^(2)_xi = sum over g = q^2 incidences of a (q^2 1[xi in ker phi] - 1). It is zero unless p = 1 mod q and q^2 | N_p, a set of primes for which `KUMMER_JOINT_SUPPORT_VALUATION_ENDPOINT_SIEVE_2026-12-02.md` already gives an unconditional count O(X/log^2 X) for q >= X^(1/4)/2; I do not re-prove that count here.

## 4. Proposition 3: what the S(q) and F2 statistics do and do not control

Take q >= X^(1/4), incidence weights a_{p,xi} = (number of eligible U with direction xi at p) * log p (at most 12 log p per p, as in the owner's note), and the notation of section 3.

**Proposition 3.** Assume S << X/q and F2 << X^2/q^3, where F2 = sum_xi (S_xi^2 - sum_p a_{p,xi}^2) (distinct-prime collisions). Let 0 <= a. Then for the cyclic-incidence sums

  sum_xi E_xi^2 << X q^3 (log X)^a  if and only if  Z << sqrt(X) (log X)^(a/2),

where "if" uses the two assumptions and "only if" uses only S << X/q.

*Proof.* sum_xi S_xi^2 = F2 + D2 with D2 = sum_{p,xi} a_{p,xi}^2 <= 12 log(2X) S. Hence V := sum (S_xi - m)^2 <= sum S_xi^2 << X^2/q^3 + X log X/q, so q^2 V << X^2/q + X q log X << X q^3 using X <= q^4. Also (q+1) m^2 << X^2/q^3 <= X q. Now Proposition 1(iii) gives sum E^2 = q^2 V + (q+1)T with T = ((q-1)Z - m)^2. If Z <= c sqrt(X) (log X)^(a/2) then T << q^2 Z^2 + m^2 and (q+1)T << q^3 X (log X)^a + X q, so the "if" holds. Conversely (q+1)T <= sum E^2 << X q^3 (log X)^a gives (q-1)Z <= m + O(sqrt(X) q (log X)^(a/2)), i.e. Z << m/q + sqrt(X)(log X)^(a/2) with m/q << X/q^3 <= X^(1/4). QED

Consequences, stated with their status:
1. (proved) For q >= X^(1/4), the incidence-sum form of (M_log) is equivalent, given S and F2, to the per-q bound Z_q << sqrt(X) (log X)^(a/2). So S(q) and F2 measure only the first summand q^2 V; **the whole of the hypothesis that is not a statement about first moments and distinct-prime collisions is a bound on Z_q.** This confirms the owner's reconciliation (e6ac140) that S and F2 do not control Z, and shows exactly what does.
2. (proved, trivial) Z_q <= S_q, so with S_q << X/q the trivial bound is Z_q << X/q, while the needed bound is Z_q << sqrt(X) (log X)^(a/2). The saving required over the trivial bound is thus a factor (X/q)/sqrt(X) = sqrt(X)/q (up to logs): nothing at q ~ sqrt X, and X^(1/4) at q = X^(1/4). The heuristic size is X/q^3 (Addendum 53: no Z event occurred for q > 400 at X = 10^8, consistent with that).
3. (proved, algebra) The aggregate support quantity sum_{q ~ Q} Z_q = sum_{q~Q} (S_q + sum_xi E_{q,xi})/(q^2-1) needs only the first moment over xi of the E_xi, i.e. one class function of degree about q^3, not the q+1 separate second moments. Bookkeeping, not a theorem: pointwise GRH for that class function gives an error of order sqrt(X) q^3 (log X)^C; dividing by q^2 and summing over about Q/log Q primes q ~ Q this is Q^2 sqrt(X) (log X)^(C-1), which is o(X) iff Q << X^(1/4)/(log X)^((C-1)/2). That is the same threshold X^(1/4)/polylog as the owner's GRH range, so the per-direction second moment buys nothing at pointwise-GRH strength; what (M_log) postulates is a gain of a factor q^2 over pointwise GRH (X q^3 log^a versus X q^5 log^2 for the sum of squares).
4. (not proved) No bound for Z_q below the trivial X/q is known unconditionally for X^(1/4) < q < sqrt X. The relation-lattice height argument gives only (X/q)^2/log X, useful for q > sqrt X.

## 5. Audit of the owner's 3 Dec notes (dc32a57 and dc8e2e8)

I re-derived the counting in `KUMMER_WEIGHTED_ENDPOINT_EMBEDDING_DEGREE_2026-12-03.md` and `KUMMER_WEIGHTED_TRACE_POLYNOMIAL_SIEVE_2026-12-03.md` line by line. **No mathematical error found.** Checks:
- Interior: I_p <= sqrt(p)/(log p)^delta gives d_p >= sqrt(p) (log p)^delta, d_p^-2 <= 1/(p log^{2 delta} p); over primes in (X,2X] the sum is about 1/log^{1+2 delta} X, summable over X = 2^j for every delta > 0. (I first mis-signed this when checking; the note is right.)
- q^2 | N_p: N = k q^2, Hasse puts p in an interval of length O(sqrt X), modulus-one Brun-Titchmarsh gives O(sqrt X/log X) primes, O(Q/log X) values of q and O(X/Q^2) values of k: pair count O(X^(3/2)/(Q log^2 X)), weight C^2 Q^2/X^2, geometric sum O(C^2/log^2 X) as stated in the trace note section 2.
- Embedding degree: the number of residues mod q of order <= K is D_q(K) = sum_{f | q-1, f <= K} phi(f); sum over q in (Q,2Q] is sum_{f<=K} phi(f) #{q = 1 mod f} << K Q/log Q (Brun-Titchmarsh with modulus f <= sqrt Q, the factor phi(f) cancels); then primes p = g mod q give X D_q/(q log X). Result K X/log^2 X pairs, mass K/log^2 X, summable for K = (log X)^delta (delta < 1) and for K = log X/(log log X)^(1+epsilon). **Remark (limit of the method):** the mass K/log^2 X summed over X = 2^j is sum_j K_j/j^2, so K = c log X/(log log X)^{1+eps} is the borderline and K >= c log X (log log X)^-1 diverges; this argument cannot be pushed to K = (log X)^(1+) without using q | N_p more cleverly.
- Trace sieve: q | N_p with p = a_p - 1 mod q, |a| <= A, each (a,q) gives <= 2X/(phi(q) log(X/q)) = O(sqrt X/log X) primes; the (A+1) O(sqrt X/log X) pairs give (A+1)/log^2 X. For f_q(p) = f: q | Phi_f(a-1) (q > K >= f so q does not divide f), |Phi_f(n)| <= (|n|+1)^{phi(f)}, at most phi(f) log(A+2)/log Q prime divisors > Q. Exceptional traces: Phi_f(a-1) can vanish only for a-1 = +-1 (a = 2, a = 0), and a = 1 gives p = 0 mod q, impossible. The summability conditions alpha + 2 beta < 1/2 and alpha + beta < 1/2 follow. The general polynomial certificate lemma (section 6 of that note) is correct as stated: log|G(n)| <= h + D log(A+2) + log(D+1).
- Scope statements in both notes (no activity assumption, "pairs majorize primes", no generic endpoint closure) are accurate. Small wording issue only: the trace note says "summing O(A+1) traces and O(sqrt X/log X) q" which is the pair count (A+1) X/log^2 X, consistent with the displayed weight.

I did not check the dependency of these sieves on the fixed band L sqrt p <= q <= U0 sqrt p beyond what the notes state, and none of them reaches the unresolved cases they list.

## 6. Machine check

`code/verify/pr92_prime_side_lemma_check.py` (pure Python, no packages): for J over F_p, p odd up to a given bound, every q in {3,5,7,11} with q != p, and sampled ordered pairs (P,U) of points of G = J(F_p) (arbitrary pairs, since the lemma is about the group only), it computes Theta_xi, Theta_00 and F_q by brute force and compares with Lemmas 1 and 2, including F_q >= 1[q | R_p] and the equality cases.
Run `python3 pr92_prime_side_lemma_check.py 250 1`: strata tested 52323 (q does not divide N_p), 11799 (cyclic, phi != 0), 1041 (cyclic, phi = 0), 321 (E[q] inside G); **0 failures**. This checks Lemmas 1-2 on finite examples; Proposition 1 and 3 are exact algebra on top of them and are not separately machine-checked beyond the ones used in Addenda 51-53.

## 7. What this does and does not give

Proved here: Lemmas 1-2, Proposition 1 (all strata of degree-one incidences, rank-two stated), Proposition 3 (the exact equivalence for the cyclic incidence sums). Audited: the three 3 Dec counting notes (no error found). Not proved and not claimed: S(q) << X/q, F2 << X^2/q^3 (numerics only, Addenda 52-53), the Z bound (the actual open input), (M_log), (M), support tightness, weighted tail control, S2, Problem H.
