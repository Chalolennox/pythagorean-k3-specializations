# Exact local reflection balance and common transition law (2026-12-05)

AI-authored proof, independent mathematical review pending. Original nP branch of J:y²=x³−2x²+2x, P=(1,1), t=1−x. Follow-up to COVERAGE_FIXED_LEVEL_EQUALITY_2026-12-05.md and PARITY_RECOVERY_COVERAGE_DIFFERENCE_2026-12-05.md. The goal is a curve-specific local explanation for similar finite-prime decay, not a proof of unrestricted asymptotics or Problem H.

## 1. Exact local theorem

Let p>=5 be prime, p=7 mod12, and I_p=#J(F_p)/ord_p(P)=2. Write r=ord_p(P). Let E_p,J_p be the index classes modulo r where the primitive sextic vanishes and the eligibility character chi=(2t(1−t²)/p) is +1,-1 respectively. Write e_p=|E_p| and j_p=|J_p| (counts, not densities). Then e_p=j_p, exactly, for every such prime, independently of the cutoff.

Proof. The sextic D(t)=t^6−30t^4−24t²−1 is even; its roots have t(1−t²)(1+t²) nonzero for p>=5, since evaluating at t=0, ±1 or t²=−1 gives nonzero values (−1, −54, −8). Polynomial reduction establishes
    [t(26+29t²−t^4)]² = 27(t^4−1) mod D(t).
For each root, ( (1−t²)(1+t²) / p ) = (−3/p). The standard rational 2-isogeny descent on J identifies the kernel of the square-class homomorphism alpha (alpha(O)=1, alpha((0,0))=2, alpha((x,y))=x otherwise) with the image of the dual isogeny. That image has index two, since the dual isogeny has a rational kernel of order two and the two isogenous curves have equal finite-field cardinality. It contains P, hence when I_p=2 it equals <P>. An accessible candidate has x=1−t a nonzero square and y²=(1−t)(1+t²), so 1+t² is a square. For p=7 mod12, (−3/p)=+1, so 1−t² and consequently 1+t are squares. The reflected coordinate x'=1+t gives two rational ordinates by y'^2=(1+t)(1+t²), and both points are in the index-two subgroup. Since p=3 mod4, gamma(−t)=−gamma(t) reverses chi. The reflection is an involution on root coordinates with no fixed point and pairs two accessible points of either sign with two of the other. Thus e_p=j_p. This proof does not require a canonical bijection of the individual ordinates or a common shift of indices. It need not extend to I_p>2.

## 2. Common local transition factors

By F.57(g), D_geo intersect (D_geo+kP) is empty over Qbar for every fixed nonzero k, where D_geo denotes the twelve points, not the polynomial. Outside a finite exceptional set depending on k, the corresponding reductions remain disjoint (also exclude bad reduction and denominator primes of kP). This is an all-candidate assertion. For uniform n modulo r and outside these exceptions, gap-k forcing signs A_p,V_p from distinct prime counts at n,n+k have joint probabilities
    (++):1−2(e_p+j_p)/r; (−+):2e_p/r; (+−):2j_p/r; (−−):0.
The last zero uses both disjoint eligibility classes at the same endpoint and the all-candidate gap disjointness. Thus local means are 1−4e_p/r and 1−4j_p/r. For Jacobi parity counted with multiplicities, use the actual odd-valuation local density on its (possibly lifted) period or p-adic orbit; support exclusion still holds.

In the independent-prime model, for any fixed gaps k,l, once B exceeds their finite exceptional sets the subsequent prime factors of each distinct-prime correlation product are identical. The ratio is constant provided the relevant denominator is nonzero (if a later common factor vanishes, use cross multiplication, not division). This is a statement about model products, not actual cross-prime independence or actual correlation ratios.

