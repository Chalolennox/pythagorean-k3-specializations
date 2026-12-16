# Two-translation inclusion of opposite-real-sector sign sets; finite-period obstruction to unrestricted inclusion

2026-12-16. Continues 8de66d4. Owner asks to establish an inclusion of positive-sign sets under translations, toward infinitely many jointly positive specializations. New exact finite-period optimal defect theorem and two-translation partial inclusion on the actual full orbit conditional only on specified tail agreement. Executed new fixed-cutoff diagnostic. No all-prime tail agreement proof. Main and PR83 unchanged.

## 1. Unrestricted translation inclusion is obstructed in the finite-period model

Work in density conditional on odd indices. G=sign(d), gamma=dens(G=-1), w=W(E), v=W(V)=G w (no exceptional correction). For any fixed periodic binary predictor S of w, define its companion predictor GS. Write A={S=+1}, B={GS=+1}, alpha=dens(A). For any fixed even shift k let q=dens(S_n=S_(n+k)=+1), d=alpha-q. By periodicity and stationarity, both directed disagreement frequencies are d. Real equidistribution on each fixed residue class makes G at either endpoint independent of the finite pair of S signs. Thus the exact inclusion defects are
 dens(A minus (B-k))= gamma*alpha+(1-2gamma)*d,
 dens(B minus (A-k))= gamma*(1-alpha)+(1-2gamma)*d.
Here B-k={n:n+k in B}. Both lower bounds gamma*alpha and gamma*(1-alpha) are attained by any nonzero even k divisible by the period of S. For 0<alpha<1 neither unrestricted inclusion can hold even modulo density zero for a fixed finite periodic model. This is not an obstruction to the actual nonperiodic full signs. For the full signs and a fixed k, replacing S by w changes each defect by at most twice the upper odd discrepancy dens(w!=S) (bound by a union at the two endpoints). Thus an actual density-zero inclusion would require nontrivial discrepancy from the finite predictor. No uniform approximation is assumed. This clarifies why translation of a suitable subpopulation, not an unrestricted positive-set inclusion, is the more natural goal.

## 2. Explicit two-translation embedding on the opposite-sign sector

Use ell, the 631 clock, negative precisely in n=67,271 mod338. Prior note proved no other included fine clock (169 divides r_p, p<=999983) hits these two phases or their translates by52. The source population is
 C={n=67 or271 mod338 : G_n=-1}.
It has global density gamma/169. On C exactly one family is positive: either w=+1 or v=+1. Partition C into C_E and C_V accordingly.

For T>=26 put K_T=lcm(26, all r<=T with 169 not dividing r); v13(K_T)=1. Select two positive even gaps a_T,b_T, multiples of K_T, with a_T=0 mod338, b_T=52 mod338, and both real displacements in (.48,.52). Existence by CRT and irrational rotation; choose gaps >2 and distinct. The half-rotation enclosure of 9f96ab8 takes every source in C to G=+1 for both destinations. A diagonal choice of thresholds N_T>=exp(max(a_T,b_T)) makes T grow slowly and both gaps <=log N, so prefix loss o(N). All coarse local factors with r<=T freeze across the three vertices, as do the fixed small-prime factors. All other included fine clocks have sign+1 at all vertices. Write w=L_T ell Z on these vertices (the omitted full product Z excludes the 29 known other fine clocks, equal+1 here). Then
 w_(n+a)=w_n Z_n Z_(n+a),
 w_(n+b)=-w_n Z_n Z_(n+b).
 Both destinations have v=w. Define a piecewise translation
 phi(n)=n+a for n in C_E; phi(n)=n+b for n in C_V.
 This is injective for each prefix (source classes 67,271; two destination class pairs 67,271 and119,323, disjoint between branches, and each branch individually a translation). The selected target is jointly positive iff Z_n=Z_phi(n). Source and first destination can overlap in congruence but not in real sign; indeed all triples are mutually vertex-disjoint within each prefix since G_source=-1, G_target=+1 and target class pairs are disjoint.

Thus on any subset of C with selected-edge tail agreement there is an actual injective inclusion into E+ intersect V+. In the finite periodic predictor take T above all included coarse orders, so equality is automatic and the inclusion holds for the entire finite-model C (with the corresponding predictor-positive partition). This is an exact existence claim about suitable, potentially enormous, shifts, not a claim about the practical finite gaps below. In the actual all-prime setting, if e_N counts selected-edge tail failures divided by N then
 #joint-positive up to N /N >= gamma/169 - e_N - o(1).
 A useful alternative that does not require knowing which family is positive at the source: w_(n+a) w_(n+b)=-Z_(n+a)Z_(n+b). Any pair with agreeing target tails has one jointly positive target. This uses the same target-target fine-phase reversal principle as 8de66d4 and is not a new full-tail estimate. Under eventual absence of joint positivity, both targets negative, hence selected-edge disagreement and target-target disagreement on essentially every triple.

The combined variable-gap support theorem applies simultaneously to a,b,|a-b|, with order threshold (1+max(a,b)^2)loglog N (three gap types). Choose gaps so |a-b|!=2, automatically since their difference is52 mod338. Removing o(N) triples makes the large-order raw supports at all three vertices private. That supplies a support-resolved version of the embedding; privacy does not force agreement, and does not imply that all primes are frozen. This is a conditional inclusion, not an unconditional solution of H.

## 3. Actual diagnostic

Executed Python NumPy/Pandas on the existing million-index dataset at the unchanged prime cutoff999983. Rebuilt every original truncated sign from11894 prime-hit rows and checked equality. Selected source ell=-1,G=-1 and both destinations in prefix. Exact integer theta enclosure comparisons certify half-rotation displacements. The other included fine clocks have zero incidences at every vertex. All source/target triples verified disjoint. Results:
 T,a,b,sources,source E+,source V+,assigned E success,assigned V success,assigned total success,either destination positive,both destinations negative,opposite targets
 4,36504,72384,421,128,293,34,204,238,329,92,243
 6,182520,167700,371,112,259,32,187,219,287,84,202.
 Assigned success rates 56.53%,59.03%; either target positive78.15%,77.36%. These are finite-cutoff diagnostics, with only the indicated small orders frozen, not estimates of the actual tail or a complete inclusion. Global odd positive counts in the sample: E 328913, V 316890, joint303687, negative G38429, denominator500000. Executed code archived in code/verify/pr93_sign_set_translation_inclusion.py. Independent review and full CI pending.

The next arithmetic obstacle is full-tail agreement on either the selected edges or the target-target fine-phase pairs. The exact unrestricted-inclusion defect theorem also cautions against extrapolating a perfect inclusion from a finite cutoff.
