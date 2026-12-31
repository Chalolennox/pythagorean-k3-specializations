# Fixed-lag corrected Liouville carrier: squareclass escape and exact parity boundary

2026-12-19. AI-derived; independent review pending. Uses translated_middle_constant_eligibility_jacobi.md and the transitive sextic zero divisor argument in horizontal_uniform_fixed_gap_recurrence.md. On m=864k+3 write N_k=|F_m|/54, b_k=number of eligible p>=5 with positive even valuation, B_k=product of those primes, M_k=N_k B_k. Exact original sign W_k=lambda(M_k). For fixed positive s the transfer defect is D_s(k)=W_k W_(k+s)=lambda(M_k M_(k+s)).

## 1. Unconditional squareclass escape for the corrected carrier

Fix s>=1, in particular s=1 (original gap864). There is a finite set S_s of primes containing 2,3 such that no p outside S_s divides N_k and N_(k+s) simultaneously, for any k. Indeed D(1-x)=x^6-6x^5-15x^4+100x³-189x²+162x-54 has 12 simple geometric zeros on J forming one rational Galois orbit (the preceding note proves irreducibility and nonsquare norm -3456 for the y-coordinate square). The zeros and their translate by -864sP are disjoint: one common geometric point would, by transitivity and rational translation, imply equality of the two finite sets, impossible for translation by a nontorsion point. Thus their reductions are disjoint outside a fixed finite bad set, by clearing denominators in the finite divisor intersection. Homogeneous F is monic at infinity, so divisibility at a good prime requires membership in the reduced zero set. This argument holds on the translated coset too, since Q_(m+864s)=Q_m+864sP. No factorization of the large resultant is needed.

For p outside S_s at most one endpoint has positive valuation. If its N valuation is odd, p is absent from B at that endpoint (B uses positive even valuations), and absent from both factors at the other endpoint. Therefore
    {p outside S_s:v_p(N_k N_(k+s)) odd}
       subset {p outside S_s:v_p(M_k M_(k+s)) odd}.
If the corrected squareclass belongs to a fixed finite set, the uncorrected squareclass is confined to a fixed finite set as well: its prime support is contained in the union of S_s and the finitely many prime supports of the corrected classes.

But for any fixed nonzero rational squareclass d the curve
    y²=d D(t(Q)) D(t(Q+864sP))
over the base elliptic curve J has a smooth projective normalization of genus13. Its branch divisor has 24 simple zeros, disjoint by the preceding argument, and all poles have even order (degree-six polynomial in t, whose unique pole on J has order two). Riemann-Hurwitz gives genus13. Faltings gives only finitely many rational points on each such cover. The homogeneous denominator powers v^6 and normalization 54² in the product are squares; the absolute value can only change the rational squareclass by -1. Hence each fixed raw squareclass [N_k N_(k+s)] occurs only finitely often (use both signs d). Distinct k give distinct Q_m since P is nontorsion.

Combining the inclusion with finiteness proves:
    For every finite set C of rational squareclasses, only finitely many k satisfy
    [M_k M_(k+s)] in C.
In particular for every fixed X, ALL sufficiently late k have a prime p>X of odd valuation in the corrected transfer carrier. This is stronger than merely infinitely many fresh odd-valuation primes, and proves that the squareclass-valued sequence is not eventually periodic. No quantitative cutoff k(X) is supplied; the proof is ineffective.

## 2. What does not follow for the sign

Liouville depends only on the parity of the number of odd-valuation primes. Escaping all finite squareclass sets does not preclude a constant parity; products of distinct pairs of fresh primes give an elementary counterexample to that implication. Therefore the theorem above does NOT prove aperiodicity of D_s as a +/-1 sequence.

In fact for any binary sequence W and fixed positive s, eventual periodicity of D_s(k)=W_k W_(k+s) is equivalent to eventual periodicity of W. One direction is immediate. If D_s is eventually q-periodic, multiply its q successive s-spaced values to obtain W_(k+sq)=W_k A_k, A_k=prod_(j=0..q-1) D_s(k+js). Since A_(k+sq)=A_k, W_(k+2sq)=W_k for all sufficiently late k. Thus proving aperiodicity of D_s is exactly as strong as proving eventual aperiodicity of W, not an automatic consequence of the raw carriers' real aperiodicity. A weaker sufficient target for sign infinitude is D_1=-1 infinitely often; this forces infinitely many signs of both kinds, but is also open. Eventual positive W already suffices for the original objective.

This note establishes the corrected squareclass escape using the existing divisor theorem and Faltings. It does not control parity of the required large-prime population. No new factorization, independent review, or CI.
