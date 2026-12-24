# Relative central order and the shared Selmer obstruction: quadratic reduction and 4P bounds

2026-12-17. Status: Proof given, AI-derived, independent review pending. Checked head bc66ae2ff9ab61adcdaaf55401f5a22005cd0965 and read relative_companion_hasse_weil_quotient.md, cubic_companion_simultaneous_selmer_parity.md, common_selmer_strict_class_group_duality.md, common_selmer_4p_s_class_saturation.md, and the 2P individual and 4P local/dual certificates. New exact symplectic/quadratic reduction and observed independent localization pairing replay at 4P. The strict S-class group and the actual analytic central order are NOT computed. No density or Problem H conclusion. Main and PR83 untouched.

## 1. Remove the common global classes before comparing central orders

Let Sigma contain infinity, 2,3 and all bad primes of M,L. Use the norm-square space H_Sigma, its localization X and its strict kernel G as in common_selmer_strict_class_group_duality.md. Let V be the finite direct sum of local norm-square spaces, with its nondegenerate alternating Tate/Hilbert form B; write dim V=2n. X is Lagrangian by the exact class-group cancellation and Hilbert reciprocity. Let A_M,A_L be the direct sums of the local Kummer subspaces of M,L, and J=A_M intersect A_L. Both A_M,A_L are Lagrangian for B. Put delta=n-dim J, C=Sel2(M) intersect Sel2(L), e=dim(X intersect J), g=dim G. The exact localizations give

    dim C=g+e,
    dim Sel2(M)=g+dim(X intersect A_M),
    dim Sel2(L)=g+dim(X intersect A_L).

Thus d_M=dim(Sel2(M)/C)=dim(X intersect A_M)-e, and d_L analogously. In particular the ENTIRE common contribution, not merely the marked point or the strict class-group term, cancels from the finite 2-Selmer dimension difference d_M-d_L. The parity theorem over Q (as used in the existing notes), together with the shared rational 2-torsion dimension, gives

    ord_(s=1) [Lambda(M,s)/Lambda(L,s)] = d_M-d_L (mod 2).

Here ord is a signed integer: negative for a pole. This is a parity identity, NOT an equality of integer analytic orders and finite Selmer dimensions. Even assuming BSD for both curves, the difference of the finite Sha[2] dimensions would have to be subtracted from d_M-d_L; a common 2-torsion representation does not force their equality. The usual finite-2-Selmer versus 2-infinity Selmer parity argument uses the alternating Cassels–Tate pairing on the finite quotient by the divisible subgroup. No BSD is required for the congruence.

## 2. Uniform quadratic reduction and a new dimension budget

By Lagrangianity, J^perp=A_M+A_L. The quotient V'=J^perp/J has dimension 2 delta, with induced nondegenerate alternating form. Write B_M=A_M/J, B_L=A_L/J; these are transverse Lagrangians. The image

    Y=((X intersect J^perp)+J)/J

is Lagrangian of dimension delta. Indeed the rank of X -> J^* under B is dim J-dim(J intersect X^perp)=dim J-e; hence dim(X intersect J^perp)=delta+e, and the kernel of its map to V' is X intersect J of dimension e. Moreover

    Y intersect B_M=(X intersect A_M + J)/J,
    Y intersect B_L=(X intersect A_L + J)/J.

In these expressions X intersect A_M + J means (X intersect A_M)+J. For instance if x in X intersect J^perp maps into B_M then x itself lies in A_M since J is contained in A_M. These intersections have dimensions d_M and d_L. Their sum is direct in Y, giving the uniform budget

    d_M+d_L <= delta.

There is a stronger parity restriction on the missing dimension m=delta-d_M-d_L. Use the quadratic refinement q_M given by the global sum of the theta obstruction forms. The previous theta discrepancy proof gives q_L(x)=q_M(x)+B(c,x), where c is the localization of the common rational class. Since c belongs to J, the refinements agree on J^perp. Both A_M and A_L are therefore q_M-singular there. Also X is q_M-singular by global reciprocity. As q_M vanishes on J, it descends to the split quadratic form on V', vanishing on B_M, B_L and Y. Let K_M=Y intersect B_M, K_L=Y intersect B_L, K=K_M+K_L. Reduce again by K in K^perp/K. The images of B_M intersect K^perp and B_L intersect K^perp, and of Y, are Lagrangians of dimension m. The first two are transverse, and the third intersects each trivially: for example, if a vector of Y lies in (B_M intersect K^perp)+K, subtract its K_L part (already in Y), leaving a vector in Y intersect B_M=K_M. The third image is thus the graph of an isomorphism between the two transverse m-dimensional spaces. Identifying one with the dual of the other by the symplectic form, singularity of the graph says the isomorphism is represented by a nondegenerate alternating bilinear form. Hence m is even.

