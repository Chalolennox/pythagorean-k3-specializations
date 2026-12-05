# Dependency map of the conditional chain, and a reviewer checklist

AI-authored, no human review. Proves nothing. This is a reading guide to roughly 110 `KUMMER_*` notes and Addenda 1-53 of `SIEVE_SECOND_MOMENT_EXPERIMENT.md`, written 2 Dec 2026 after reading the Dec 2 batch. Status words: **P** = proof given in the note (human review pending), **C** = proved under a stated hypothesis, **E** = exact finite computation, **H** = heuristic, **X** = negative result or barrier, **O** = open. Problem H stays open.

## 1. The target in one paragraph

Setup: J: y^2 = x^3 - 2x^2 + 2x, P = (1,1), d_p = ord(P mod p), I_p = N_p/d_p. Candidate points U (a root of the sextic h, with the two square conditions). A prime is *active* if some accessible coordinate exists. The program wants (a) the exact law of the 2-primary part of I_p (Layer A), (b) tightness of the odd part (Layer B), (c) control of primes with small order d_p, so the inverse-square weights stay summable (Layer C), and from these the identification C_prime = C_Haar (Layer D, not closed).

## 2. Layer A: exact 2-adic law (generating function G(z) = N(z)/((4-z)(8-z)), E[2^r] = 5)

| Step | Where | Status | Review focus |
|---|---|---|---|
| |Gamma_k| = 2^8, 2^13, 2^18, 2^23, 2^29 for k = 3..7 | owner Magma attestations (sources partly unarchived) | E | rerun or archive sources |
| Trace-zero layers via Weil pairing: Lambda_k in {tr A = 0} iff zeta_{2^(k+1)} in L_k | A1 (Addendum 42); `KUMMER_TRACE_ZERO_*` | P | the Weil-pairing step; my hand proof |
| zeta_16 certificate; Lambda_4 via zeta_32; Lambda_5 via zeta_64 in Q(J[32]) L_3 | owner Magma + archived identity w^2 x(A) zeta_32 = x(S) | E + P | algebra rechecked by hand (Add. 44); splitting tests to 10^8 (Add. 42, 44) support, do not prove |
| Squaring nesting (I+2^k X)^2 = I+2^(k+1) X mod 2^(k+2) | `KUMMER_TWO_PRIMARY_LAW_CLOSURE` | P | elementary |
| Stabilisation at level 64: [G x| T : Gamma] = 32, N principal kernel | `KUMMER_AFFINE64_STABILIZATION_INDEX_PROOF` | P | index count 2^(16+12-23); no error found (Add. 45) |
| Marginal law over eligibility fields (per eligible coordinate, not per prime) | owner c3bfdc5 | P | linear disjointness of K(sqrt gamma) and K E_inf; fit to data recorded (Add. 46) |

Residual: Magma sources, certificates archived as numbers, and the disjointness inputs. The law is a statement per eligible coordinate.

## 3. Layer B: odd-prime support (unweighted tightness)

Define R_p = [J(F_p) : <P,U>]. The wanted statement: lim_{L->inf} limsup_X #{p <= X : some eligible U, some odd q > L, q | R_p} / pi(X) = 0.

| Range of q | Method | Status | Key notes |
|---|---|---|---|
| q <= L (fixed) | Chebotarev at fixed level | P | (not part of the tail) |
| L < q <= X^(1/4)/(log X)^delta | GRH for orbit-field zetas + finite-index joint adelic image; aggregate nonnegativity of F_q removes prime powers | C | `LOGARITHMIC_BOUNDARIES`; `AGGREGATE_PRIME_POWER_REMOVAL` (unconditional power-saving O(X^(7/8) log X) removal error, uses Elkies Thm B, exponent 3/4 confirmed only via a secondary source) |
| q > sqrt(X) (log X)^delta | rank-two height bound, no GRH, needs characteristic-zero independence of P, U | P | `LOGARITHMIC_BOUNDARIES` section 2; `RELATION_LATTICE_BALANCE` |
| **X^(1/4)/(log X)^delta < q < sqrt(X)(log X)^delta** | **open** | O | see below |

