# Exact 23-adic digit comparison through 30 million (2026-12-05)

AI-authored computational observation and finite-cutoff deduction; independent human review pending. Follows JOINT_BRIDGE_DIGIT_CONDUCTOR_CRITERION_2026-12-05.md. Original nP branch only; no new large prime scan or assertion about H/H^-.

## Reproduction and sample

Recovered the actual parity_cutoff_30m_archive.zip from the conversation file library. SHA256 5ac83efc1665262be2463ad3d1f8f03f02fd158355023d5f85590d61fb04f532 matches the earlier archive note. All 24 manifest hashes and ZIP integrity passed; 202601 unique active prime rows, only p=23 active at p<=23. Completeness is inherited from the original scan, not a new independent scan. From code/verify, run:

    python bridge_digit_compare.py parity_cutoff_30m_archive.zip 2000 5

Dependencies numpy, sympy, existing jacobi_parity_control.py and modular_parity_dynamics.py. Actual run 27.767 seconds. For e=1..5 use n=n0+stride*k, 0<=k<46000, excluding the 2000 zero-digit positions. Exact normalized D(t)/23^e unit digits are a permutation of F23 over each 23 consecutive k. Hence 44000 indices per depth, 2000 per nonzero digit, 220000 total. All n=2 mod30, so R=−Legendre(normalized unit,23) and full C=(-1)^e R. The primitive denominator is a unit square. This is not the general frozen-small-prime/real-sign slice; only 23 and n mod30 are fixed. The sample starts/strides are (2,30),(32,690),(14522,15870),(204962,365010),(3125042,8395230).

Let C_B be the truncated discriminant character product (transposition odd valuations); U_B the truncated remaining bridge (split cubic odd valuations or eligible positive even valuation). Split eligible factors are always negative in U, so they need not be valuation tested. Every other active factor in the sample is evaluated via modular division polynomials at p^2, with direct higher valuation checks when needed. At final cutoff across all depths: 181644 required valuation checks, 76 hits of valuation >=2, zero >=3 among the checked hits (not a claim about skipped split eligible valuations). The script uses exact CRT intersections with archived index classes; no huge rational orbit values are formed or factored. Data reported at B=200k,1m,5m,30m. Distinct masses are sums of conditional hit densities (not union probabilities), computed by gcd congruence formula, with floating summation. The high negative union is an observed sample proportion.

## Main results at B=30m

e | high C candidates | high split candidates | compatible C | compatible split | high C mass | high split mass | high eligible C mass
---|---:|---:|---:|---:|---:|---:|---:
1|4834|4146|2690|2417|.0237425220468815|.0140156072677208|.0072626045989686
2|183|185|7|16|.0001679984519778|.0002092134018792|.00008977356679938782
3|7|11|0|0|0|0|0
4|0|3|0|0|0|0|0
5|0|0|0|0|0|0|0

Here high means 23^e divides r_p; compatible means at least one hit class intersects one of the 22 nonzero-digit progressions. Thus zero at e=3,4,5 is an exact finite archive statement rather than sampling noise. On each such slice, the limiting conditional correlations of both finite products with R vanish exactly by the previous finite CRT lemma. The finite-sample low-order correlation need not be exactly zero.

e | corr(R,C_B) | corr(R,U_B) | corr(R,C_high) | corr(R,U_high) | observed negative high union C | observed negative high union U
---|---:|---:|---:|---:|---:|---:
1|.008545455|.006272727|.018818182|-.000863636|.023181818|.014022727
2|-.003090909|-.000181818|-.000136364|-.000045455|.000159091|.000204545
3|.005272727|.004681818|0|0|0|0
4|-.001500000|.003090909|0|0|0|0
5|-.006318182|-.001409091|0|0|0|0

Correlation here means mean product, not Pearson coefficient. R is balanced exactly in sample. At e=1 the C high factor has a small positive correlation, opposite to full C's correlation −1; U high is near zero. The two populations cannot be distinguished by the collapse of high-layer coverage. At e=1 conditional C high distinct mass is uneven over individual digits: digit 2 alone .221416 approximately (R=-1), vs average .0237425. No significance or independent-sampling inference is made. See detailed CSV for all digits and cutoffs.

## Interpretation

The exact full C control has correlation (-1)^e with R. The full omitted C sign therefore has sample mean (-1)^e corr(R,C_B), essentially zero at all tested depths, while its dependence on observed C_B and R is exact. For depths 3–5, known synchronization must be recovered globally despite no digit-sensitive prime in this finite archive. Consequently a generic high-order sparsity/finite CRT argument for a uniform full-product bound would fail even for the known control. At a finite cutoff the conditional natural-density bound for C is 2 times its high distinct mass; for U it is 2 times (high split distinct mass + high eligible-transposition distinct mass), which overcounts eligible transposition factors whose valuation is odd. Both are exactly zero at depths 3–5. Nothing is established about omitted signs beyond B or full U.

The next meaningful comparison is to locate the first compatible high-layer primes beyond 30m, or study algebraic differences between cubic populations (not merely further finite cutoff decay). Exact high-layer exclusions do not imply absence of synchronization in the full product because no uniformity of index and prime-cutoff limits has been established.

## Provenance

Original executed source SHA256 bfabcbae95443b78f756811213e259a68482ed60927afb6490e86706f047cab5. Original summary CSV SHA256 561a58fa386d99bbb5e976fe6b72bed206164052cc93c2f1fd94bd76758b47f4; digit detail CSV 7dc87acda40658a40499a9517479491d0cffd399d649b3862877115df906c5dc; original stdout dd05eb01fde1ce25cbb08d846d2d11b8ce83750c46a0a45f5c10d0a6cb340018. The original script, CSVs, stdout and helpers are provided in digit_comparison_replay.zip in the conversation, separate from the 30m input archive. CSV text archived in Git with normalized line endings; the original file hashes refer to the local byte snapshots. No human/CI certification. Main, canonical paper and PR83 untouched.
