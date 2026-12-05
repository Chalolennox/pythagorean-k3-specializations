# [Update 1 Dec evening: the finite statement of A2 is now certified by the owner's Magma run, see KUMMER_TRACE_ZERO_EXACT_2026-12-01.md and Addendum 43.]
# Trace-zero step: reduction and prime test; and the program under hypothesis (O) (2026-12-01)

AI-authored, no human review. **No new theorem about Problem H.** Part A reduces the "trace-zero hyperplane" step of Addendum 35 to one finite field statement and tests it on primes; it is not a hand proof of that statement. Part B states the saving needed for the diagonal energy as an explicit hypothesis and proves only what follows from it.

Notation. J: y^2 = x^3 - 2x^2 + 2x = x(x - (1+i))(x - (1-i)), P = (1,1). L_k = Q(J[2^k], P/2^k), Gamma_k = Gal(L_k/Q), Lambda_k = image of Gal(L_{k+1}/L_k) in M_{2x3}(F_2) via sigma -> (A, b) with sigma = 1 + 2^k A on J[2^(k+1)] and b the cocycle of P/2^k. Orders used (owner's Magma, not re-derived): |Gamma_3| = 2^8, |Gamma_4| = 2^13, |Gamma_5| = 2^18, |Gamma_6| = 2^23.

## Part A. The trace-zero step

**A1 (proved, short).** Lambda_k lies in {tr A = 0} if and only if zeta_{2^(k+1)} lies in L_k.
Proof. Let sigma fix L_k. Then sigma acts trivially on J[2^k], so on J[2^(k+1)] it is g = 1 + 2^k A with A in M_2(F_2). By the Weil pairing e_{2^(k+1)}, which is alternating, bilinear and Galois equivariant with values in mu_{2^(k+1)}, sigma(e(Q1,Q2)) = e(gQ1, gQ2) = e(Q1,Q2)^(det g), so chi_{2^(k+1)}(sigma) = det g mod 2^(k+1), where chi is the cyclotomic character. For k >= 1, det(1 + 2^k A) = 1 + 2^k tr A + 2^(2k) det A = 1 + 2^k tr A mod 2^(k+1). So tr A = (chi(sigma) - 1)/2^k mod 2. Hence tr A = 0 for every sigma fixing L_k iff chi_{2^(k+1)} is trivial on Gal(Qbar/L_k) iff zeta_{2^(k+1)} lies in L_k. QED.

**A2 (proved, from the owner's orders plus nesting).** Suppose dim Lambda_3 = dim Lambda_4 = dim Lambda_5 = 5 and Lambda_k is contained in Lambda_(k+1) (squaring map, k >= 2; as used in Addendum 35). Then Lambda_3 = Lambda_4 = Lambda_5. So if zeta_16 lies in L_3, then Lambda_3 is contained in the trace-zero hyperplane (A1), hence equals it (dimension 5), hence Lambda_4 and Lambda_5 are the same hyperplane; by A1 again zeta_32 lies in L_4 and zeta_64 lies in L_5. **The whole trace-zero claim therefore reduces to one finite statement: zeta_16 in L_3 = Q(J[8], P/8) (a field of degree 2^8).** That is a subfield test in Magma (IsSubfield on the degree-256 field); I could not run Magma here, and I have not proved it by hand.

**A3 (small hand-checked seed).** L_1 = Q(zeta_8). Indeed x(P) - e = 1, 1-(1+i) = -i, 1-(1-i) = i, and -i = (zeta_8^(-1))^2, i = zeta_8^2 are squares in Q(zeta_8) and not in Q(i); the halving formula (Weil / 2-descent) gives all four halves of P over Q(zeta_8), and |Gamma_1| = 4 matches. I found no way to propagate this to higher k by hand: a "Z_2(1) inside T_2 J" explanation is excluded because the image is open in GL_2(Z_2) (j = 128, not CM).

**A4 (computational, Chebotarev).** For an odd prime p of good reduction, p splits completely in L_k iff J[2^k] is contained in J(F_p) and P is in 2^k J(F_p) (if all of J[2^k] is rational, one rational point R with 2^k R = P makes all of them rational). By Chebotarev and A1: if Lambda_k were *not* in {tr A = 0}, then a positive proportion 16/|Gamma_(k+1)| of all primes would split completely in L_k with p = 1 + 2^k mod 2^(k+1); and if Lambda_k is the trace-zero hyperplane, none do. I tested this exactly (explicit halving in J(F_p), `code/verify/pr92_split_candidates.c` as a filter, `pr92_cyclotomic_entanglement_test.py` as the exact test) for all 5,761,455 primes p <= 10^8, with 3 small primes handled by brute-force counting:

| k | primes splitting completely in L_k | expected 5.76e6/|Gamma_k| | with p = 1 + 2^k mod 2^(k+1) | expected if Lambda_k were another hyperplane |
|---|---|---|---|---|
| 2 | 179589 | 180045 | 0 | (not needed) |
| 3 | 22461 | 22506 | 0 | 11253 |
| 4 | 700 | 703 | 0 | 352 |
| 5 | 18 | 22 | 0 | 11 |

Reading: (i) for k = 3 and k = 4 the other two invariant hyperplanes (A21 = 0 and A11 + A21 + A22 = 0) would produce thousands, respectively hundreds, of such primes and there are none, so the data single out the trace-zero hyperplane independently of the rank-profile fit of Addendum 34; at k = 5 the expectation for the alternative is 11 (probability of seeing 0 is about 2e-5) and nesting (A2) covers it anyway. (ii) The counts of completely split primes confirm the owner's orders |Gamma_3|, |Gamma_4| to about 1 per cent (22461 vs 22506, 700 vs 703), which excludes 2^12 and 2^14 at level 4 and is consistent with 2^18 at level 5 (18 vs 22, only 1 sd). That is a statistical check of the premises, not a certificate.
Data: `notes/data/pr92_cyclotomic_entanglement_1e8_output.txt`.

**What is and is not established.** Established: A1, A2, A3 (by hand), and A4 numerically. Not established: ζ_16 in L_3 as a theorem; Chebotarev with a finite prime range can only make an alternative statistically implausible (an effective Chebotarev bound for this degree-8192 field is far beyond 10^8). For a human proof one would need either a Magma subfield check or an explicit generator of Q(zeta_16) inside Q(J[8], P/8). The orders themselves remain the owner's computation.

## Part B. The program under hypothesis (O)

Let A be the set of active primes (U accessible in <P-bar> for at least one of the 12 candidates) and H_act(T) = sum of log p over p in A with d_p <= T.

**(O_eta)** There are eta > 0 and C such that H_act(T) <= C T^2 (log T)^(-eta) for all T >= 2.

Known unconditionally: H_act(T) << T^2 (rank-two heights; Addendum 38 and the owner's note).

**Proposition B1 (conditional on (O_eta), eta > 0).** Sum over p in A of d_p^(-2) is finite; if eta > 1, sum over p in A of (log p) d_p^(-2) is finite.
Proof. By Hasse, d_p <= #J(F_p) <= (sqrt p + 1)^2, so log p >= log d_p - O(1), and for d_p in (2^(j-1), 2^j] and j large, log p >= (j-1) log 2 - O(1). The number of active primes with d_p in that bin is at most H_act(2^j)/((j-1) log 2 - O(1)) << 4^j j^(-1-eta); each contributes at most 4^(1-j). Summing over j gives sum j^(-1-eta) < infinity. For the log-weighted sum the bin contributes << 4^(-j) H_act(2^j) << j^(-eta). QED.
Under (O_eta) the owner's diagonal bound D_m <= 24 phi(m) sum_p k_p d_p^(-2) is therefore bounded in X for fixed m (k_p <= 12), replacing the loglog X growth now proved. **That is all it gives**: diagonal summability, no cancellation in the signed sum, no parity theorem, nothing in the window X^(1/4) < ell < X^(1/2), no extreme-tail or Problem H statement.

**Equivalent form.** H_act(T) is the sum over the T(T+1)/2 lattices <(d,0),(-n,1)> of the weight G(Lambda) of primes realising Lambda; (O_eta) says the mean weight is O((log T)^(-eta)) rather than the O(1) the heights give. See `KUMMER_SAVING_ATTEMPT_2026-12-01.md` for why no available tool proves it.

**Evidence.** The only complete data are the rows T = 2^8 and 2^10 (5 and 31 active primes with d_p <= T; primes <= 10^7 and the observed, unproved fact d_p >= sqrt(p) for active p); that is a growth like T^1.3, below the T^2 of the bound. Larger T from the 10^7 table are lower bounds only (see the correction in the attempt note). This is weak evidence and I would not call (O_eta) "supported" beyond that; it is simply the form of the statement that the diagonal argument needs.

**Suggested next checks.** (1) Magma: IsSubfield(CyclotomicField(16), L_3). (2) Extend the active-prime enumeration to 10^8 or 10^9 with a faster order routine, to make more rows of the sparsity table complete (this also tests d_p >= sqrt(p) further).