Consequently

    d_M+d_L+2k=delta,  k>=0 integral;
    |d_M-d_L|<=delta;
    d_M-d_L=delta (mod 2).

The last parity reproduces the previously established M/L relative root-number identity. The new content is the dimension budget and the even mixed component, not a second independent sign equation. This construction holds for every nonsingular specialization with the established common class and local identifications. It does not use a cutoff on prime magnitude or assume the strict class group is zero. At an odd old discriminant valuation the common local images coincide; the local summand of delta is zero, consistent with cancellation of the corresponding Euler factors in the relative L-function. The ordinary local epsilon ratio there is still (2/p), not necessarily one: the Selmer defect signs are a GLOBAL parity comparison, not equality with local root-number ratios place by place.

## 3. A new 4P consequence independent of the missing strict class group

At 4P use precisely Sigma and the cubic field from common_selmer_strict_class_group_duality.md, with t=-561/400. The complete local images have n=18, dim J=14, delta=4. The archived 16 norm-square witnesses plus c have independent localizations spanning W subset X, dim W=17. The previous common pairing rank is 13, so X intersect J=<loc(c)>, e=1. In particular C=G direct sum <c> (as F2 spaces).

I replayed the archived local masks and all 17 global witness localizations using a standalone standard-library script, computing the two NEW pairing ranks:

    pair(A_M,W): rank 15
    pair(A_L,W): rank 14
    pair(J,W):   rank 13.

For a Lagrangian A, W intersect A=W intersect A^perp is the kernel of W -> A^*. Hence its dimension is 17-rank(pair(A,W)). Meanwhile X subset W^perp, so dim(X intersect A)<=dim(A intersect W^perp)=18-rank(pair(A,W)). This gives

    2 <= dim(X intersect A_M) <= 3,
    3 <= dim(X intersect A_L) <= 4.

The common localization is one-dimensional. Since delta=4 and the mixed dimension is even, the only possible pairs of individual localized dimensions are (2,4) and (3,3). In particular the mixed component has dimension ZERO in both cases. Equivalently Y=(Y intersect B_M) direct sum (Y intersect B_L), and the independent dimensions are (d_M,d_L)=(1,3) or (2,2). Thus the finite Selmer dimension difference is -2 or 0, even though neither individual dimension or the common strict term g is known. The full individual dimensions are (g+2,g+4) or (g+3,g+3). Their signs agree, but their common sign is undetermined.

The completed relative quotient at 4P therefore satisfies Q(1+z)=Q(1-z). The central signed order is even, but neither regularity/nonvanishing at the centre nor a zero/pole of order two follows. The dimension difference of -2 or 0 is NOT a prediction of an exact analytic order without further Sha/rank information.

Compare 2P: the archived local tables give delta=3 (one defect at 2 and two at 7), common dimension 1 and individual dimensions 3,2, so d_M=2,d_L=1, mixed component zero, relative central order odd. Thus both 2P and 4P exhibit the exact splitting of the reduced global localization Y, but with different relative parity. This is an observed finite pattern, not a recurrence theorem.

## 4. Missing direction and actual verification

The 4P localization X has dimension 18, so a single further independent genuine H_Sigma localization would decide which pair occurs without a class-group calculation. This is strictly less information than a full global Selmer basis. I tested a wider linear norm search (|A|<=100000, 1<=B<=1000, coprime A,B) with C++ integer arithmetic; 152 candidates eta=A+B alpha with nonzero signed-64-bit norm whose Sigma-free absolute part is a square. All their localizations lay in W. Also tested quadratic elements eta=A+B alpha+C alpha^2, |A|<=20000, |B|<=500, 1<=C<=3, gcd(A,B,C)=1, same norm restriction: 498 square-remainder candidates. For any independent isotropic candidate the additional required outside-Sigma certificate is that at each prime dividing the residual square root the gcd of f and eta modulo p is linear; this guarantees one degree-one ideal and even valuation (order-index primes are all in Sigma). No candidate extended the 17-dimensional W after these tests. Norm square alone is NOT an admissibility certificate for quadratic elements. These are failed discovery searches, not exhaustive class-group or unit calculations.

The archived new replay script uses the previously certified local images as inputs, recomputes the 17 localization masks and pairing ranks, and gives the exact two possibilities. It does not rely on the failed discovery searches. Independent human review, full CI, and an independent Selmer engine are pending.

Next target: certify the missing localization direction at 4P (e.g. a genuine S-unit or a class from the ideal-square exact sequence), or control the even mixed dimension and the allocation d_M,d_L on infinitely many specializations. No theorem that either allocation recurs. Even complete relative Selmer differences do not determine absolute root numbers without the common parity; no new conclusion on original E.
