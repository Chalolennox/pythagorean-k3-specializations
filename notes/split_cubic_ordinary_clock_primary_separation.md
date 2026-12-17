# Split-cubic versus ordinary division clocks: exact primary exclusion and a quantitative separation test

2026-12-17. Status: Proof given, AI-derived; independent review pending. Checked PR93 head 512234c9aa09c3818f58f896d3dd2de6ca3cbf92, relative_selmer_division_clock_zeta.md, nodal_companion_split_cubic_clock.md, nodal_companion_first_split_pair_zeta_identity.md and canonical data/factorizations.json. Original nP branch. No full-tail or infinitude theorem. Main and PR83 untouched.

## 1. The direct product identity is false

Write S(n)=Lambda_2(n)Lambda_3(n), where Lambda_i counts multiplicities of the two split-cubic populations outside 2,3,23. Write Q(n)=A(n-1)A(n+1)B(n)C(2n)C(n) for the relative Selmer coordinate product (not the full relative sign). All signs are +/-1.

Exact replay using the signed EDS, archived complete F factorizations (reuse primality certificates, do not claim new primality proofs), and Euler characters gives
    n      Lambda2 Lambda3 S     Q (where independently factored)
    2       +       +      +     +
    3       -       -      +     +
    4       +       +      +     +
    5       +       -      -     +
    6       -       +      -     +
    7       +       -      -     +
    8       +       +      +     -
    9       -       -      +     +
    12      +       +      +     not computed
The F values were reconstructed and checked against the archived products including p23, which is omitted from S. The coordinate signs were independently evaluated using exact SymPy factorint and Legendre symbols on |u|, sqrt(v), sqrt(b), for n=2..9. In particular S=Q and S=-Q are both false even restricted to odd indices. These examples alone do not rule out a further arithmetic correction or a period-30 multiplier.

## 2. All-order primary exclusion (new)

For any odd prime q, consider integer indices with n mod q outside {0,1,-1}. For p>=5 with q|r_p, the ordinary coordinate conditions are:
    p|u iff r_p|(n-1) or r_p|(n+1);
    p|v iff r_p|n;
    p|b iff r_p|2n, r_p does not divide n, [r_p/2]P != T (with r_p even).
All three are impossible, since q is odd. Thus on these indices every ordinary division factor with q-divisible order is identically +1, regardless of p, r_p or formal depth. The extra valuation digit in A(n+-1) has modulus r_p p^j; when q divides this modulus because p=q it also vanishes, since q does not divide n+-1. This applies to the full actual product, not only a finite cutoff.

In contrast a split-cubic hit has a general residue h mod r_p, not necessarily 0,+-1 or r_p/2. If q|r_p and h mod q is outside {0,+-1}, it can occur precisely in the region in which all q-divisible-order coordinate clocks vanish. In that region the only coordinate factors that remain have q-free periods (or factors already identically +1). In a finite collection they can be approximated in density by q-free periodic functions: truncate the p-adic valuation digit at depth j, with discrepancy at multiples r_p p^j (for p!=q); the other factors are already periodic. On fixed cells this approximation converges, or one can use the exact index valuation correction tail bound in the preceding relative note.

This is NOT a claim that the full product Q has a q-free profinite limit. Even though each integer value is a finite product, an unbounded primitive-order parity product need not be approximable in natural density by finite collections. The new exclusion is exact at the integer level; the distributional conclusion below requires finite products or an explicit approximation hypothesis.

## 3. Apply to the existing 17-primary split-pair clock

Reuse A={n=163 mod510}, B={n=463 mod510}. They have n mod30=13 and n mod17=10 and 4 respectively, so both lie outside {0,+-1} modulo17. Every ordinary coordinate clock with 17-divisible order is absent on BOTH cells, even at arbitrarily large orders. This contrasts with p=547 in P2, r_p=51, discriminant hits n=10,41 mod51. It hits A and not B.

For the weighted product S (without the eligible even correction), need odd valuation at A. Exact EDS recurrence modulo 547^2 gives w_51=262560=547*480 mod 547^2, with no earlier positive index <=50 having w_n=0 mod547, so the lift is regular. For t_n=w_(n-1)w_(n+1)/w_n^2 computed modulo 547^2, D(t_n)/547 mod547 at n=163+510j is
    25+421j mod547.
