# Joint-sign bridge: cubic norm and discriminant reciprocity (2026-12-05)

AI-authored proofs and finite computations; independent review pending. Neutral investigation, neither H^- nor H assumed. Original nP branch. Builds on canonical F.53/F.56, PARITY_RECOVERY_COVERAGE_DIFFERENCE_2026-12-05.md and ELIGIBILITY_ALL_LEVEL_FIBRE_BALANCE_2026-12-05.md. No unrestricted prime-average or root-number periodicity conclusion.

## 1. Bridge identities and previous diagnostic

J:y²=x³−2x²+2x; P=(1,1); t_n=1−x(nP)=u_n/v_n in lowest terms. D(t)=t^6−30t^4−24t²−1, F_n=v_n^6 D(t_n), N_n=|F_n| prime to 6. For p|N_n put chi_p=(2t_n(1−t_n²)/p). W_n=(-1)^(distinct eligible prime count), eps_n=product chi_p^v_p(N_n), the proved period-six (+,+,-,-,-,+) on residues 0..5. Let c_n^+,c_n^- count eligible and ineligible primes of positive even valuation. Z_n=W_n eps_n=lambda(N_n)(-1)^c_n^+=(-1)^omega(N_n)(-1)^c_n^-. All identities remain exact when restricting to p<=B. Odd valuation contributes -1 to Z regardless of eligibility; even positive valuation contributes -1 for eligible, +1 for ineligible. Eligibility flips thus leave odd-valuation factors unchanged. Orthogonality over the four even flips of the three eligibility radicals kills a product of character powers unless the three exponents have identical parity. This is an algebraic-fibre selection rule, not an independence law for actual indices or primes.

Previous executed joint_bridge_diagnostic.py (original source commit 8c7444b7853dcbe34e4cc90f43a46d31e0ddb534, original log 967b3ea6a4f9c572a15391ea79d15f31d9a3fa58) reuses the 30m archive, 24 hashes PASS, 202601 active rows. Run from code/verify with numpy, SymPy, existing jacobi_parity_control.py and modular_parity_dynamics.py:
    python joint_bridge_diagnostic.py parity_cutoff_30m_archive.zip --n 1000000 --start 1000
999001 states, 999000 gap-two centres. Gap-two correlations:
B | distinct | joint | Liouville
---:|---:|---:|---:
200000|.005581582|.006166166|.006302302
1000000|.002154154|.002578579|.002626627
5000000|.001649650|.001653654|.001789790
10000000|.001477477|.001769770|.001885886
30000000|.001185185|.001509510|.001557558
At 30m truncated bridge agrees with truncated Liouville at 1−.001714713 of sampled states; ineligible even-valuation correction frequency .008594586. These are finite-window corrections, not a uniform squarefree estimate. Truncated bridge state means by n mod6: .021741742,.082150150,.022162162,.074294294,.019417301,.079915916. Exact local distinct-support conditional density at n=c mod6 is gcd(r_p,6)/r_p times the number of hit residues congruent to c mod gcd(r_p,6). Product of (1−2 density) under conditional independent-prime model is .0174354321698,.0810211645046,.0145540789096,.0716384947079,.0145540789096,.0810211645046; recomputed directly from the archive. Thus residue modulation is present but does not establish periodicity. Full K(n)=eps_(n−1)eps_(n+1) is + iff 3|n; at 30m observed joint gap alignment with K is .001389389. The predicted log^-4 gap-two decay assumes the full combined coverage has leading coefficient 1, suitable constant convergence and independent-prime model. No inference about full Z. Source/log hashes 03cbccf90a0e766b4a8132125db0bd9ee634b087 and 6bb5669133370cf29707adf645ed907ccd93146b match originals.

## 2. Cubic ideal norm

