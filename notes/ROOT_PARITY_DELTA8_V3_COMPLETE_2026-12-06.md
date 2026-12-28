# Delta8 resolved: no unramified quartic lift and split integral norm sequence (2026-12-06)

Status: observed completed owner Magma V2.30-1 rigorous-default run of code/magma/relative_delta8_quartic_v3.m, seed 2498415055, 78.3s displayed, 77.25s CPU, 64.12MB. Full owner-pasted output archived as data/relative_delta8_quartic_v3_output.txt. This supersedes the unexecuted status of V3 and the unresolved delta8 status of ROOT_PARITY_DELTA8_V3_DESCENT_TO_M_2026-12-06.md. AI-authored interpretation, independent mathematical review pending. No independent rerun of Magma claimed.

## Exact decision

All input, primality, conic, Hensel local-root, fixed M S-class, valuation parity, and local squareclass round-trip checks in the fail-closed driver passed. The 61-prime support contains 9 exceptional primes, 5 free good primes, and 47 fixed-parity good primes, 4 of which require odd twist valuation. The affine twist space has 21 variables. The final augmented 22 x 30 binary matrix has rank 18; its 21-row homogeneous part has rank 17. Thus there is no left-kernel vector with last coordinate one. By the exhaustive dihedral embedding and twist criterion of ROOT_PARITY_DELTA8_DIHEDRAL_LIFT_2026-12-06.md and the descent in ROOT_PARITY_DELTA8_V3_DESCENT_TO_M_2026-12-06.md, the unique nonzero A-character pulled back to B admits no unramified cyclic quartic lift split at S and the real places. Therefore delta8=0, the actual relative norm kernel has 2-rank 2, and the full 2-primary S-class norm sequence splits.

The unrestricted conic over M exists, but its local splitting/ramification restrictions are incompatible globally. In fact the augmented rank is already 18 after exceptional block 8 (norm 529), whereas the full homogeneous rank is only 17. Restricting to the first eight exceptional blocks cannot increase the homogeneous rank. Thus inconsistency is already forced before block 9 or real sign constraints are added (after the good-prime valuation elimination). The printed ranks do not isolate an individual prime as the cause or identify the first inconsistent block. No particular dual obstruction vector was printed.

As an independent dimension consistency check, the homogeneous kernel dimension is 21-17=4, equal to r2(C_B)+1=3+1, as expected for the ordinary genus Kummer space over M. The augmented kernel dimension is also 22-18=4. The rank increase, not just the equality of dimensions, is the decisive certificate.

## Consequences for all 18 independently checked rows

Write C_A,C_B for the 2-primary ordinary S-class groups, R=ker(N:C_B->C_A). Prior results proved C_A is trivial except at translated indices 7 and 8, where C_A=C2. The order-two ramified prime lift already split the sequence at 7P+T; V3 resolves the only outstanding case at 8P+T. Consequently all 18 norm sequences split as finite abelian 2-groups and the integral kernel 2-rank equals the mod-two relative genus rank rho in all 18 rows. This statement is finite, not an orbit-wide splitting theorem.

At 8P+T, C_B is isomorphic to C2 direct sum R_8 with r2(R_8)=2. The previous bound r4(C_B)<=2 still applies, so r4(R_8)<=2. Neither the exponents nor the 4-rank of R_8 are determined by this one-character lifting test. At 7P+T, C_B is C2 direct sum R_7 with r2(R_7)=4 and r4(R_7)<=3, as previously proved. No higher-rank nonzero obstruction delta has been found in this sample.

## Scope

The earlier absence of nontrivial strong ambiguous norm lifts at 8P+T did not establish nonsplitting: the exact test now proves splitting, hence at least one order-two class outside that strong ambiguous prime subgroup has nonzero norm to C_A. In particular the weak ambiguous quotient on the B side is nontrivial at this seed. This is genuinely new higher-class information, not a genus-rank parity law. It does not show that the integral norm sequence splits at all indices, that the 4-rank vanishes, or that infinitely many root numbers are positive. Main, canonical paper and PR83 unchanged.
