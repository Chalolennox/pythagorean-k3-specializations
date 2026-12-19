# Uniform fixed-gap raw-unit character recurrence and mixed compatibility

Scope: original branch nP on J: y²=x³−2x²+2x, P=(1,1). This proves recurrence of horizontal *characters*, then sign-independent compatibility and incompatibility bounds. It does not prove a specified edge's actual compatibility, an absolute root-number sign, or eventual-positive infinitude. No eventual-negativity hypothesis.

## Notation and theorem

t_i=1−x(iP)=u_i/v_i, gcd(u_i,v_i)=1, v_i=B_i²>0. Set
F_i=u_i^6−30u_i^4 v_i²−24u_i² v_i^4−v_i^6, F_0=1 (homogeneous value at infinity).
For 2≤i<j, k=j−i, L=u_j v_i−u_i v_j, N=|F_i F_j|,
J_ij=Jacobi(num(c),N) Jacobi(den(c),N), c=(t_j/t_i)(t_j−t_i) in lowest terms.

Call an edge raw-unit if gcd(N,u_i v_i u_j v_j L)=1. This sufficient condition is stronger than J_ij≠0.

**Fixed-gap identity on raw-unit edges (all k≥1):**

J_ij = (-1/N)^[u_i u_j L<0] · (-1/|L_odd|)^(k mod 2)
       · (B_(i−1) B_(j+1) / |F_(k+1)|)
       · (B_(i+1) B_(j−1) / |F_(k−1)|).

Here L_odd denotes the signed odd part of L and all parentheses on the RHS are Jacobi symbols; modulus 1 is allowed. In particular the only growing EDS input consists of four denominator terms tested against two fixed moduli.

**Uniform recurrence:** Any finite pattern of raw-unit edges at fixed offsets, anchored at a rational orbit block starting at n0≥2, recurs with the same characters and all those edges raw-unit on a positive-density, bounded-gap sequence of starts. Unselected edges may change. The theorem is for finitely many specified offsets, not a claim of a common period for all gaps or the complete root-number sequence.

## Proof of the fixed-gap identity

J has discriminant −256 and P has smooth nonidentity reduction at every prime (including 2). Its reduction in the smooth group of the cuspidal fiber at 2 has order two. Thus for odd i, u_i even/v_i odd; for even i, u_i odd/v_i divisible by 4, using v_i=B_i². It follows F_i≡(−1)^i mod8. Both (2/|F_i|) and (2/|F_a|) equal 1.

Write U_i for the positive odd part of u_i, similarly U_j, and D for the positive odd part of L. From c=u_j L/(u_i v_j²) and the raw-unit condition,
J_ij=(−1/N)^δ (−1/(U_i U_j D))^e (F_i F_j/(U_i U_j D)),
where δ=[u_i u_j L<0], e=k mod2. This is signed quadratic reciprocity; the signed mod4 exponents of F_i,F_j sum to e modulo 2.

At any odd prime, t has simple zeros at ±P, because ∂(y²−f(x))/∂y=2y is invertible there. Translation identifies each zero-disc with the formal disc of O, preserving the valuation of a uniformizer. Consequently v_p(u_i)=v_p(B_(i−1)) or v_p(B_(i+1)) when iP reduces to P or −P respectively, and is zero otherwise. The two cases are disjoint. In particular U_i=(B_(i−1)B_(i+1))_odd.

The self terms F_i at u_i-primes and F_j at u_j-primes give (−1/(U_i U_j)), since F_i≡−v_i^6 modulo such primes. At a prime dividing L, the two projective parameters coincide mod p, with primitive pairs proportional by a unit; their F-product is a nonzero square modulo p, even when the common reduced parameter is infinity. The difference contribution (F_i F_j/D) is therefore 1.

