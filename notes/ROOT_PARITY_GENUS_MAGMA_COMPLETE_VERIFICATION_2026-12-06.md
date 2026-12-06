# Complete independent Magma genus verification, both branches n=1..9 (2026-12-06)

Status: **18/18 distinct rows PASS in rigorous mode** (owner-provided Magma V2.30-1 transcripts). AI-authored interpretation and integer replay, independent mathematical review pending. This completes the computational verification requested after ROOT_PARITY_GENUS_MAGMA_PARTIAL_VERIFICATION_2026-12-06.md. No new Problem H theorem or parity distribution theorem.

## Execution provenance

Run V3 (seed 1779807998): first nine distinct rows, truncated during branch 2 n=5; archive notes/data/genus_independent_magma_v3_partial.txt and .csv. Run V4 (seed 2498446876): both branches n=5..9, 139.5 s displayed / 138.189 s CPU / 64.12 MB, all ten rows and final PASS printed. Fixed field proof repeated, rigorous mode, no GRH assumption. Local-map preflight passed. The repeated branch 1 n=5 CSV row agrees exactly. V4 uses the same mathematical calculations as V3, with reduced verbosity and first index 5. Direct varying ideal-class-group option was disabled (0 direct rows); specialized ranks were evaluated by class-field character enumeration, not direct ideal relation matrices and not by inference from Chevalley's identity. Unit norm indices were evaluated by independent Hilbert-symbol matrices. Factor products and rigorous primality passed in every completed row. Root number comparison is with local root-number formula, not a new analytic L-function computation. The V4 transcript was provided as chat text; the ten CSV rows and terminal markers are transcribed here, not described as a complete raw log.

## Fixed field foundation

K degree 6, discriminant 24681024, ordinary class group C2, S-class group trivial, S-unit squareclass dimension 11. M degree 12, discriminant -22455814189863665664, ordinary class group C2 x C2, S-class group trivial, S'-unit squareclass dimension 16. S and S' above 2,3,23. Both class-group proofs unconditional.

## Independent arithmetic replay

Combined CSV contains 18 unique rows. Checked each row's rA+uK=tauK+aK-1, rB+uM=tauM+aM-1, deltaA=aM-aK, rB>=rA, W_algebra=W_local=f*(-1)^(rB-rA+uM-uK-deltaA+cEven), cEven=0. All passed. Cross-checked rA and uK with independent Python dataset independent_A_and_units.csv in all 18 rows. Rigorous Magma primality resolves the PRP qualifications for these 18 rows.

Original branch: rA all zero; rB=(1,1,1,0,2,1,1,1,3); uK=(4,6,4,5,8,7,6,7,8); uM=(5,9,5,7,8,9,7,10,7). Translated branch: rA=(0,0,0,0,0,0,1,1,0); rB=(2,0,3,2,1,2,5,3,3); uK=(6,4,8,6,4,7,10,7,9); uM=(5,4,8,7,5,8,10,7,10). W positive at original indices 1,6,7,9 and translated indices 2,7,9; 7/18 overall, excluding initial indices 6/16. The nP index 1 corresponds to t=0 and is not a rank-jump inference.

## Interpretation

The exact genus-theoretic representation W=f*(-1)^(rho+Delta_u-Delta_a+cEven), rho=rB-rA, now has independent computational verification of all four rank terms throughout the requested finite range. This does not prove independence of terms, periodicity, or the distribution of the relative ranks. Both corrected rank sums equal their ramification expressions by genus theory, so the representation does not by itself add an independent constraint on eligible-prime parity. The next theoretical target is a non-tautological orbit-specific restriction on relative class characters and unit obstruction ranks; a proof of eventual parity or infinitely many positive signs remains open. The even-valuation correction remains necessary outside this range.

No changes to main, canonical paper, or PR83.
