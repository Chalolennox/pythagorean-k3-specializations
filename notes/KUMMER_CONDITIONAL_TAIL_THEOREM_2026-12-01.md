# Conditional extreme-tail theorem under a large-index hypothesis (M) (2026-12-01)

AI-authored, no human review. **Conditional result; hypothesis (M) is not proved and is much stronger than anything the height method gives.** It replaces the wrong hypothesis "H_act(T) << T^(1-delta)" of my Addendum 47 (see the correction below).

## 0. Correction to Addendum 47
H_act(T) = sum of log p over active p with d_p <= T cannot satisfy H_act(T) << T^(1-delta): the bulk of primes (p about T, index I_p = O(1), active with probability about 0.2) already gives H_act(T) about 0.22 T, which is what the data show. The extreme tail lives in the **large-index** active primes (p much larger than d_p), so the hypothesis has to be two-parameter in (p, d_p).

## 1. Setting
J: y^2 = x^3 - 2x^2 + 2x, P = (1,1); candidate points U (at most 12); p a prime of good reduction; N_p = #J(F_p), d_p = ord(P mod p), I_p = N_p/d_p; p is *active* if some candidate U (reducing into J(F_p)) lies in <P mod p>; k_p in [1,12] is the number of such coordinates. The weight is W_p = sum over accessible U of I_p, so W_p <= 12 I_p 1[p active]. Hasse: N_p <= (sqrt p + 1)^2.

**Hypothesis (M).** There is C such that for all Y >= 2 and 1 <= T <= Y
  #{ p in (Y, 2Y] : p active, d_p <= T } <= C T^2 / (Y log Y).
Comparison: the rank-two height bound gives C T^2 / log Y (Addendum 38), so (M) is a saving of a factor Y. Heuristic truth (random model: Pr[d_p <= T, active] about (T/p)^3) is about T^3/(Y^2 log Y), which is <= T^2/(Y log Y) since T <= Y; the data are consistent: on the 43693 active primes <= 10^7 the quantity count*Y*log Y/T^2 has maximum 1.55 over all dyadic Y = 2^6..2^23 and all T (`pr92_hypothesis_M_check.py`, output in `notes/data/`), and min over active p of d_p^2/p is 4.75 (p = 547, d = 51); (M) forces d_p >> sqrt(p log p) for active p.
(M) is the weakest member of the family count <= C T^a / (Y^(a-1) log Y), a >= 2; the heuristic truth has a = 3.

## 2. Theorem A (tail), proved from (M)
For S >= 6 and X large: sum over p <= X of W_p 1[I_p > S] <= C_1 pi(X)/S, with C_1 depending only on C.
Proof. Take p in (Y, 2Y], Y >= 12. If I_p > S then d_p < N_p/S <= 3Y/S. Put d_p in (2^(j-1), 2^j]; then 2^(j-1) < 3Y/S, so 2^j <= 6Y/S <= Y (S >= 6), and I_p <= N_p/d_p <= 3Y/2^(j-1) = 6Y/2^j. By (M) the number of such p is at most C 4^j/(Y log Y). Hence the contribution of the dyadic block is at most
  sum over j <= j_0 of 12 * (6Y/2^j) * C 4^j/(Y log Y) = (72 C/log Y) sum 2^j <= (72 C/log Y) 2 * 6Y/S = 864 C Y/(S log Y).
Summing over dyadic Y <= X gives <= C_1 X/(S log X). QED.
Empirically (primes <= 10^7, `pr92_weighted_tail_empirical.py`): S * R(S)/pi stays between 0.27 and 0.54 for S = 2..256 and the tail is empty beyond S = 1024, consistent with the 1/S rate.

**Corollary A1 (fractional moments).** For 0 < s < 1: sum_(p<=X) k_p I_p^(1+s) 1[I_p > S] << pi(X) S^(-(1-s)) (same dyadic computation with I^(1+s)); in particular M_s(X) = O(1) for every s < 1 (Addendum 40).
**Corollary A2 (diagonal energy).** sum over active p of d_p^(-2) < infinity: for each dyadic block the number with d_p in (2^(j-1), 2^j] is <= C 4^j/(Y log Y), contributing <= 4C/(Y log Y) per j <= log_2 Y, i.e. <= 4C/Y per block; sum over blocks converges. (Much stronger than (O_eta).)

## 3. Theorem B (upper half of C_prime = C_Haar), proved from (M) and the Haar inputs
Let W^(<=S) = prod over primes ell <= S of the ell-primary part of I_p times 1[U_ell = 0], and f_S = W^(<=S) 1[I^(<=S) <= S] (bounded by S). **Inputs (D)** taken as in the notes (D1-D3 of `KUMMER_ONE_SIDED_LOWER_BOUND_2026-11-28.md`, now with the closed two-primary law of Addenda 44-46): (i) f_S is a class function of finite level on the compositum of the eligibility field with the division fields, so unconditional Chebotarev gives mean_(p<=X) f_S -> E_Haar f_S; (ii) the local factors are independent in the Haar model, E_Haar f_S <= prod_(ell <= S) E_ell with prod E_ell convergent; define C_Haar = lim_S prod_(ell <= S) E_ell.
Claim: limsup_X (1/pi(X)) sum_(p<=X) W_p <= C_Haar.
Proof. If I_p <= S, no prime ell > S divides I_p, so W_p = W_p^(<=S) = f_S(p) (one coordinate; the sum over coordinates is the same statement coordinate by coordinate). Hence sum_(p<=X) W_p <= sum f_S(p) + sum W_p 1[I_p > S]. By (i) and Theorem A, limsup <= E_Haar f_S + C_1/S <= prod_(ell<=S) E_ell + C_1/S. Let S -> infinity. QED.
**Not claimed:** the lower half. liminf >= C_Haar still needs the unweighted odd-window estimate (primes with some ell > L dividing I_p, ell outside the Hecke range) because W also contains the factors 1[U_ell = 0] at large ell; (M) only concerns fully active primes and says nothing about it. So (M) + Theorem B does not give C_prime = C_Haar.

## 4. What (M) would need and why it is out of reach
(M) is a power saving in p over the Minkowski/height count. In lattice terms: of the T^2/2 lattices <(d,0),(-n,1)>, d <= T, at most C T^2/(Y log Y) are realised by primes in (Y, 2Y]. Addendum 47: only the skewed lattices (lambda_1 <= d^beta, beta < 1/2) have an unconditional saving, of the shape T^(4 beta) and not a power of Y; the balanced lattices are a gcd-of-denominators problem for which Vojta-strength bounds (epsilon h) are insufficient. I found no route to (M).

## 5. Not claimed
No proof of (M); no lower half of C_prime = C_Haar; no statement on the odd window, parity or Problem H.
