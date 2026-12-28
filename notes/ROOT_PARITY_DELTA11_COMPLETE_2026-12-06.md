# Delta11 completed: all 21 factored small-index members have zero norm-lifting defect (2026-12-06)

Owner Magma V2.30-1 completed the rigorous restart script code/magma/relative_delta11_quartic_resume.m, seed 1779711119, wall 87.7 s, CPU 86.339 s, peak memory 64.12 MB. Full reported output archived in notes/data/delta11_quartic_resume_output.txt (unchanged input and saved coordinates taken from preceding checkpoint transcript). No independent Magma rerun claimed.

## Exact decision

All six rigorous primality checks, target K genus rank 2, strong ambiguous image rank 1, global dihedral obstruction, exact conic, good valuation conditions and nine Hensel targets passed. Fixed M S-class triviality verified in rigorous default mode. The final affine matrix has 26 rows and 30 columns. Homogeneous rank 19, augmented rank 20. No permissible unramified cyclic quartic lift of the remaining character exists. The previously known nonzero strong ambiguous norm direction already obstructs the other character direction. The exhaustive criterion established in the Delta8/Delta11 notes therefore gives delta11=0.

The independently computed source genus rank is 25-19-1=5. With elementary target C_A=C2^2 and surjective norm, the rank equality r2(R)=5-2=3 follows, and the norm sequence splits as finite abelian groups: C_B is isomorphic to C2^2 direct sum R, with r2(R)=3. The computation determines no higher exponents of R.

The norm image of the strong ambiguous subgroup has rank 1, whereas the actual order-two norm image has rank 2. Hence weak ambiguous classes supply at least one additional independent norm direction. This is a second concrete occurrence of that mechanism, following 8P+T; it is not a universal compensation theorem. The augmented rank already reaches 20 at exceptional block 8, so incompatibility arises before the ninth block and real constraints (homogeneous rank cannot exceed its final value 19). No individual obstruction column has been isolated.

## Completed finite frequency study

Supersedes the unresolved entry in ROOT_PARITY_DELTA_FREQUENCY_EXTENSION_2026-12-06.md. Of the 21 sampled completely factored orbit members, all 21 now have certified delta=0: 16 have trivial target 2-primary group and five nontrivial targets (7P+T, 8P+T, 10P+T, 11P+T, 12P) have elementary targets and split norm sequences. No outstanding primality qualification. These observations apply only to this factorization-selected sample and must not be interpreted as asymptotic density.

Universal vanishing is already refuted by ROOT_PARITY_DELTA_INERT_CRT_COUNTEREXAMPLE_2026-12-06.md, with an explicit infinite progression on which delta>=6. The completed finite dataset is compatible with that theorem. No new evidence for eventual parity variation of the root number follows from this test. It closes the finite higher-class-group study, not Problem H. See GENUS_LEVEL_REDUCTION_AND_ROLE_OF_DELTA_2026-12-06.md for why delta is unnecessary in the genus-level root number identity. No change to main, canonical paper or PR83. Mathematical interpretation remains subject to independent review.