The cross terms are fixed anchor values up to sixth-power units: when iP reduces to +P, jP reduces to (k+1)P; when iP reduces to −P, jP reduces to (k−1)P. When jP reduces to +P, iP reduces to −(k−1)P; when jP reduces to −P, iP reduces to −(k+1)P. The x-coordinate is unchanged by negation. For k=1 the (k−1) anchor is O, with homogeneous value F_0=1. This yields
(F_i F_j/(U_i U_j)) = (−1/(U_i U_j)) (F_(k+1)/C_+) (F_(k−1)/C_-),
where C_+=(B_(i−1)B_(j+1))_odd, C_-=(B_(i+1)B_(j−1))_odd. All factors are units by the raw-unit assumption. Both signed anchors have residue (−1)^(k+1) mod8. Reciprocate the two cross symbols: their combined sign is (−1/(C_+ C_-))^(1−e), canceling the combined self and initial U_i U_j sign. Restore the dyadic parts of both C's, invisible to the fixed moduli. This proves the formula.

## Finiteness of exceptional primes, for every nonzero fixed gap

Put H(X)=F(1−X,1)=X^6−6X^5−15X^4+100X^3−189X²+162X−54, f(X)=X³−2X²+2X, and let Z be the twelve geometric points of J above the roots of H. The cubic g(s)=s³−30s²−24s−1 is irreducible by the rational root test and has two negative and one positive real roots (intervals (−1,−1/2), (−1/2,0), (30,31)). A root of g cannot be a square in its totally real cubic field because one embedding is negative. Thus g(t²), hence H, is irreducible. The exact resultant Res(H,f)=−3456, so f(X) is not a square in Q[X]/(H) (its norm is negative). It follows that the twelve points Z are a single Galois orbit.

For any k≠0, if Z intersects Z−kP, Galois transitivity and rationality of kP would imply Z=Z−kP. No finite nonempty set is preserved by translation by a nontorsion point. Here P is nontorsion; its reductions have orders 3 at p=3 and 4 at p=5, incompatible with rational torsion by injectivity of prime-to-p torsion reduction. Hence Z and Z−kP are disjoint for every nonzero gap.

For each fixed k, failure of raw-unit coprimality at an odd prime requires either (i) a reduced point in Z or Z−kP to coincide with one of O, ±P or their translates by −kP, or (ii) the two reduced projective parameters to coincide modulo p while one is a root of H, which puts the reduced point in both Z and Z−kP. The characteristic-zero intersections in (i) are empty because the divisor points are not rational, and (ii) is empty by the preceding paragraph. Disjoint finite closed sets over Q remain disjoint over all but finitely many primes (clear denominators in resultant/Bezout identities on the good-reduction model). Thus all failures occur at a fixed finite set S_k independent of i. Prime 2 never divides N.

## Simultaneous recurrence proof

At all odd primes, good reduction and the no-cancellation theorem for division polynomials at nonsingular integral points give v_p(B_m)=v_p(ψ_m(P)); hence |ψ_m(P)|/B_m is a power of 2. For each odd prime p dividing a nontrivial fixed anchor modulus, P mod p has order r≥3 (P is neither O nor 2-torsion). Silverman's Theorem 8 and Corollary 9, *p-adic properties of division polynomials and elliptic divisibility sequences*, arXiv:math/0404412, give pure periodicity of ψ_m(P) mod p with a period dividing r(p−1). This suffices even for composite non-squarefree anchor moduli: use constituent Legendre symbols with multiplicity. The possible power-of-two ratio is collectively invisible to the full Jacobi symbol because each modulus is 1 or 7 mod8. No factoring of growing F_i is needed.

J(R) is connected since f has exactly one real root. Take real circle coordinate θ∈R/Z positive near O in the direction y>0, and θ(P)=α irrational. The signed standard ψ_m is positive near O on this side and has exactly m−1 simple real zeros at the other real m-torsion points. Therefore sign ψ_m(P)=(−1)^floor(mα), for α chosen in (0,1). For finitely many offsets s, choosing (n−n0)α close to 0 mod2 preserves these signs at m=n+s. This also preserves the signs of the finite list of real parameters t, differences, and signed F_i at the anchor; none are zero or infinite at the anchor. Consequently it preserves the real sign factor and the dependence of (−1/N) on the absolute values.

