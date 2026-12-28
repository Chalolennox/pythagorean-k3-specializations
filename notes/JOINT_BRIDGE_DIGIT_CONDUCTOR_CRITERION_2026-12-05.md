# Joint bridge: 23-adic digit conductor and calibrated tail criterion (2026-12-05)

AI-authored proof given, independent review pending. Follows JOINT_BRIDGE_THREE_TAIL_CONTROLS_2026-12-05.md. Original nP branch. Conditional reduction, not an estimate proving H or H^-. Related existing order-layer machinery: PROFINITE_599_TORSION_LAYER_RESULTANT_2026-12-05.md, ORDER_SIDE_EXACT_SIEVE_2026-12-04.md, PROBLEM_H_FOURIER_TAILS_2026-12-01.md. The objective is to isolate the conductor of the required tail synchronization, not to repeat an unconditioned prime scan.

## 1. Conditional slice and local digit blindness

Use a frozen progression from the three-tail-controls note, for arbitrary Y>=23, and fix an admissible exact valuation e>=A+1 at 23. Let S be its union of 22 equal-modulus residue classes where the normalized unit is nonzero. Optionally intersect with either real-sign interval of F. On S the sign R=(F/3)(F/23^e /23) is balanced; all small-prime data outside 23 are fixed, as are eps and K0. The known identity is W=eps R K0 U_Y, where U_Y is the product over p>Y of (-1) if the p-adic valuation is odd and d_p=(69/p)=+1, or positive even and chi_p=+1, and +1 otherwise.

Write r_p=ord(P mod p). For p!=23 a local valuation/character factor cut off at valuation k is periodic modulo r_p p^k: good reduction and formal group multiplication give equality of the necessary reductions. This period has 23-adic valuation v23(r_p). Thus for p with v23(r_p)<e, the factor cannot depend on the varying 23-adic digit once all other primary components and the first e-1 digits are fixed. This includes any valuation parity function, not just distinct hits.

For any finite set of such primes their product has conditional mean zero against R, by CRT and the balanced 22 digits. For the unbounded p-adic valuations, first use truncated valuations and let k increase: a given p's high-valuation residue sets decrease to a measure-zero set, since on each relevant p-adic disk the orbit map is a nonconstant analytic function (P nontorsion, formal logarithm of r_p P nonzero, and D nonconstant; simple roots at these good primes). Thus the finite product has the same natural-density cancellation. With the optional real sign condition, use the real rotation equidistribution separately on every residue class before the valuation truncation limit. These are finite-prime-set assertions; no uniform rate in the set is supplied.

## 2. Exact finite-cutoff estimate

For B>=Y define U_{Y,B} as the same product restricted to Y<p<=B, and L_{Y,B,e} as its subproduct over v23(r_p)<e. Let H_{Y,B,e}(n) be the event that at least one prime in Y<p<=B with 23^e|r_p contributes a negative factor to U. Let P_S and E_S mean relative natural densities/averages on the fixed slice. Then

    E_S[R L_{Y,B,e}]=0,
    |E_S[R U_{Y,B}]| <= 2 P_S(H_{Y,B,e})
                       <= 2 sum_{Y<p<=B,23^e|r_p} P_S(local U factor=-1).

The first inequality follows by subtracting L and bounding the magnitude by two on H. The union bound may be weak but is exact. All local terms can be evaluated or bounded by CRT on hit classes; exact valuation corrections use the existing p-adic lifting code. Hasse gives the necessary prime-size threshold p>=(23^(e/2)-1)^2 for high-layer primes, since 23^e<=r_p<=#J(F_p)<=(sqrt(p)+1)^2. This is a conductor partition, not a global tail estimate.

## 3. Sufficient full-parity target, with both limit errors explicit

For the finite index window S intersect [1,X], use conditional empirical averages E_{S,X}, P_{S,X}. For any B=B(X)>=Y the pointwise product decomposition and triangle inequality give

    |E_{S,X}[R U_Y]|
      <= |E_{S,X}[R L_{Y,B,e}]|
         + 2 P_{S,X}(H_{Y,B,e} union {U_B=-1}),

where U_B is the same residual product restricted to p>B. Replacing the union by a sum is a weaker sufficient bound. Under H^- the left side tends to 1 for every fixed slice of positive natural density, because W=-1 eventually and eps K0 is constant. Therefore it suffices to prove the limsup of the right side is strictly below 1 for one fixed slice. A growing-depth version must separately ensure unbounded indices and a nonempty sample; the fixed-slice criterion avoids that extra difficulty. A bound on the finite-B limiting average alone is insufficient; B increasing with X needs control of the low-layer finite-window discrepancy, and the omitted sign must be controlled. Alternatively, a direct bound |E_{S,X} R U_Y|<1-delta along arbitrarily large X suffices without either truncation. No claim these bounds hold.

## 4. Calibrate against genuine reciprocity before attempting a sieve

Define C_{Y,B}=product (69/p)^v over Y<p<=B, and C_Y over all p>Y. On the same exact-e slice C_Y=C0*(-1)^e R. Hence |E_{S,X} R C_Y|=1 identically for nonempty windows. The identical conductor decomposition works for C, with high-layer negative events replaced by odd-valuation transposition primes. In particular the corresponding right-hand side in section 3 is at least 1 for every window. This is a rigorous negative control: any proposed generic uniform argument (depending only on sparseness, size of r_p, finite CRT cancellation or rough order) that also proves a strict bound for C is false. An effective estimate must distinguish the split-cubic-plus-even-valuation U population from the transposition multiplicity population C, or exploit another orbit-specific feature. The known Jacobi/second-character laws provide additional controls. No assumption of independence between prime factors is legitimate here.

## 5. Recommended investigation

Use the archived exact hit classes to tabulate local conditional masses and signed digit correlations for U and C, stratified by v23(r_p), for e=1,2,3 as feasible and with the actual 23-adic lifts. At e=1 use a slice with only 23 fixed, or ensure compatibility with the chosen frozen small-prime pattern; the general arbitrary-cutoff construction may require larger e. Conditional statistics require sufficient observations per digit; use CRT exact densities for finite products where feasible, otherwise report actual finite windows and errors. Include valuation lifting for the odd/even corrections. Do not infer full parity from truncated U or C. The analytic target is a selective bound on the full residual correlation, or the explicit criterion in section 3; a new scan by itself cannot prove it. If no difference from the exact C control is found, deprioritize generic order/Fourier estimates and seek a more structural shared-witness argument.

No numerical run or archive replay in this note. The finite CRT proof uses previously archived formal-group, real equidistribution and bridge identities, subject to their review status. The mathematical reduction is new; the underlying order-layer and valuation machinery is reused. No modification to canonical paper, main or PR83.
