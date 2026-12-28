# Planted-event dual certificate for relaxed-mean majorants

Proof given, human review pending. Complements KUMMER_TWO_LEVEL_MAJORANT_BARRIER_2026-12-02.md. No new arithmetic cutoff or proof of Problem H. No computational execution.

Let L be the primes in (Y,2Y], n=|L|, and G=product G_q, where G_q=(F_q^2 direct sum F_q^2) semidirect GL2(F_q). Full product image over a fixed eligibility field is assumed as in the previous notes. Let E_q be the joint-index event defined by existence of a nonzero fixed covector annihilating both translations. Let E_{>=k} mean at least k distinct events, with k=1 or 2 and n>=k.

## Local dual distribution
Define a probability nu_q on G_q by choosing d uniformly in F_q^* minus {1}, taking g=diag(1,d), and choosing a,b uniformly in (g-I)V. This is supported on E_q. It may be conjugacy-averaged without affecting any character expectation. For every nontrivial irreducible character chi,
|E_{nu_q} chi|/chi(1) <= 2/(q-2).
Proof: if the translation subgroup acts nontrivially, the Clifford-theory bound on the rank(g-I)=1 stratum from the previous note gives <=1/(q+1). Otherwise chi inflates from GL2. For a nontrivial determinant character the average over d!=1 is -1/(q-2), by character orthogonality. For higher-dimensional characters use the standard complex GL2 character table: at diag(1,d) the Steinberg twists (degree q) have absolute value 1, principal series (degree q+1) have absolute value at most 2, and cuspidals (degree q-1) vanish. Reference for the table: https://math.ou.edu/~kmartin/repthy/gl2q.pdf and V. R. T. Pantangi, https://alco.centre-mersenne.org/item/10.5802/alco.469.pdf . These bounds imply the claimed constant. No character estimates on other conjugacy classes required.

## Global dual distribution and theorem
Choose a uniformly random k-element subset S of L. Independently sample nu_q for q in S and full uniform Haar for q outside S. Call the resulting measure nu. It is supported on E_{>=k}.

An irreducible character of G is a tensor product. Let J be its support, namely the set of factors where its character is nontrivial, and j=|J|. For j>0, its normalized expectation under nu vanishes when J is not contained in S, since the expectation of a nontrivial irreducible under Haar is zero. Thus for j<=k its absolute normalized expectation is at most
(k)_j/(n)_j * (2/(Y-2))^j,
where (a)_j=a(a-1)...(a-j+1); it vanishes for j>k. Since k<=2 and Y>=5, each product factor after the first is at most 1, so the maximum over j>=1 is at most 2k/[n(Y-2)].

Let f be any real class function pointwise majorizing 1_{E_{>=k}}; in fact the following bound only uses f>=1 on E_{>=k}, with no requirement on values outside. Let M=E_Haar f and L(f)=sum |c_rho| dim rho for its irreducible expansion. Then
1 <= E_nu f <= M + 2k/[n(Y-2)] (L(f)-|M|).
Consequently
L(f) >= |M| + n(Y-2)/(2k) max(0,1-M).
By PNT n asymptotic to Y/log Y. In particular every such function with M<=1/2 has degree cost >> Y^2/log Y, regardless of whether its mean is close to the true event density. The stronger earlier Y^4/log^2 Y barrier for the two-event natural-density mean is not superseded: this result handles relaxed means, including signed functions with no majorization requirement outside the event.

The bound is sharp in order for relaxed means: (1/k)sum F_q majorizes the indicator of at least k events and has mean O(Y^-2/log Y) and norm O(Y^2/log Y) for fixed k, by the projective decomposition. This mean is larger than the natural two-event density but adequate for the near-critical main term. The corresponding degree-based GRH error at Y~X^(1/4) is still at the critical power X, up to logarithmic factors.

## Signed weights and limitations
A pointwise upper majorant of a nonnegative indicator is necessarily nonnegative everywhere, regardless of signs of its Fourier coefficients or its constituent sieve weights. The dual proof above goes further and even permits negative values off the event, but such a function is not by itself a valid arithmetic upper bound. A signed sieve relying on separate arithmetic control of its negative contribution or cancellation of prime-sum errors is not ruled out. Neither is an endpoint logarithmic saving, nor use of p-dependent restrictions outside the product group, nor the repeated-prime q=r case. This is a degree-norm lower bound, not a lower bound for actual Chebotarev error. Full rough-index summability and the aggregate one-sided zero estimate remain open.

No PR83 modification. Algebraic proof certificate only; human review pending.
