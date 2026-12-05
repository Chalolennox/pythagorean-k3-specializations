# Semisimple linear lift barrier for the generic repeated rough prime

Proof given, human review pending. Complements KUMMER_REPEATED_ROUGH_BRUN_TITCHMARSH_2026-12-02.md and KUMMER_PRIMITIVE_TRANSLATION_LIFT_BARRIER_2026-12-02.md. No closure of the generic repeated-prime arithmetic gap, full S2, (L), (PG), (M), or Problem H. No numerical execution claimed.

## Arithmetic setting

Let N_p=#J(F_p)=c d_p q^2, q a large odd prime, d_p=ord(P mod p), q not dividing d_p(p-1), and c bounded by a fixed power of log p. In the near-critical order band q is p^(1/4) up to logarithms, so q does not divide c for sufficiently large p. Thus v_q(N_p)=2. Since the characteristic polynomial of Frobenius modulo q is (T-1)(T-p) with distinct roots, J(F_p)[q] has dimension one, and its q-primary subgroup is cyclic of exact order q^2. If U is accessible, P and U have trivial projection to this q-primary subgroup. The linear necessary event is that Frobenius at level q^2 has a primitive fixed vector, with distinct eigenvalues 1 and d!=1 modulo q. Here d denotes an eigenvalue only in the local group calculation, not the order d_p. Exact valuation two itself need not be detectable at level q^2.

## Local proposition

Let q be an odd prime, R=Z/q^2 Z, G=GL2(R). Let S0 consist of mod-q matrices with distinct eigenvalues 1,d for d in F_q^* minus {1}. Let B be the inverse image of S0 in G and E={g in B: det(g-I)=0 mod q^2}. For every real nonnegative class function f with f>=1 on E, write M=E_Haar f and L(f)=sum_rho |c_rho| dim rho. Define H={I+qA: A in sl2(F_q)}. Let L_H(f) be the part of the degree norm from irreducibles nontrivial on H. Then

L(f)>=L_H(f)>=q(q-1)/2 * max(0,1-M/s_q),
where s_q=(q-2)/(q-1)^2 is the measure of B.

Proof: each conjugacy class diag(1,d) in GL2(F_q) has centralizer order (q-1)^2, hence class size q(q+1). There are q-2 such classes; s_q follows. H is an abelian normal subgroup, the kernel of the simultaneous mod-q reduction and determinant maps on G. Every H-coset in B contains precisely a fraction 1/q of elements of E. Indeed in a basis diagonalizing the reduction of g, multiplying on the left by I+qA changes det(g-I) modulo q^2 by q(d-1)A_11. Trace-zero A has unrestricted A_11 and the functional is nonzero. This works in every H-coset, even with determinant modulo q^2 prescribed. The event E has exact Haar probability s_q/q.

Let T be averaging over left multiplication by H. Because f>=0, some H-coset inside B has mean Tf<=M/s_q. At an element of E in that coset, f-Tf>=1-M/s_q. Normality of H and irreducibility imply that T retains precisely the irreducible characters trivial on H. Therefore f-Tf consists only of the components counted by L_H.

Identify the character group of H with sl2(F_q) via the nondegenerate trace pairing (q odd), taking the exponential of 2 pi i tr(AC)/q for A,C in sl2. The action of G on the weight labels C is conjugation by its mod-q image. By Clifford theory an irreducible nontrivial on H has equal-dimensional weight spaces indexed by a single nonzero GL2(F_q)-conjugacy orbit of traceless matrices. Every such matrix is nonscalar for q odd. Its invertible centralizer has size (q-1)^2, q^2-1, or q(q-1), according as its characteristic polynomial splits with distinct roots, is irreducible, or has a repeated root. This follows because the centralizer algebra of a nonscalar 2x2 matrix is F_q[C], with dimension two; its units have the stated orders. Thus every orbit has size at least q(q-1). In particular dim rho>=q(q-1).

For g in B, a fixed weight label must commute with its mod-q reduction, which has distinct eigenvalues. In the diagonalizing basis the trace-zero labels commuting with it are diag(t,-t). Within a single nonzero conjugacy orbit there are at most two such labels, since the determinant -t^2 is constant on the orbit, and q is odd. If t=0 the label is zero, excluded. Hence at most a fraction 2/[q(q-1)] of the orbit weight spaces are fixed by g. In the trace of rho(g) only fixed spaces contribute, and their traces are bounded by their dimensions (finite group representations can be made unitary). This gives |chi_rho(g)|<=2 dim rho/[q(q-1)] for every constituent nontrivial on H.

Apply the bound to the expansion of f-Tf at the selected element of E. It gives 1-M/s_q<=2 L_H(f)/[q(q-1)] whenever the left side is positive, proving the result. QED.

At the natural linear-event mean M=O(q^-2), this forces L_H(f) to have order at least q^2. In particular the character cost cannot be removed by using only determinant characters, mod-q characters, or other representations factoring through G/H. It is a determinant-preserving lift obstruction, not merely a consequence of the earlier affine primitive translation theorem. The order is sharp: the normalized permutation character on primitive vectors at level q^2 has mean 1/[q(q-1)], degree norm q(q+1), and majorizes E, as in the Hasse congruence note.

## Aggregate corollary

Assume full product linear image at all distinct sufficiently large primes, as follows from the archived finite-index adelic hypothesis. On the product of G_q for q in (Y,2Y], let f>=0 majorize the union of the respective semisimple linear events E_q. If its Haar mean M<=K/(Y log Y), then L(f)>>_K Y^3/log Y.

Indeed average over every group factor except q. The resulting function has mean M and majorizes E_q. The local proposition gives a contribution from characters nontrivial on H_q of at least q(q-1)/2*(1-M/s_q), whose bracket is 1-O_K(1/log Y). These components correspond to disjoint irreducibles in the original full product (only q nontrivial), so their norms can be summed. The prime number theorem gives the assertion. The mean scale is natural: each E_q has probability s_q/q asymptotic to q^-2 and the factors are independent, so the union probability is asymptotic to the sum of these probabilities, of order 1/(Y log Y). The sum of the normalized primitive-vector permutation characters attains the same norm order and mean scale. Thus the degree-norm order is sharp.

## Scope and next target

At Y=p^(1/4) up to logarithms, termwise degree-based GRH errors at this mean scale carry the power X^5/4, not a saving over X. This is a lower bound on character norm, not on actual Chebotarev errors. It does not exclude majorants at a much larger Haar mean, nonlocal arithmetic restrictions, signed cancellation of arithmetic errors, or a different square-divisor sieve. In particular it supplies no bound for the moving large square-divisor tail of the actual N_p. The generic configuration q not dividing d_p(p-1) is still open. No PR83 modification. This is an algebraic proof certificate; no numerical experiment required or claimed. Independent human review pending.
