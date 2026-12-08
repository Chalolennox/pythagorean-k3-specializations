# All-level simultaneous eligibility-fibre balance (2026-12-05)

AI-authored proof, independent mathematical review pending. Extends ELIGIBILITY_FIBRE_DIVISION_BALANCE_2026-12-05.md. The algebraic inputs are the radical Galois presentation F.5/F.57 of the canonical paper and the rank-13 joint quarter-point witness at p=595873 from the preceding note. No unrestricted arithmetic prime-average or parity-correlation theorem is claimed.

## 1. Notation and precise target

J: y²=x³−2x²+2x; P=(1,1); t=1−x; D(t)=t^6−30t^4−24t²−1. The six coordinates are ±a_i, i=1,2,3, with a_1 a_2 a_3=1. As in the previous note, R is the Galois field of the roots, i=sqrt(−1), sqrt(1±a_i), sqrt(1+a_i²). L=R(g_1,g_2,g_3) with g_i²=2a_i(1−a_i²). H=Gal(L/R) is the even-sign-flip group C2²; the full S3 on the cubic root pairs acts by permutation, hence H is irreducible as a binary S3-module and as a module for a cubic cycle. In particular any normal subgroup of Gal(L/Q) contained in H is either H or the trivial subgroup.

Let N_m be the Galois field obtained from R by adjoining J[m], every m-division point of P and every m-division point of the twelve geometric candidates U. Target: Gal(L N_m/N_m)=H for every positive integer m. Equivalently, all four eligibility flips fix the entire simultaneous noneligibility division data. We may enlarge N_m by extra noneligibility fields in the proof.

## 2. Lift the rank-13 certificate through all 2-powers

Let B=R(J[4], all halves of the candidates); choose one point U_j at each of six distinct coordinates and one half W_j of each. C=B(all quarters of candidates). Then Gal(C L/B) embeds into V=(F2²)^6 ⊕ H, using the translations on halves of W_j and the eligibility bits. The previous certificate supplies an actual subspace of rank 13 in this ambient space of dimension 14; no assumption that the projection of rank 11 exhausts all quarter translations is needed.

For a finite Galois enlargement under consideration choose an order-three lift sigma of a cubic cycle on the three root pairs. Such a lift exists because the subgroup above the cyclic cubic action in the 2-primary tower has 2-group kernel: the radical extension over the sextic splitting field is a 2-extension, the sextic action has a subgroup of order three cycling the pairs, and subsequent torsion and Kummer extensions are 2-extensions. Equivalently take the 3-Sylow subgroup of the preimage of an order-three element of the sextic action. The sextic permutation on six roots has two cycles of length three. The order-three action on 2-power torsion is trivial since the torsion image is a 2-group. On the six translation factors, sigma permutes them with possible signs from the choice of U_j. The signs multiply to +1 on each length-three cycle because sigma³=1; changing basis removes these signs. Modulo two the action is simply two cycles of length three on each of the two torsion coordinates.

The projector e_nt=1−(1+sigma+sigma²)/3 splits the module into invariant and nontrivial summands (3 invertible in the 2-primary coefficient rings). The invariant part of V has dimension four and the nontrivial part dimension ten, of which two are H. The actual subspace Gal(C L/B) is sigma-stable and has codimension at most one. Every nontrivial irreducible F2-representation of C3 has dimension two. Thus the full nontrivial summand lies in the actual image. This conclusion does not require determination of the remaining invariant direction.

Now fix k>=2 and let T=B E, with E=Q(J[2^k], all [2^k]^-1 P). E/Q is a Galois 2-extension (mod-two torsion image has order two, higher linear and affine kernels are 2-groups). Restriction identifies Gal(T/B) with a subgroup of Gal(E/Q). Sigma acts trivially on E, hence conjugates Gal(T/B) trivially. The quotient lost from Gal(C L/B) by adjoining T is Gal((C L) intersect T / B); it is a quotient of Gal(T/B), so sigma acts trivially there too. Consequently the entire nontrivial part of the quarter/eligibility image survives over T.

For any j>=1 choose k>=j+1 and k>=2. Let D_j=T(all [2^j]^-1 W_h, h=1,...,6, L). This is Galois over Q: conjugating W_h gives ±W_h' plus a rational-over-B 2-torsion point, whose 2^j-division points lie in J[2^(j+1)] already in T. It is Galois abelian over T with image M_j inside A_j=(Z/2^j Z)^12 ⊕ H. This uses fixed full 2^j-torsion and all six choices of W_h; all other choices of sign and halves give the same extension because T contains J[2^(j+1)]. Conjugation by sigma acts on translations by the signed permutation of the six U_h, with trivial torsion action: the additive torsion shift in the chosen W_h is removed by a division point already in T and therefore contributes no translation. On H it acts as the irreducible cubic cycle.