Write D(t)=g(t²), g(s)=s³−30s²−24s−1. Let K=Q(theta), D(theta)=0, k=Q(s), s=theta². Irreducibility of D is canonical input (F.57(g)); g is irreducible also by rational-root test. Both elements integral. Norm_{K/k}(u−v theta)=u²−v²s and Norm_{k/Q}(u²−v²s)=F. For p away from 2,3,23, p|F implies p not dividing v; the polynomial discriminants give p-integral monogenic order locally, and a prime ideal dividing u−v theta has residue theta=u/v in F_p, hence degree one and is uniquely specified by that root. The same holds for u²−v²s in k, with s=(u/v)². The ideal norm gives exactly the rational multiplicity v_p(F). The prime in k splits in K/k because s is a nonzero square at it; precisely one of the two primes over it divides u−v theta. Thus cubic ideal factor count at good primes equals rational prime factor count with multiplicity (no cancellation from residue degree >1). This places the unknown Liouville factor and reciprocity factors in the same norm framework.

## 3. Exact discriminant reciprocity

disc(g)=452709=3^9*23 with squareclass 69; disc(D)=2^6*3^18*23². At good p|F the cubic has at least one rational root, so Frobenius on its three roots is either identity or a transposition. Its permutation sign is chi_69(p)=(69/p). Thus one rational and one irreducible quadratic factor iff chi_69=-1, all three rational iff +1. Set e=v_23(N), N'=N/23^e, signed F'=F/23^e, and define lambda_+(N')=product_{p|N',chi_69(p)=+1}(-1)^v_p(N). Then
    C_n = (69/N') = product_{p|N',chi_69(p)=-1}(-1)^v_p(N),
    R_n = (-1)^e C_n = (F/3)(F'/23),
    Z_n = R_n lambda_+(N') (-1)^c_n^+.
Here symbols at 3 and 23 are Legendre; (69/N') is Jacobi. For N'=1 use the empty product. Proof of middle identity: 69≡1 mod4 implies (69/N')=(N'/69)=(N'/3)(N'/23); sign F versus N cancels since both 3 and 23 are 3 mod4. Also (23/3)=-1, so removing 23^e at 3 exactly cancels the additional (-1)^e. This is exact for every n in the orbit, without factoring N. It determines the entire transposition-population multiplicity parity and the exceptional-prime Liouville factor from local data. The correction c^+ still involves both populations; this does not determine distinct eligible parity in the transposition population.

The new mechanism is compatible with the all-level eligibility symmetry, since sqrt(69) belongs to the cubic splitting field within R (notation R in ELIGIBILITY_ALL_LEVEL_FIBRE_BALANCE, distinct from the sign R_n here). Thus at fixed levels the signed eligibility mean remains zero even conditioning on the discriminant class. It does not follow that the two cubic splitting populations have equal full prime coverage asymptotically.

## 4. Exact local description and nonperiodicity of R_n

At p=3, P has order 3, and the homogeneous signed sextic symbol is +1 if 3|n and -1 otherwise. When nP=O mod p, v≡0 and u≠0 so F≡u^6 is square; otherwise v is a unit and F=v^6 D(t) has same Legendre symbol as D(t). At p=23 the orbit has order 10. For n mod10=0..9, the symbols of F before stripping powers of 23 are
    +,-,0,+,-,-,-,+,0,-.
Therefore for n not congruent to ±2 mod10, e=0 and R_n is an exact period-30 function on that set. At the two hit classes the normalized unit is required, not the unnormalized zero symbol.

At n=2,12,22 modulo 23² the values t are 133,225,317, and D(t)/23 modulo 23 is 7,20,10; nonzero affine slope 13. The t residue is 18=−5, a simple root of D modulo23 (factor D=(t−5)(t+5)(t²+9)^2 there). Since y of 2P is 8 mod23, coordinate t is etale on that residue disk. The first nonzero slope proves formal parameter of 10P has exact valuation one. Standard good-reduction formal-group logarithm at the odd prime 23 therefore implies for each depth e>=1 a unique root class h_e mod 10*23^(e−1) above n=2 mod10, with all next 23 digits traversing D(t_n)/23^e mod23 bijectively. The primitive denominator factor v_n^6 is a square unit and does not affect its Legendre symbol. At each depth e there are index progressions with exact valuation e and either normalized unit symbol. The replay checks all 23 digits for e=1..5; arbitrary e follows from the formal-group argument, not numerical extrapolation.

In particular R_n is NOT eventually periodic. For any proposed positive period M, take e>v_23(M). Pick two exact-valuation-e next digits above h_e with opposite unit symbols. The resulting congruences mod 10*23^e agree modulo 23^v_23(M) and modulo 10. By CRT each extends to an infinite progression with the same chosen residue modulo the prime-to-23 part of lcm(M,3,10), consistent with h_e mod10. Thus n in the two progressions agree mod M and mod3, but R_n takes opposite signs. Infinitely large representatives contradict eventual M-periodicity. The same reasoning applies to C_n because the valuation e can be held fixed. This is nonperiodicity of a newly isolated factor, NOT of the full bridge: lambda_+(N')(-1)^c^+ may compensate it, exactly as the prior Jacobi law shows compensation across prime populations can occur. The result is neutral on H and H^-.

## 5. New coverage audit

Source code/verify/bridge_cubic_norm.py and original stdout notes/data/bridge_cubic_norm_output.txt. Run from code/verify with archive and earlier helpers:
    python bridge_cubic_norm.py parity_cutoff_30m_archive.zip
Executed in container: all 24 manifest hashes, 202601 active rows, exact orbit counts at 3,23, 5 valuation levels of 23, signed reciprocity checked on exact rational n=1..40 without factoring N. Full source and output blob hashes 96d6e42c973ae1524a93e4440aab134c4ebbf942 and 31d26fd3407b365b9ad630737d2e4da33782d635 match local originals.

Coverage uses sum(e_p+j_p)/r_p, counting both ordinate signs and distinct prime hits, NOT valuation-weighted coverage. The transposition group is class -1, the split cubic class +1. Through 30m: transposition 110103 active primes, eligible mass .266930441529, ineligible .295071131164, total .562001572693 (38.7475320%); split 92497 primes, E .401890396609, J .286527046414, total .688417443023 (47.4633493%); p=23 mass .2 (13.7891187%). The new local factor R_n controls multiplicity parity of the transposition group and p=23, whose DISTINCT coverage together is 52.5366507%. This percentage is a scope indicator, not a proven fraction of distinct-parity cancellation.

BAND | transposition distinct mass share | split cubic distinct mass share
---|---:|---:
200000<p<=30000000|50.0477195%|49.9522805%
1000000<p<=30000000|49.4672835%|50.5327165%
10000000<p<=30000000|50.1867315%|49.8132685%
Above 200k E/J mass by transposition .083612104145/.088817942036, split .086827890474/.085273338260. The split cubic population accounts for roughly half the added coverage; its total Liouville factor and the even-valuation correction are the remaining unknowns of this exact decomposition. No new complete prime scan.

## 6. Further character candidate (symbolic, not a parity reduction)

In the sextic splitting field orient roots a1 a2 a3=1. Over the root field Q(a1), the stabilizer in the documented degree24 sextic Galois group is C2², generated by swapping the remaining two pairs and flipping their signs simultaneously. The first character is the discriminant character. A second character is generated by a2+a3, whose square is 30−a1²+2/a1. For primes with split cubic, its Legendre symbol distinguishes all six sextic roots rational from only two rational roots (outside bad primes), since the other two roots of g have product 1/a1². The full Jacobi symbol of this rational function evaluated at t_n is computable without factoring N; however, restricting that symbol to only the split-cubic primes is not supplied by ordinary reciprocity. The product of the two indicator bits is nonlinear, so the two characters alone do not isolate the identity component's Liouville parity. This is a possible next mechanism, not claimed solved.

## 7. Status

Proofs given pending review; finite computation observed. The source/log from the previous bridge turn and the new cubic norm source/log have been committed, with exact hashes. Independent review of the formal-group and nonperiodicity argument requested. PR83 and canonical paper untouched. No CI or human certification claimed. No inference that periodicity/nonperiodicity of one factor forces the outcome for root numbers.