For gap two the full resultant F.57(f) has candidate prime factors >=5: 47,947,18637,36997,2325076196570957. None is 7 mod12, so the local reflection theorem gives identical distinct-prime gap-two factors at every prime in its subclass. In addition, suppose p in this subclass is nondegenerate: D has simple reduction roots and [r]P has formal group parameter of valuation exactly one. Each local hit class has one lift among p choices at the next level, then one lift at each higher level by the linear term of the formal group orbit and the unit derivative of the sextic in a local coordinate. The coordinate t is etale at each candidate since the ordinate is nonzero. In uniform p-adic index measure conditional on a hit, the probabilities of valuation >=k are p^{-(k−1)} for k>=1. The density with odd valuation is p/(p+1) times the distinct hit density. Hence C_J,p−C_E,p=4e_p/[r(p+1)]=O(p^−2) (r=#J(F_p)/2 and e_p<=12). The sum of these differences on the nondegenerate subclass converges absolutely. No claim that degenerate primes are negligible, or that these mean differences alone imply convergence of ratios of actual parity correlations.

## 3. Numerical archive replay

Source code/verify/local_reflection_balance.py; original stdout notes/data/local_reflection_balance_output.txt.
    python code/verify/local_reflection_balance.py parity_cutoff_30m_archive.zip
All 24 manifest hashes and ZIP integrity pass; 202601 unique active records. Actual index 2 is certified by the unique multiple of r in the Hasse interval, not by an approximation p/r. The replay matches original stdout byte for byte. Results:
B | certified active primes | eligible classes | ineligible classes | share of combined coverage
---:|---:|---:|---:|---:
200000 |289|606|606|.147778009
1000000 |1308|2746|2746|.146950058
5000000 |5867|12414|12414|.146620121
10000000 |11223|23806|23806|.146485812
30000000 |31080|66078|66078|.146190047
All selected records satisfy equality. Final equal masses .106018411767 each. In the band 200001..30000000: 30791 certified active primes, 65472 classes each, equal masses .024305467562, share .141092953. The other 85.381% of cumulative coverage is not explained by this particular theorem. Exact residue/index strata in the log. No independent rescan of all primes.

## 4. Previous all-population gap check and character obstruction, now reproducible

Source code/verify/local_gap_and_character_witness.py; stdout notes/data/local_gap_and_character_witness_output.txt. Run with same ZIP and existing modular_parity_dynamics.py, SymPy. Replayed union E_p union J_p from every active row, with archive hash checks:
gap 1:13085561
gap 2:none
gap 3:none
gap 4:23,83,823,2141,4241
gap 5:8849
gap 6:23,307,7743563
gap 12:631,757,1601,2549,6907
These lists are exhaustive within the archived scan, not beyond it. Script also verifies the sextic identity exactly.

Independent finite-field witness p=320521 (prime): all six distinct roots t=[13047,108312,133992,186529,212209,307474], each has nonzero square ordinate radicand and chi=+1. All twelve geometric candidate points and the square roots of gamma at them reduce rationally. The prime splits completely in the normal closure generated by those candidates and eligibility radicals (good unramified prime); direct polynomial root enumeration and independent BSGS confirm r=13318 and accessible indices {1572,11746}. Therefore at identity Frobenius of this field an accessible candidate has root sign −chi=−1. An ordinary multiplicative character of this same Galois group must take +1 at identity. This rules out representing −chi on accessible reductions by such a character of that field alone. It does not rule out other extensions, norms, non-character class functions or orbit-specific global identities. This does not conflict with the true Jacobi reciprocity formula.

## 5. Assessment

The local theorem gives an exact, cutoff-independent source of equal coverage and local model factors for a substantial observed subclass. Together with fixed-level Galois–Kummer mean cancellation, this is a plausible structural explanation for the similar observed decay, not a proof of common unrestricted asymptotics. The remaining accessibility classes and uniform analytic tail estimates are open, as are actual cross-prime parity dependence and global recovery. No claim that similar decay implies synchronization or excludes eventual negative root numbers. Raw hit-class ZIP remains in the conversation archive, with reproduction/checksums in PARITY_CUTOFF_30M_2026-12-05.md. All four source/log Git blob hashes verified against local originals. Independent human review and CI not claimed. PR83 and canonical paper unchanged.