Reductions inside the open window (all P or C, none closes it): composite-index sieve (`COMPOSITE_INDEX_SIEVE`, C), tight small Smith invariant and smooth part (`BOUNDED_COFACTOR_REDUCTION`, C), valuation exclusions q^3 | N_p, q^2 | N_p with p = 1 mod q, q^2 | p-1 (`VALUATION_ENDPOINT_SIEVE`, P, unconditional), relation-content and angular height sieves (`RELATION_CONTENT_SIEVE`, `ANGULAR_RELATION_SIEVE`, P, unconditional), overlap theorem (`FROBENIUS_CYCLE_RANK`, P). They reduce the open window to **R_p = c q (single rough prime in the residual window) or c q r (both rough primes in the logarithmic quarter band), with c bounded outside an arbitrarily small upper-density exceptional set**.

Repeated rough prime R_p = c q^2: unconditional power saving for v_q(d) >= 2, (v_q(d), v_q(p-1)) = (1,1), p = 1 mod q^2 (`REPEATED_ROUGH_HASSE_CONGRUENCE_SIEVE`, `..._BRUN_TITCHMARSH`); sparse and smooth orders (`REPEATED_ROUGH_SPARSE_ORDERS`); small squarefree kernel needs full Artin GRH and holomorphy (`SMALL_SQUAREFREE_KERNEL_SIEVE`, C). **Generic case (q does not divide d(p-1)) open.**

How the open window could close (every route unproved):
1. Withdrawn PCC route (`CONDITIONAL_JOINT_SUPPORT_PCC`). **Not a viable hypothesis**: the literal uniform specialisation c_chi = 1/n is inconsistent. Only the implication from a separately assumed uniform family error bound is retained. See section 7.
2. One-sided block bound or (M_log) (`ONE_SIDED_SMOOTH_EXPLICIT_FORMULA`, `LOGARITHMIC_PROJECTIVE_MOMENT`): a zero-correlation statement. No proof; my analysis in `LOG_PROJECTIVE_MOMENT_RESPONSE` and Addendum 50.
3. Direct count of the cyclic zero-functional event: primes with q | N_p and P, U in qJ(F_p) (`PROJECTIVE_OCCUPANCY_AND_CYCLIC_OBSTRUCTION`). For the absolute projective-moment route, S(q) << X/q and a collision bound F2 << X^2/q^3 control ordinary cyclic incidences, but separate control of the zero-functional weight Z (and noncyclic strata) is necessary. The direct cyclic support target is the Z-weighted count itself. Addendum 52: S(q) matches its Haar expectation to within 1.7% (10^6) and 0.4% (10^8) per dyadic q-band for p in (X, 2X], X = 10^6, 10^7, 10^8 (evidence only); F2 (same-direction collisions of distinct primes) matches independent-uniform directions to about 1% for q up to 12800 at X = 10^8 (Addendum 53).

## 4. Barriers (negative results; do not re-attempt without a new mechanism)

`UNIVERSAL_MAJORANT_BARRIER` (Nov 29), `TWO_LEVEL_MAJORANT_BARRIER`, `PLANTED_EVENT_RELAXED_MEAN_BARRIER`, `SEMISIMPLE_LINEAR_LIFT_BARRIER`, `PRIMITIVE_TRANSLATION_LIFT_BARRIER`: any nonnegative class-function majorant of the relevant event at its natural mean has degree norm >= about Y^2 to Y^4, so termwise GRH degree bounds give error about X^(5/4) at q ~ X^(1/4). `VARIABLE_MULTIPLIER_SQUARE_SIEVE_BARRIER`: the standard square-sieve second moment on all multipliers is too large by M/n. `PCC_UNIFORMITY_OBSTRUCTION`, `PCC_FREQUENCY_LEAKAGE...`: uniform strong PCC with c_chi = 1/n, r = 1 is impossible (the y = 0 pair sum is at least N_chi(T)). `ODD_ISOGENY_INVARIANCE`: the 2-isogenous model gives identical odd-primary data. `HORIZONTAL_ISOGENY_CYCLE_OBSTRUCTION`: class order of the split prime above q is >= 7 at the witness (p, q) = (8961019, 421); I also found no solution for k = 7, so >= 8. These are statements about methods, not about the truth of the support statement.

## 5. Layer C: extreme tail (small order d_p)

