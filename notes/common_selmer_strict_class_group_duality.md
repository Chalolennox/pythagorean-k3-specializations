# Common Selmer descent: separate the everywhere locally unramified class-group term

2026-12-16. Status: Proof given, AI-derived, human review pending. Extends common_selmer_4p_s_class_saturation.md at head f52833b. New general exact sequence and a dual Hilbert-reciprocity certificate at 4P. Observed replay of the previous 4P certificate and new arithmetic. The residual S-class group is not computed, so no assertion of zero reduced common dimension at 4P. No infinite-family result or original absolute-sign conclusion. Main and PR83 untouched.

## 1. General localization kernel and image

Let A be an irreducible cubic field giving the common 2-torsion algebra of M,L. Let Sigma be a finite set of rational primes containing 2 and every bad prime of both curves (and of E if the additional original-curve statement below is wanted). Include every archimedean place in localization. Let H_Sigma be the global norm-square classes whose ideal valuations outside Sigma are even. Put

    G_Sigma = ker(H_Sigma -> direct sum of local norm-square spaces at Sigma and infinity).

A squareclass in G_Sigma defines a quadratic etale algebra over A, unramified at all finite primes and split at every prime above Sigma and all real places. Indeed at odd primes outside Sigma the even valuation condition implies an unramified or split algebra; the entire local class vanishes at all places above Sigma and infinity. Conversely, any such unramified quadratic character corresponds by Kummer theory to a squareclass with even valuations everywhere and square at the stated local places. The absolute rational norm is a square by even valuations, and the sign is positive because the class is square at each real place. Hence it is in the norm-square kernel. Ordinary (not narrow) unramified class field theory identifies this space with

    Hom(Cl(O_{A,Sigma}), F2).

This is a canonical dual description, not a canonical isomorphism with the 2-torsion subgroup itself. Its dimension is g_Sigma=dim Cl(O_{A,Sigma})[2]. The previous exact S-integer dimension formula therefore gives

    dim loc(H_Sigma) = rho + |Sigma_A| - |Sigma|,

