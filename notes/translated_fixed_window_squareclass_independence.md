# Fixed-window squareclass independence on the actual translated orbit

2026-12-18. AI-derived; independent review pending. Continues translated_norm_only_upper_bound_obstruction.md and translated_mutual_norm_fresh_prime_solutions.md. No absolute-root-sign conclusion.

Let J be y^2=z^3-2z^2+2z, t=1-z, R=864P (non-torsion), and Q_k=3P+T+kR. Write f=D(t)=t^6-30t^4-24t^2-1, h=N(t) as in full_circle_nodal_transfer.md, and g=2t(1-t^2). The squareclasses of the homogeneous F,H at Q_k equal those of f,h, since the denominator powers are even. F and H are nonzero on the orbit. Exclude any exceptional evaluation zeros/poles for g; only finitely many.

## Divisor argument

For a nonzero rational function f on J, let B_f denote its odd-valuation divisor over the algebraic closure, with coefficients in F2. Both D,N are irreducible, separable of degrees 6,8 and coprime to the finite ramification polynomial (1-t)(1+t^2) for t:J->P^1 (checked below). Thus B_f has 12 simple points, B_h has 16 simple points (at O the poles have even orders). Every point of B_f has residue degree 6 or 12 over Q, every point of B_h has degree 8 or 16. For g, B_g consists of simple lifts of the roots t=0,-1 (the t=1 zero is at a ramification point and is even; the pole at O is even). In particular B_g is nonempty and consists of rational points (or, for degree separation, at most quadratic). Translation by rational R preserves residue fields, because translation by -R is its inverse defined over Q. These three odd-divisor supports therefore lie in mutually disjoint R-translation orbits.

On any R-translation orbit of geometric points choose a base point, identify its translates with the integers (R non-torsion), and view a finite F2-divisor on it as a Laurent polynomial in X. Translation acts as multiplication by X (or X^-1 for pullback orientation); multiplication of any nonzero finite lag polynomial and any nonzero divisor polynomial cannot vanish in F2[X,X^-1], an integral domain.

For arbitrary finite sets I_f,I_h,I_g of distinct integer lags, not all empty, the product
    G(Q)=prod_{i in I_f} f(Q+iR) prod_{i in I_h} h(Q+iR) prod_{i in I_g} g(Q+iR)
has nonzero odd divisor: choose a function with nonempty lag set and one of its nonempty support translation orbits; the other functions cannot cancel there. For any fixed d in Q*, dG has the same nonzero odd divisor. The smooth projective double cover w^2=dG(Q) of J is geometrically connected and ramified, hence has genus 1+#B_G/2 >=2 by Riemann-Hurwitz. Faltings gives finitely many rational points on each such cover. Thus there are only finitely many k for which dG(Q_k) is a square, because Q_k are distinct.

## Uniform statement for a fixed window and fixed squareclass subgroup

Fix L>=1 and any fixed finite-dimensional subgroup S of Q*/Q*^2. There are finitely many nonempty subsets of the 3L lag/function slots and finitely many d representatives of S. The union of their exceptional index sets is finite. Therefore every sufficiently late window of L progression samples has 3L linearly independent squareclasses modulo S:
    {[F_(k+i)], [H_(k+i)], [gamma(t_(k+i))]: 0<=i<L}.
Here subscripts are progression indices. This is an exact per-window result, stronger than merely finding some fresh classes; no effective starting bound is supplied. S is fixed in advance, not the growing span of all earlier orbit terms.

The same argument applies to the mutual norm classes [a]=[-(1+t)N(t)] and [b]=[-(1+t)C(t)D(t)] and [g]. Indeed additional odd branches from t+1 and C(t)=9t^2+t-9 have residue degrees at most 2 and 4, and cannot cancel the degree 8/16 and 6/12 supports, respectively. If a product of some lag choices uses a or b, the corresponding high-degree orbit detects it; if it uses only g, the nonempty B_g detects it. Thus the 3L classes [a_(k+i)],[b_(k+i)],[g_(k+i)] are also independent modulo every fixed S in every sufficiently late fixed window, even though each a+b=L_m^2 is an exact mutual-norm equality.

Under eventual W=-1 these windows would all lie in the negative sextic population. For each fixed M, uniform real-rotation recurrence allows choosing L sufficiently large that every L-window has at least M visits to each octic parity region (each contains a nonempty interval; choose finitely many translates covering the circle, or use uniform equidistribution). The corresponding H classes would be independent even modulo S. This rules out multiplicative squareclass restrictions of fixed finite rank or fixed-lag dependence arising solely from the unrestricted recurrence and mutual norm equation.

## Scope

This is not a proof against eventual W=-1. The eligible DISTINCT prime count is not a linear character of the squareclass of F (even-valuation eligible factors matter); and pointwise splitting relations and Hilbert-symbol constraints are compatible with linear squareclass independence. A parity-specific relation not implied by the unrestricted geometry is needed for a contradiction. In particular the result is a lower bound on per-window rank, not the desired upper bound. Nor does Faltings give a growth rate when L or S varies with k.

Exact SymPy checks: Poly(D).is_irreducible and Poly(N).is_irreducible both True; gcd(D,D')=gcd(N,N')=1; gcd(D,(1-t)(1+t^2))=gcd(N,(1-t)(1+t^2))=1. The degree argument for extra factors uses rational equations of degrees 1 and 2 and degree-two t map. No full orbit factorizations or independent review.