Reduction of translations modulo two is restriction to the quarter-point extension, and the H component is unchanged. By the preceding base-change argument, the reduction of M_j contains the full nontrivial summand of A_j/2A_j. Apply the same projector e_nt over Z/2^j Z (including its induced action on the exponent-two H component). Its image on A_j is a direct summand; reduction of this summand is exactly the nontrivial mod-two summand. Hence e_nt M_j surjects onto e_nt A_j / 2 e_nt A_j. Nakayama's lemma for finite 2-primary modules gives e_nt M_j=e_nt A_j. In particular M_j contains (0,h) for every h in H. These elements fix all candidate division points and all of T while realizing every eligibility flip.

This proves the target for all pure 2-power levels, even with enlarged torsion/P base. For levels 1 and 2 use containment in the higher-level fields. No eighth-point splitting-prime search or explicit high-degree number field is required.

## 3. Remove the odd-prime restriction at 23

For arbitrary m, write m=2^k n 23^b with n odd and coprime to 23. Take a sufficiently large finite 2-primary noneligibility field C_2 from section 2 with L intersect C_2=R. Put E_n=Q(J[n], all n-division points of P). As J has good reduction at 23 and n is prime to 23, E_n/Q is unramified there by the finite etale multiplication map on the good model. The argument in section 4 of the preceding note applies with C_2 in place of C: if L were contained in C_2 E_n then H would be a quotient of Gal(C_2 E_n/C_2). Inertia at 23 acts trivially on E_n and hence centralizes this relative group, but an inertia element acts as a transposition on the cubic pairs because disc(s³−30s²−24s−1)=3^9*23. Its conjugation on H is nontrivial. Contradiction. Irreducibility of H shows L intersect (C_2 E_n)=R.

It remains to adjoin E_(23^b)=Q(J[23^b], all [23^b]^-1 P). The mod-23 linear image of J is exactly GL2(F23), by two elementary Frobenius witnesses (both independently point-counted in the audit):
- p=5, #J(F5)=8, trace −2, discriminant of characteristic polynomial 7 modulo 23, a nonsquare. The representation is irreducible.
- p=3313, #J(F3313)=3312, trace 2, determinant 1 modulo 23, repeated eigenvalue 1. As 23 divides 3312 but 23² does not, Frobenius is not the identity on J[23]; it is a nontrivial unipotent.

A nontrivial unipotent in dimension two over F23 fixes one line. By irreducibility there is a conjugate fixing a different line. In a basis of these lines, powers of the two unipotents generate the upper and lower elementary matrices because F23 is the prime field. They generate SL2(F23). The cyclotomic determinant is surjective, so the linear image is GL2(F23). The kernel of reduction of Gal(E_(23^b)/Q) to this linear image is a 23-group (higher torsion congruence and affine translation kernels).

Set M=C_2 E_n. Suppose L subset M E_(23^b). The restriction map identifies Gal(M E_(23^b)/M) with a normal subgroup of Gal(E_(23^b)/Q), and restriction to L is a conjugation-equivariant surjection to H. Any map from this normal subgroup to H kills its 23-primary congruence/translation kernel, so H is a quotient of a normal subgroup N of GL2(F23). Such a subgroup is either scalar or contains SL2(F23): this follows from simplicity of PSL2(F23), perfectness of SL2(F23), and the trivial centralizer of PSL2 in PGL2. In the scalar case conjugation is trivial. In the second case the abelian quotient kills the perfect SL2, so the map factors through determinant and conjugation is again trivial. Therefore the ambient group acts trivially on H, contradicting its nontrivial cubic conjugation. This proves L intersect (M E_(23^b))=R (b=0 needs no argument). The reasoning uses only this mod-23 image, not full odd adelic surjectivity.

After adjoining all odd division points of the candidates (odd part n 23^b), the relative extension has odd degree since all requisite torsion is rational and the translation group is a subgroup of an odd-order finite abelian group. It cannot intersect the degree-four eligibility extension nontrivially. Combining coprime division levels by Bezout produces the required m-division points. Thus Gal(L N_m/N_m)=H for all m. Compactness/restriction compatibility also gives all four flips over the union of the noneligibility fields, since every finite subset is contained in a common finite division level.