Take a common positive integer M divisible by 2, the signed EDS periods at the prime divisors of all fixed anchor moduli, and the orders of P modulo all odd primes in the union of the S_k. Along n≡n0 (mod M), the selected raw-unit conditions are preserved, and the signed EDS residue terms are preserved. Increase M so MP lies in a sufficiently small open subgroup of J(Q_2); this preserves the local residue of u_i,v_i mod4 needed for odd gaps. Explicitly, v_i=B_i² implies for odd i, v_i≡1 mod4, u_i≡t_i mod4; for even i with v_2(t_i)=−2a<0, v_i≡0 mod4 and u_i≡2^(2a)t_i mod4. These residues are locally constant in a neighborhood of each finite anchor point. For odd k, L is odd; its sign and residue mod4 then determine (−1/|L|). For even k no L-symbol occurs.

Choose a sufficiently small open interval I around 0 in R/2Z for the real condition. Starts n=n0+Mℓ with Mℓα mod2 in I preserve the whole finite raw-unit character pattern. Irrational rotation is equidistributed and returns to an open interval with bounded gaps. Thus the starts have density |I|/(2M)>0 (length measured on the circle of circumference 2), and bounded gaps. M and I are existential here, not numerically certified. This proof uses only fixed-modulus EDS results, no prime parity of growing sextics. Denominator valuation reference: Ayad's nonsingular-reduction no-cancellation theorem, also Buck, *Power Integral Points on Elliptic Curves*, Proposition 4.7.2.

## A stronger mixed-gap consequence: recurrent reversals at one fixed gap

Let W_i arbitrary signs (in particular actual original root numbers), S_ij=W_i W_j J_ij for valid edges; S=+1 means compatible, S=−1 incompatible. At anchor starts 2 and 3 the adjacent triangles (2,3,4),(3,4,5) are raw-unit, with characters (J_ab,J_ac,J_bc)=(+,+,+),(+,+,−). Thus after every simultaneous return of the four-position pattern, the two triangle defects are +1 and −1. Multiplying their identities cancels the shared edge and all node signs:

S_(n,n+1) S_(n+2,n+3) S_(n,n+2) S_(n+1,n+3) = −1.

Exactly one holds: the gap-one statuses at n and n+2 differ, or the gap-two statuses at n and n+1 differ. This is stronger than separate existence of compatible and incompatible edges with possibly different gaps. At least one fixed h∈{1,2} therefore has infinitely many compatible AND infinitely many incompatible edges, indeed infinitely many pairs of opposite statuses with the indicated start difference. At least one fixed h has positive limsup of the density of such paired reversals; no specific h or positive lower density for either h separately follows. If one gap eventually has constant compatibility status, the other reverses on every sufficiently late return. A single gap's graph is a path union, so sign-independent cycles cannot by themselves force a designated h. There is no claim that an edge has negative absolute root-number product.

Vertical switching: R_i=W_i V_i, J^V_ij=R_i J_ij R_j. Then V_i V_j J^V_ij=S_ij identically; all compatibility/incompatibility and reversal results hold simultaneously on the original and companion.

## Twelve-position arithmetic certificate

At positions 4 through 15, select every raw-unit edge. 59 out of 66 edges survive. Upper-triangle row strings ('0' = unselected, not necessarily actual Jacobi zero):
--++-++---+; --++-++--+; ++--++-+-; +-+++-++; 0000-++; --0-+-; -0+--; 0--+; ++-; +-; -.

Exhaustively enumerate 2^11 sign vectors after global sign normalization. Bounds for the selected graph and gap-restricted subgraphs (max gap, edges, min compatible, min incompatible):
(2,17,2,2), (3,24,6,3), (4,31,8,6), (11,59,19,17).
These bounds are sharp over arbitrary assignments for each listed graph. By the recurrence theorem all selected edges, and hence bounds, recur on the same positive-density bounded-gap set of twelve-position blocks.

For the previous 10..17 block, the (10,12) edge is J=−1 but raw gcd 23, so exclude it along with (11,12). The 26 remaining raw-unit edges yield sharp 7≤C≤20. This is a scope correction to any attempt to apply the raw-unit formula indiscriminately to the previous 27-edge graph; no claim about recurrence of the omitted edge. Exact Fraction/SymPy replay verified the uniform formula on 145 raw-unit edges with 1≤k≤11, 2≤i<j≤23 (range in script ends at j=23), and disjointness resultants for all these gaps. A stronger non-computational all-gap disjointness argument is supplied above. No independent review or full CI yet.
