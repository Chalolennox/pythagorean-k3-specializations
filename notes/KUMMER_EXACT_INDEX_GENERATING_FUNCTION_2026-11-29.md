# Exact generating function of the residual 2-index, conditional on the owner's certificates (2026-11-29)

AI-authored, no human review. Status: **conditional exact result** for the Haar law of I_2 = |coker(g-1 | b)| on the P-affine 2-adic image. It supersedes the descriptive model G** of `KUMMER_INDEX_GENERATING_FUNCTION_2026-11-29.md`. Nothing here is an arithmetic prime-sum statement; the extreme two-primary tail, the odd window (Supp), C_prime = C_Haar = 1 and Problem H are untouched.

## 0. Inputs not re-derived by me (owner's certificates)
(i) |Gamma_3| = 2^8 and the level-16 group Gamma_16 of order 2^13 with its Smith table (`KUMMER_EXACT_AFFINE16_2026-11-29.md`, `KUMMER_LEVEL16_CERTIFICATES_2026-11-29.md`); (ii) |Gamma_5| = 2^18 and |Gamma_6| = 2^23, which come from the index-96 image of the 2-adic representation, H = 4Z_2 e_1 + 8Z_2 e_2 of index 32, and stabilisation at level 64 (earlier owner notes); (iii) the Magma/LMFDB certificates themselves have had no human check. If any of these fails, so does everything below.

## 1. Argument
1. Layers. Lambda_k = {((g-1)/2^k | b/2^k) mod 2} in M_(2x3)(F_2) = F_2^6 with |Gamma_(k+1)|/|Gamma_k| = 2^dim Lambda_k, nested for k >= 2 (squaring). The orders 2^8, 2^13, 2^18, 2^23 give dim Lambda_3 = dim Lambda_4 = dim Lambda_5 = 5 (the (5,5,5) case of Addendum 34), and all three are the trace-zero hyperplane {A_11 + A_22 even}, i.e. the condition det(g) = 1 mod 2^(k+1) on g = 1 + 2^k A (this is the hyperplane that matched the data in Addendum 34; nesting and the explicit Lambda_2 leave no other invariant choice of the right profile, but I only checked this by computer, not by a clean hand proof).
2. Consequence. Gamma_32 = {x mod 32 : x mod 16 in Gamma_16, det g = psi_32(x mod 16) mod 32} and Gamma_64 = {x mod 64 : x mod 32 in Gamma_32, det g = psi_64(x mod 32) mod 64}, with psi_32, psi_64 homomorphisms lifting det (the shape of the cyclotomic characters of zeta_32, zeta_64). `code/verify/pr92_exact_gf_candidates.py` enumerates all psi_32 (4 homomorphisms from Gamma_16 to (Z/32)^x lifting det mod 16) and all psi_64: two psi_32 admit 4 lifts each, two admit none, so there are 8 valid pairs. The level-32 Smith table is identical for all 4 psi_32; the level-64 table is identical for all 8 pairs. So which pair is the true cyclotomic character does not matter for the answer.
3. Level 16 independently rebuilt: `code/verify/pr92_level16_rebuild.py` reproduces the owner's table.

## 2. Level-64 Smith table (rows u = 0..6, columns v = 0..6; v = 6 truncated; total 2^23)
```
[0, 5242880, 524288, 393216, 98304, 24576, 8192]
[0, 1048576, 786432,      0,     0,     0,    0]
[0,       0,  65536, 122880, 30720,  7680, 2560]
[0,       0,      0,  22528,  6912,  1728,  576]
[0,       0,      0,      0,   704,   216,   72]
[0,       0,      0,      0,     0,    22,    9]
[0,       0,      0,      0,     0,     0,    1]
```
(level-32 table: rows [0,163840,16384,12288,3072,1024], [0,32768,24576,0,0,0], [0,0,2048,3840,960,320], [0,0,0,704,216,72], [0,0,0,0,22,9], [0,0,0,0,0,1].)

## 3. The generating function
With the master formula of Addendum 34 (valid because Gamma contains the principal affine kernel at level 64),
G(z) = N(z) / ((4-z)(8-z)),
N(z) = 20z - (3/2)z^2 + (23/8)z^3 - (7/8)z^4 + (15/32)z^5 + (9/256)z^6 - (3/512)z^7 + (17/8192)z^8 - (3/16384)z^9 + (17/262144)z^10 - (3/524288)z^11 + (1/524288)z^12.
Checks (`code/verify/pr92_exact_gf_compare.py`): N(1) = 21 so G(1) = 1; coefficients
p_0..p_12 = 0, 5/8, 3/16, 9/64, 5/256, 9/512, 29/4096, 63/32768, 37/65536, 153/1048576, 41/1048576, 333/33554432, 687/268435456;
for r >= 11: p_r = (177/4)/4^r - 5376/8^r (exact, verified on r = 11..30; false from r = 10 on down).
By the resolution rule of Addendum 34 the values p_r are exact from level n for r < n, so p_3, p_4, p_5 are fixed by levels 16, 32, 64 respectively and the rest come from the master formula with n = 6.
Moments: E[2^r] = G(2) = 5 exactly, i.e. the Haar mean of I_2 is 5; E[r] = G'(1) = 18168799/11010048 = 1.65020...; E[4^r] = infinity (radius of convergence 4).

## 4. Comparison with data (descriptive; 5,761,427 primes 101 <= p <= 1e8)
r = 1..15: all |z| <= 1.9; r = 3: +0.19, 4: -0.50, 5: -1.50, 6: +0.12, 7: +0.80, 8: +0.51, 9: +0.18, 10: -0.28, 11: -0.02, 12: +1.89 (22 observed vs 14.7). Sum of z^2 over r = 1..15 (expected counts > 5): 7.5 on 12 cells. G* gave 67.1 and G** 8.6 over r = 3..14, so the exact G fits at least as well as the descriptive fit that was tuned to the data, with nothing fitted. Empirical E[2^r] = 5.003 vs 5, empirical mean r 1.6499 vs 1.6502. No primes with r >= 16 were seen; G predicts 1.4e-8 of them. Output: `notes/data/pr92_exact_gf_compare_output.txt`.
Difference from G**: p_6 and p_7 agree (29/4096, 63/32768); p_8 is 37/65536 versus G**'s 147/262144, i.e. the digit-1 and digit-2 constraints and the other strata that G** left unrestricted do matter from r = 8 on (1e-5 effect; not separable from G** with the present sample).

## 5. What would still need checking
* Owner: in Magma, confirm |Gamma_32| = 2^18, zeta_32 in the level-16 field and zeta_64 in the level-32 field (the det-lift description), and the level-64 table above, directly from the group rather than from my layer deduction.
* The step "Lambda_3 = Lambda_4 = Lambda_5 = trace-zero hyperplane" should get a short human-checkable proof.
* Independent human verification of the Magma/LMFDB inputs of Section 0.
* This is a law of the 2-adic image. Turning it into a statement about primes needs the arithmetic input already isolated in earlier notes (Chebotarev at fixed level, plus the unproved extreme-tail and odd-window estimates). The owner's PARI harmonic run is separate and I did not rerun it.