- Exact finite data: owner's order-bounded sieves to d <= 2000 (57 active triples, all p < d^2; my independent 10^7 table agrees exactly) and `NARROW_JOINT_WINDOW_BOTH_BRANCHES` (655 screened primes, 657 pairs, 12 witnesses: my recount of the screening from the 10^7 table matches exactly). E.
- Rank-two height bound H_act(T) << T^2 is the critical exponent: order-bin energy is O(1/k) per bin, borderline. P.
- My Hypothesis (M) (count of active primes in (Y,2Y] with d_p <= T is <= C T^2/(Y log Y)) gives the weighted tail bound and, with Haar inputs (D), limsup <= C_Haar (Theorems A, B). C. Nothing proves (M); the empirical ratio is at most 1.23 for d <= 2000.
- Sparse subclasses are unconditionally summable (`REPEATED_ROUGH_*`, `SMITH_ROUGH_AND_SPARSE_SIEVE`). P.

## 6. Layer D: not closed

Lower half of C_prime = C_Haar (odd window with sign), weighted uniform integrability, full S2, Problem H. Nothing in this map claims them.

## 7. Findings from the audit of the Dec 2 batch (2 Dec 2026)

Read in full: about 25 of the roughly 30 notes not read before (the three small sieve-logistics notes are failure logs and were not checked). Re-derived the elementary steps (counting, exponents, character-sum bounds) and recomputed the integer certificates I could.
1. **No mathematical error found** in the counting and exponent arithmetic of: `AGGREGATE_PRIME_POWER_REMOVAL` (apart from the item below), `VALUATION_ENDPOINT_SIEVE`, `BOUNDED_COFACTOR_REDUCTION`, `COMPOSITE_INDEX_SIEVE`, `FROBENIUS_CYCLE_RANK`, `RELATION_CONTENT_SIEVE`, `ANGULAR_RELATION_SIEVE`, `ODD_ISOGENY_INVARIANCE`, `SMITH_ROUGH_AND_SPARSE_SIEVE`, the four `REPEATED_ROUGH_*` notes, `SMALL_SQUAREFREE_KERNEL_SIEVE`, the barrier notes, `CONDITIONAL_JOINT_SUPPORT_PCC` (counting only).
2. **Status inconsistency (substantive).** `CONDITIONAL_JOINT_SUPPORT_PCC` is headed "CONDITIONAL PROOF" and its disposition says the odd window is "conditionally closed under the explicit published strong PCC package". The package it uses is PCC(chi; chi(1), chi(1)^-1, 1) with uniform constants as q varies (c_chi = 1/n, r = 1). `PCC_UNIFORMITY_OBSTRUCTION`, Certificate 1, shows this specialisation cannot be uniform in chi (the y = 0 pair sum is at least N_chi(T), so n would be bounded). The same note says the substitution is "NOT a valid family-uniform conclusion". Hence that conditional theorem has a hypothesis the owner's own later note rules out in the literal form; as stated it is vacuous. Conclusion to record: the odd window is *not* currently closed under a consistent published hypothesis; what remains are the explicitly open routes (signed block bound, (M_log), cyclic zero-functional count). I added a status banner to the older note's header and struck its disposition line (the original text is kept; see Addendum 53).
3. Typos, harmless: `VALUATION_ENDPOINT_SIEVE` section 1(ii) writes `q<=X^3/8` and `q>X^3/8` for X^(3/8); `AGGREGATE_PRIME_POWER_REMOVAL` section 2 states O(sqrt X) for a sum whose terms are bounded by q+1 up to sqrt X (log X)^B, so O(sqrt X (log X)^B), absorbed in the final O(X^(7/8) log X).
4. **Citation not opened by me.** Elkies, Theorem B (supersingular primes << x^(3/4)): I confirmed the exponent and attribution from a 2024 arXiv paper that cites it (arXiv 2402.12218), not from the Asterisque page.
5. **My own correction.** My earlier prime-side formula for sum |E_xi|^2 omitted the zero-functional term Z; the owner's `E_xi = q S_xi - S + (q-1) Z` is the correct one (Addendum 51).
6. Integer rechecks that agree with the owner: 57 triples at d <= 2000 (and 29, 42, 53 at 1000, 1500, 1850); narrow-window screening counts; |C_q| = q^5 - q^3 - q; mean of the Legendre symbol of det(I-g) equals l/|GL_2(F_l)| exactly (q = 3, 5, 7, 11); rank-one count q^3 - 2q - 1; lift counts q^5 of q^8; horizontal-cycle norm equations k <= 7 (and the discriminant factorisation at the witness).