INDEPENDENT of the class group. Here rho is the unit rank. The pairing is the sum of Hilbert symbols over factors of the cubic algebra. At odd primes outside Sigma it vanishes on even-valuation classes, and global Hilbert reciprocity gives that loc(H_Sigma) is isotropic. Its dimension is half that of the local norm-square space: each finite odd prime contributes (#factors-1) to half-dimension, the dyadic primes contribute (#factors-1)+[Q2:Q2] (using total cubic degree three and norm split by rational scalars), and infinity contributes (r1-1)/2, where r1 is the number of real embeddings. Thus rho=1+(r1-1)/2 for a cubic field. These dimension statements are not needed for the upper-bound pairing certificate.

## 2. Common Selmer quotient and the dual certificate

Let J be the direct sum of the common local Kummer subspaces of M,L at Sigma and infinity. Outside Sigma both curves have good reduction at odd primes, hence their Kummer spaces equal the unramified norm-square condition. As a result, with C=Sel2(M) intersect Sel2(L),

    0 -> G_Sigma -> C -> loc(H_Sigma) intersect J -> 0

is exact. In particular, if the known global common class c has nonzero localization (as at an odd F valuation), then

    dim(C/<c>) = g_Sigma + dim(loc(H_Sigma) intersect J) - 1.

This separates the two global difficulties exactly: a genuinely unramified strict class-group term and a finite local-image intersection. Both terms on the right after subtracting the known line are nonnegative.

For a useful sufficient finite certificate, take any collection of explicit global witnesses in H_Sigma and let W be the span of their localizations. Hilbert reciprocity gives loc(H_Sigma) contained in W^perp. Consequently, if the pairing matrix J x W has rank dim J - 1, then J intersect W^perp is precisely the known line <loc(c)>, and hence

    C = G_Sigma direct sum <c>,
    C/<c> ~= G_Sigma.

No computation of the class group, full global localization basis, or individual Selmer group is required for this conclusion. The finite certificate does not show G_Sigma=0. Conversely, if the pairing rank is smaller, the test may be inconclusive, not a counterexample to minimal local intersection.

If Sigma also includes every bad prime of E, then G_Sigma is contained in Sel2(E) by the same local argument. For the specializations where c is not in Sel2(E) (proved outside finitely many rational t in four_curve_common_kummer_descent.md), the certificate implies the further exact equality

    Sel2(E) intersect Sel2(M) intersect Sel2(L) = G_Sigma.

This gives a direct characterization of the strict residual contribution within the original descent, not an absolute root-number formula.

## 3. Exact 4P arithmetic

Use all bad primes from the previous local certificate, namely

    Sigma={2,3,5,7,11,13,17,23,31,53,4372373,146767982243}.

All bad primes of E are included too. Signature (1,1) means the real norm-square group is zero. The finite local ambient has dimension 36 and J dimension 14, from the previously verified complete local spaces. The global localization dimension is 18, independent of the unknown class group. At 4P the cubic field maximal order was certified in the preceding note; all power-order index primes are in Sigma. The ten previously archived witnesses have been replayed and their independent quotient masks verified. Enlarge the witness support to Sigma, rather than the earlier smaller S that excluded 5,7,31. Six additional primitive linear elements eta=A+B*alpha were found, with N=N(eta) and S-free norm part a square. The new script verifies the norm and its square part, so N*eta is a global norm-square class with even ideal valuations outside Sigma, by the unique linear prime divisor argument of the earlier note.

    A       B      N                 outside square root     local mask
    -34151  1      -39825022491280   1531                    350564478330
    -6050   1      -220818286150     383                     5581728515198
    -2903   1      -24324836464      7003                    1032222741864
    -2769   1      -21111723360      1                       17611721857423
    -1647   1      -4522064736       113                     23337182057061
    104     1      -324189320        1                       88998690909274

Together the sixteen witnesses have obstruction rank 16 and, including c, their localizations span W of dimension 17. Direct Hilbert pairing verifies W isotropic. For completeness the pairing at an odd fully split prime with coordinates (e,u) (valuation parity and nonsquare unit bit) is the sum of e*v+f*u+chi4(p)*e*f over the three factors. At 2 the code uses (e,u,v) with u the chi4 unit bit and v the chi8 bit; the Hilbert form is u*u'+e*v'+e'*v. At an odd Qp times quadratic-field place the local norm-square space identifies with the quadratic field squareclasses. The restricted pairing is alternating, since (x,x)=(x,-1) and the total norm is square, and nondegenerate, since the norm-square kernel is the orthogonal complement of the scalar diagonal, whose restricted pairing is nondegenerate by odd degree. In its dimension two the unique nondegenerate alternating form is e*v+f*u. Thus no separate arbitrary ramified uniformizer sign is required in this coding.

The observed rank of the J x W pairing is 13, leaving dim(J intersect W^perp)=1. By section2 the localization of every common Selmer class is a multiple of loc(c). Therefore the exact equalities are

    C_4 = G_Sigma direct sum <c_4>,
    dim reduced common Selmer at 4P = g_Sigma,
    Sel2(E_4) intersect C_4 = G_Sigma.

For the last equality c_4 is not in Sel2(E_4) by either odd-F place, and all bad primes of E were included. This supersedes the earlier bound 1+g_S from the smaller support, but does not evaluate g_Sigma. Adding arbitrary extra good primes to Sigma without accounting for the changed local image cannot prove the residual group vanishes: a formerly everywhere-unramified class can acquire a nonzero localized unramified component at the new places, changing J intersection dimension.

## 4. Verification and general boundary

Executed previous 4P certificate and new pr93_common_selmer_4p_dual.py locally using Python standard library; all assertions passed, including the old ten witness masks, new six norms and masks, global isotropy and rank13 pairing. The discovery scan used a C++ primitive linear norm search, A in [-100000,100000], B in [1,800], stripping all Sigma factors, with signed 64-bit norm bound, testing exact square remainder. Replay needs only the six selected witnesses and the earlier certificate. Raw new output archived. No independent class group/Selmer solver, no full CI, human review pending.

General open target: show for infinitely many specializations that the strict unramified quadratic character group splitting at all bad primes vanishes and that the local-image pairing is maximal. The finite-certificate principle separates these tasks; neither recurrence is proved. No absolute sign conclusion follows solely from the common Selmer dimension.