## 4. Exact consequence and limitation

For Q_p=J(F_p)/<P>, the finite weight B_m(U)=|Q_p/mQ_p| 1_{[U] in mQ_p} is determined by N_m Frobenius, by the earlier shifted division-point identity. Eligibility sign chi_p(U) is determined by L Frobenius. For every base Frobenius element and every rational candidate U, averaging over H gives zero signed contribution, with its weight unchanged. Hence E_Frob[sum_U chi_p(U) B_m(U) | noneligibility data]=0 for every fixed m. Any conjugation-stable conditioning on this base data retains exact signed mean zero. By fixed-field Chebotarev and partial summation the corresponding fixed-level signed harmonic sums converge (finite bad primes excluded), unconditionally relative to the algebraic inputs.

This is an all-level algebraic mechanism, not an all-cutoff prime-count estimate. The full weight at p is recovered if exp(Q_p)|m. That actual-index condition need not be determined by N_m. Recovering all weights in a given finite archive by choosing m afterwards does not prove cancellation on the selected prime stratum or uniform convergence as m grows. Infinite-tower sign-flip survival is a group-theoretic statement, not a claim about integrability, prime-tail tightness, or cross-prime independence. Neither convergence of the unrestricted coverage difference nor common actual parity-correlation decay nor Problem H is proved here.

## 5. Complete updated coverage audit

Source code/verify/remaining_coverage_audit.py; complete original stdout notes/data/remaining_coverage_audit_output.txt. Run:
    python code/verify/remaining_coverage_audit.py parity_cutoff_30m_archive.zip
All 24 archive manifest hashes, ZIP integrity and 202601 distinct active rows pass. Four ambiguous Hasse index cases resolved by direct finite-field point counts:
(p,r,I,e,j)=(23,10,2,0,2), (547,51,10,2,0), (47309,528,90,2,0), (518981,1188,438,0,2).
No unresolved index. Both mod-23 point counts above replay. The script verifies the nonexceptional common level is prime to every selected prime. Full archive and band above 200000 have 110 distinct nonexceptional reduction indices, maximal 2-primary depth 9, common level
m=140965960028832683331907487233447180800
(127 bits). The finite-level mechanism recovers all 202600 nonexceptional active-prime weights; the remaining p=23 is treated separately with signed mass +0.2. Above 200000 all 200660 active-prime weights are recovered.

For total coverage T=sum(e+j)/r and observed local matched mass P_match=sum 2min(e,j)/r, the audit's scope is (P_match+sum_selected |e−j|/r)/T, selecting all certified indices of specified 2-depth, with or without the prior exclusion 23|I. It is a non-overlapping observed matching plus finite-level algebraic weight recovery diagnostic, NOT a percentage of primes proved to have pointwise balance. Updated percentages after removing index ambiguity and the 23|I restriction:
maximum v2(I) | entire archive (excluding exceptional prime from new scope, not denominator) | 200000<p<=30000000
---:|---:|---:
1 |64.5793833%|65.8461987%
2 |74.3326384%|82.5295968%
3 |84.3370616%|95.5846272%
4 |85.4042764%|97.6636330%
5 |86.0110209%|99.1586214%
6 |86.1793040%|99.8670649%
9 |86.2108813%|100%
The remaining 13.7891187% of cumulative mass is precisely the exceptional p=23 (mass .2); treating it explicitly accounts for the whole finite archive. Actual observed local matched fraction remains 18.46256% cumulative and 21.27229% above 200000; this audit does not convert the rest to local pointwise matches. Signed mass on the nonexceptional cumulative population is −.08722266056114489, plus .2 gives the known cumulative signed difference .11277733943885511. Above 200000 total .3445312749148583, signed .0036512856766927216. Full original log includes all depth/residue-23 strata and largest residual witnesses, also bands above 1m and 10m. The audit replay at archive time is byte-for-byte identical to the original.

## 6. Status and review

Theorem is a proof given, pending independent review of the quarter witness, order-three lifting and conjugation arguments, especially the base change and module action; finite numerical audit is observed/certified within the archive. Source blob 1e900873699d1a78beef5f2b3355463c7e488777 and output blob d371856a5f04d22e9aeb602f672bc9bf924100b5 match local originals. No new full prime scan, no independent human validation or CI claim. Raw scan ZIP remains local as previously documented. No changes to canonical paper or PR83. Analytic priority: uniform weighted prime-tail estimate, not another unrestricted algebraic field search.
