# Projective norm sphere and elliptic doubling: exact no-cancellation law (2026-12-08)

AI-authored deduction, independent review pending. Continues ROOT_PARITY_PROJECTIVE_SPHERE_NORM_LAW and uses known overlap results in GEOMETRIC_SIDON. New independent full resultant calculation for the common-inert doubling case, valid for all regular rational Q on J, not just nP, and its projective quotient interpretation. No infinitude/finiteness claim for the unrestricted norm translations.

## 1. Positive rational projective group

Use ratios to third coordinate, so positive rational rays are a group isomorphic to (Q_{>0}*)² under coordinatewise multiplication followed by normalization, denoted odot. Let G be the subgroup of positive rational norms from L=Q(sqrt(-3)); Phi's image on rational directions is the subgroup with both ratios in G. The quotient is the direct sum over inert rational primes p of F2², via parity of the two ratio valuations. For the actual three pairwise coprime squarefree norms, the nonzero p-coordinate is (1,0), (0,1), or (1,1) when p is in N1,N2,N3 respectively. A zero coordinate means that p is not in any of these. Thus the obstruction support of the projective class v(Q) is exactly the eligible inert-prime set B(Q). v=0 iff successful common-field norm translation. This uses the reduced eligible support, not full homogeneous sextic or its multiplicities.

## 2. Independent doubling resultant

Let x=x(Q), Y=x³-2x²+2x, h(x)=D(1-x), x(2Q)=N/D2 with N=(x²-2)² and D2=4Y. Put H2=D2^6 h(N/D2). At a good common hit x and x(2Q) are integral mod p; Y is nonzero because h and Y have resultant supported on 2,3. Thus p divides Res(h,H2). Actual container Python/SymPy expanded H2 (degree24), computed and completely factored the resultant, then separately verified its product and primality of all factors (all <2^64):
 abs Res(h,H2)=62797644024401756790605084920608973921437531450884055105536
 =2^36*19*229*797*7351*12113*363773*609613*9624457993*1386618529213.
Only 797,12113,363773 have p=2 mod3 among good factors. Actual finite-field polynomial gcds are linear. Replayed roots, doubling and Euler characters:
 p | x | x(2Q) | chi(Y) | chi(gamma(t)) | chi(gamma(t2))
 797 | 219 | 219 | - | - | -
 12113 | 4310 | 11629 | + | - | +
 363773 | 363173 | 62923 | + | - | -
Here gamma=2t(1-t²), t=1-x. At 797 no rational Q reduction with that coordinate; at the other two the first point is ineligible. Thus B(Q) intersect B(2Q)=empty for every regular rational Q with Q,2Q not O or excluded degenerate parameters; in particular all nP, n>=2. This result is compatible with the earlier eligible overlap at 609613, which is split in -3 and hence immaterial to the new norm quotient. No need for Kummer or orbit accessibility. Archive GEOMETRIC_SIDON contains a stronger overall eligible overlap theorem; the present certificate independently verifies the inert part only. Observed on 28 December 2026. The [standalone verifier](../code/verify/projective_sphere_doubling_resultant.py) ran in isolation and reproduced the three cases in its [transcript](data/pr92_projective_sphere_doubling_resultant.txt).

## 3. Norm group law

Let s_n=normalized(N1(n),N2(n),N3(n)); write v_n for its class in the projective quotient. Since supports at n and 2n are disjoint, v_n+v_(2n)=0 iff v_n=v_(2n)=0. Equivalently
 s_n odot s_(2n) in image(Phi) iff both s_n and s_(2n) in image(Phi).
 The same iff holds for the projective quotient s_(2n)/s_n, since every class has exponent 2. Indeed their quotient cannot remove a single forbidden prime by cross-cancellation. More generally the number of nonzero inert-prime coordinates of the combined class equals the sum of their counts. This is a dynamical relation with actual doubling of J, not an assertion that s_(2n)=s_n odot s_n or that Phi intertwines real rotations. Equality of projective norm classes at the doubling step forces neutrality of both. For a nonzero v_n the class v_(2n) must differ; a uniform norm-valued multiplier carrying s_n to s_(2n) at every n is impossible.

Fresh BigInt replay of the complete archived rows and their forbidden sets: n=2 versus4 {4241},{4372373}; n=3 versus6 empty,empty; n=4 versus8 {4372373},{55102940955616303821050453}; n=6 versus12 empty,{83,3022285517285783321}. All disjoint, and the only successful pair among these four is 3,6. In particular the successful 6P cannot be doubled to another success; nor does success at 3P and 9P imply success at (3+9)P. At pair 3,6, the combined direction is (6907,42860533277935211047396357,307), each represented explicitly by the earlier coordinate norm witnesses. This is an actual pair generated from two orbit points, not a new single orbit index.

## 4. Extension using archived tripling theorem

GEOMETRIC_SIDON gives Q(n) intersect Q(3n)=empty for the full eligible supports, hence the same no-cancellation equivalence for n,3n conditional on that archived proof. It also gives Q(2n) intersect Q(3n) contained in {109386611}, which is inert in -3; here exceptions cannot simply be erased. Fresh modular EC arithmetic checked p=109386611 prime, order r=54701375=5³*43*10177, exact order by prime-factor checks, and at n=r/5 the order-five subgroup has eligible residues +/-n and no hits at +/-2n. Consequently for n=2r/5 or 3r/5 mod r, 2nP and 3nP are opposite eligible targets (same t, same canonical norm component); this specific prime's projective norm obstruction cancels in their product. The archive R23 completeness is not independently recertified in this turn. If using the archived tripling and R23 certificates, the triple product s_n odot s_(2n) odot s_(3n) is in image(Phi) iff v_n=0 and v_(2n)=v_(3n), each either zero or supported only at the same exceptional prime and component. Thus a triple-product norm equation alone can hide that exceptional obstruction. This is not a new global count.

## 5. Limit

The doubling connection gives an exact equivalence, but no independent proof that its left-hand side occurs infinitely often. It shows why composition by the sphere group cannot repair a forbidden prime when doubling. A positive recurrence theorem still needs control of the actual prime support, e.g. proving infinitely many adjacent dyadic successes or some weaker sufficient condition for single successes. The known pair at 3P and 6P does not propagate to 12P. No root-number reversal or H conclusion. Main and PR83 unchanged.