## 8. Reviewer checklist, in priority order

1. The finite-index joint adelic hypothesis (assumed throughout Layer B): which part is proved, which part is Magma-attested.
2. The Layer A Magma attestations; archive sources and logs.
3. PCC-based closure withdrawal: completed in `CONDITIONAL_JOINT_SUPPORT_PCC`; no viable replacement hypothesis from published PCC established.
4. The use of Hasanalizade-Shen-Wong zero counting (uniform in degree) in the conductor and leakage notes.
5. Elkies Theorem B and Montgomery-Vaughan short-interval Brun-Titchmarsh (quoted, not reproved).
6. The explicit-formula steps with growing degree (uniform contour shifts), `ONE_SIDED_SMOOTH_EXPLICIT_FORMULA`.
7. Independence of P, U in characteristic zero (archived certificate) used by all height arguments.

## 9. Post-review reconciliation (2 Dec 2026)

AI editorial update following [Addendum 53](https://github.com/Chalolennox/pythagorean-k3-specializations/pull/83#issuecomment-7356565585), not human peer review. The historical audit above is preserved. Commit 50ee8e1 withdraws the PCC closure claim consistently throughout the source note, f8cda52 corrects the valuation-sieve exponent notation, and a58562a records the independent prime-power review. In the latter, the flagged O(sqrt X) bound is actually valid: if the fixed space has dimension two then q^2 divides the extension-field group order, so Hasse gives q=O(sqrt X); otherwise the weight is at most one. The unconditional final O(X^(7/8) log X) theorem stands. The review's first-moment and collision computations up to X=10^8 are evidence only, not independently replayed in this editorial update. They do not prove a bound on Z, and no new window closure is claimed.

## 10. Update for 3 Dec 2026 (AI editorial, no human review)

Layer B, odd window X^(1/4) < q < sqrt X, restated with the new results (status letters as in section 2):
- **P** `KUMMER_PRIME_SIDE_DECOMPOSITION_PROOFS_2026-12-03.md`: local lemma (all strata incl. E[q] rational), majorant F_q >= 1[q | R_p], incidence identities, and Proposition 3: given S << X/q and F2 << X^2/q^3, the incidence-sum form of (M_log) is equivalent to Z_q << sqrt X (log X)^(a/2). Machine-checked on finite groups (`pr92_prime_side_lemma_check.py`).
- **O** The Z_q bound is the only open input of (M_log) beyond S and F2. Trivial bound X/q, needed sqrt X polylog, heuristic X/q^3.
- **O** `KUMMER_ZQ_REDUCTION_AND_EXPONENT_GAP_2026-12-03.md`: Z_q <= P-only count; the P-only statement (P3/4) #{p : ord(P) <= 3X^(3/4)} = o(pi(X)) would close the window unweighted. Proved range: pair q > sqrt X (owner's rank-two bound), single point q > X^(2/3), needed q > X^(1/4). No route known.
- **E** Numerics (evidence only): S(q) and F2 (Addenda 52-53), and the index tail (Addendum 56): fraction of primes with ord(P) <= p^(3/4) is about 2.2 X^(-1/4) for X = 10^6..10^8; #{I_p >= T}/#primes ~ 2.5/T.
- **P** (owner, audited by me, no error found) `KUMMER_WEIGHTED_ENDPOINT_EMBEDDING_DEGREE_2026-12-03.md` and `KUMMER_WEIGHTED_TRACE_POLYNOMIAL_SIEVE_2026-12-03.md`: weighted exclusions on the half-power band by averaged embedding degree and trace/cyclotomic-polynomial certificates; the embedding-degree mass K/log^2 X is summable only up to K ~ log X/(log log X)^(1+eps).
- The per-direction second moment (M_log) offers a gain only through the factor q^2 over pointwise GRH on the degree-q^3 class function sum_xi Theta_xi; pointwise GRH alone reproduces the X^(1/4)/polylog threshold.

Reviewer checklist addition (priority after the Magma attestations): re-derive Lemma 1 and Proposition 3 of the decomposition note (about one page of algebra) and confirm the P-only reduction.
