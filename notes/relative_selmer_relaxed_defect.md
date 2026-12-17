# Relative central parity and the relaxed common Selmer defect

2026-12-17, PR93. Proof given, AI-derived, independent review pending. Inputs: common_selmer_strict_class_group_duality.md, individual_selmer_2p_absolute_signs.md, cubic_companion_simultaneous_selmer_parity.md, four_curve_common_kummer_descent.md, relative_companion_hasse_weil_quotient.md. Checked at d01f41647e83f25d5d7551ef080e3c42ee2560d3. No BSD assumption for parity; no infinite-family sign theorem. Main and PR83 unchanged.

## 1. Exact relaxed Selmer identity

Choose finite Sigma including infinity, 2 and all bad primes of M,L. Work in the finite symplectic localization space V, with A,B the direct sums of M,L Kummer images, W the image of global classes satisfying the common unramified conditions outside Sigma, and G the localization kernel. These are Lagrangians by local Tate duality and the global localization result in common_selmer_strict_class_group_duality.md. Let n=dim V/2, J=A intersect B, d=n-dim J. Define C=Sel2(M) intersect Sel2(L), and Splus as the global group with local conditions A_v+B_v at Sigma and the common unramified conditions elsewhere. Write a=dim Sel2(M)/C and b=dim Sel2(L)/C.

Since A+B=J^perp, localization identifies Splus/G with W intersect J^perp and C/G with W intersect J. If w=dim(W intersect J), the pairing map W -> J^* has rank dim J-w (its transpose has kernel J intersect W^perp=J intersect W). Thus dim(W intersect J^perp)=n-dim J+w=d+w. Subtraction gives
    dim Splus/C = d.
This equality does not require computing G or any ideal class group. The image of Sel2(M)+Sel2(L) modulo C has dimension a+b, so a+b<=d.

## 2. A genuine even-dimensional residual

The quotient Vred=J^perp/J has dimension 2d. Ared=A/J and Bred=B/J are transverse Lagrangians, and Wred=((W intersect J^perp)+J)/J is a Lagrangian of dimension d. Its intersections with Ared and Bred have dimensions a,b: for instance W intersect J^perp with image in A/J means the representative belongs to A, since J subset A. 

Use q=q_M. The theta discrepancy q_L-q_M is the Tate pairing with the common rational class c, whose localization belongs to J. Hence q_M=q_L on J^perp, and q descends to Vred because q(J)=0. All three reduced Lagrangians are totally singular for this same quadratic form, by local and global reciprocity. Therefore the three-Lagrangian parity identity gives a+b=d mod2. Alternatively, after dividing by the isotropic sum of Wred intersect Ared and Wred intersect Bred in its orthogonal complement, the remaining Wred projects isomorphically onto both transverse residual coordinate Lagrangians. It is the graph of an invertible alternating bilinear form (total singularity says its diagonal is zero). The dimension of a nondegenerate alternating form is even. Thus
    d = a+b+2r, r>=0 an integer,
    dim Splus/(Sel2(M)+Sel2(L)) = 2r.
The residual counts mixed local conditions not decomposable into the two individual global Selmer groups. The common class-group kernel cancels exactly from all three dimensions.

## 3. Relative central order

Qhat=Lambda(M,s)/Lambda(L,s) satisfies Qhat(s)=W(M)W(L)Qhat(2-s). By the unconditional 2-parity theorem used in the preceding notes, rational 2-torsion dimensions agree and the sign is (-1)^(a+b)=(-1)^d. Thus ord_1 Qhat=a-b mod2=d mod2. The equality is only modulo 2: neither the ordinary L-function quotient nor these Selmer dimensions determine an integer analytic rank difference without further input. In particular no assertion that the common strict class-group term is recoverable from the relative sign or from a central order parity. Under BSD and finiteness of Sha, the analytic rank difference equals a-b minus the difference of the dimensions of Sha(M)[2] and Sha(L)[2]; that latter difference is even, but can be nonzero. A sign of +1 means even order, not necessarily absence of a central zero or pole.

## 4. Exact applications without new number-field computations

At 2P use the archived individual masks. The 2-adic intersection is {0,130,288,418}, dimension 2, between dimension-three images, so d_2=1. At 7 the two dimension-two images intersect trivially, d_7=2. At 3,5,23,4241 the images coincide, and at infinity and every other good prime they coincide. Thus d=3. The individual dimensions 3,2 and common dimension 1 give a=2,b=1, r=0. It follows that Splus=Sel2(M)+Sel2(L), dim Splus=4. There are no mixed classes beyond the sum at this specialization. The completed quotient is odd about 1. This does not determine the direction of its central zero or pole.

At 4P use the already archived complete local spaces in common_selmer_4p_s_class_saturation.md and the dual certificate in common_selmer_strict_class_group_duality.md: V has dimension 36, J dimension 14 and C=G direct sum <c>. Hence d=18-14=4, W(M)W(L)=+1, and dim Splus=5+g_Sigma, where g_Sigma is the unresolved strict S-class dimension. In particular a+b belongs to {0,2,4}, and both exclusive dimensions are individually <=4, independent of g_Sigma. The relative central order is even even if the residual strict class group is nonzero. The result does not determine the individual signs or a,b at 4P.

Executed direct JS XOR enumeration on archived masks: at 2P dyadic intersection [0,130,288,418], 7 intersection [0], global intersection [0,64], global sum [0,2,64,66,153,155,217,219,293,295,357,359,444,446,508,510] (16 elements). At 4P sum of the twelve archived common local dimensions [3,1,1,0,1,1,1,1,2,1,1,1] is 14. These are actual finite arithmetic checks, not an independent Selmer computation. No new numerical L-values or zero computations, no CI. The unbounded arithmetic target for relative sign infinitude is now odd d_t infinitely often. It cannot be deduced from the fact that the common group is minimal at finitely many t; the global mixed defect or absolute signs remain separate questions.