Checked j=0,1,2 by direct modular recurrence: 25,446,320. The affine formal-group lift law applies because w_n is a unit on A, 510=10*51, s_p=1 and p does not divide10. The unique square-hit index is j=74 mod547, n=37903 mod278970. Direct check gives D(t_37903)=0 mod547^2 and D(t_38413)=230287 mod547^2. At n=463, t mod547=495 and D(t) mod547^2=20343, nonzero mod547. Hence on A the weighted p547 factor is -1 except possibly on relative density 1/547; on B it is always +1. For the original reduced bridge including eligible even corrections the p547 factor is -1 on all of A, as it is eligible. No new large-prime scan.

## 4. Quantitative finite-model separation from any fixed ordinary division model

Let S_Y be the split-cubic multiplicity product through Y=999983, exactly the archived raw-hit cutoff (both split components, eligible AND ineligible). Let Q_f be the product of ANY fixed finite selection of ordinary coordinate prime factors, with their true valuation dependence, including or omitting p547. On A,B all q-primary coordinate factors disappear by section2. Split factors with 17-free order have periods approximable by r_p p^j with 17-free modulus, since p=17 has no D root. Thus the joint product of all these q-free factors, including Q_f, has identical limiting conditional means on A,B by CRT and finite approximation. The 547 seed flips between A and B outside the 1/547 exceptional square cylinder.

For all other 17-interacting split factors in S_Y, the previously certified raw-hit incidence sum on the two cells is <0.011821169. This bound applies to the weighted factors because they can differ from +1 only at a raw hit. It is a union bound, not independence. Define e_A,e_B to be conditional frequencies of S_Y != Q_f. Replacing the ideal reversing seed by the actual product changes those frequencies by at most the combined interference and the seed square cylinder. Hence
    e_A+e_B >= 1-0.011821169-1/547 > 0.986350677.
In particular the mean mismatch frequency across the two equally weighted cells exceeds 49.3175%, or >0.001934 of all integer indices. The same conditional bound holds if restricting both cells to the same positive-measure fixed real arc (equidistribution of the elliptic logarithm on fixed congruences). Multiplying Q_f by any fixed 17-free periodic factor (including a period30 sign) does not change the argument.

For the original split-reduced product S_Y*(-1)^(eligible even hits in cutoff) including transposition even corrections, the earlier note bounds those extra interacting duties by 2.15154e-7 and the seed never loses its sign. Thus the analogous sum is >0.9881786. These bounds use the archived finite cutoff incidence data, not newly computed full-tail densities.

## 5. Consequence for a proposed full identity

For the full products S,Q, compare with S_Y,Q_f on the same cells. If S=Q (or S=Q times a 17-free fixed congruence sign) eventually on both cells, then the conditional discrepancies of the two approximations must obey
    sum_(cell=A,B) (freq(S != S_Y)+freq(Q != Q_f)) >= 0.986350677
in the liminf of the sum (the finite-model discrepancy has a limiting lower bound). This is a necessary compensation budget; the triangle inequality for sign mismatch is sufficient, no independence. In particular if Q admits approximation in conditional natural density by fixed finite coordinate models, the omitted split population must compensate on average at least 49.3175% of the two cells. Conversely if the split omitted error is small, an ordinary finite-clock approximation cannot produce the proposed transfer. Neither approximation property is proved. One cannot infer full sign variation from this finite-model separation.

The useful new direction is therefore an interference/compensation theorem, rather than a pointwise identification of the two products. The ordinary clocks are exactly silent in a primary region containing a genuine split-cubic clock; they cannot absorb that particular primary contribution directly. This is an all-order exclusion of ordinary interference, but not of the other split clocks or of correlations between the remaining q-free actual integer products. A general correction involving the uncontrolled tails is not ruled out.

## 6. Checks and scope

Actual checks executed: JS BigInt EDS recurrence and modular characters on all nine archived complete F values, Python SymPy factorint/Legendre arithmetic on the eight coordinate products, and JS modular EDS recurrence through the seed lift and next step, including exact first reduction order. The archived raw incidence numbers were reused from nodal_companion_split_cubic_clock.md; no new scan, independent CAS Selmer run or full CI. The proof is the elementary primary exclusion and CRT argument above. No claim of full identity, full-tail control, or Problem H closure.