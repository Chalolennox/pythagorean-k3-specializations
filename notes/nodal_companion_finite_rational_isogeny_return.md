# Finiteness of rational fibre isogenies on the entire circle; no rank descent by the auxiliary 2-isogeny

2026-12-16. Proof given, AI-derived, independent review pending. Continues nodal_companion_reversible_twist_and_circle_return.md at b0fb592 and the earlier conductor obstruction section85 of conjugated_arithmetic_zeta_relative_hecke_spectrum.md. Strengthens the negative-arc obstruction to an ineffective finiteness theorem over all rational circle parameters, including the positive arc and arbitrary destination parameters. No claim of an obstruction to all arithmetic rank or parity correspondences. Main and PR83 untouched.

## 1. The prime-isogeny cover and its ramification

Let E_t:y²=x³+4(1-t²)/(1+t²)x-16t/(1+t²). Its j-function j(t)=-1728(1-t²)^3/D(t), D=t^6-30t^4-24t²-1, has degree six and six distinct simple poles, the roots of D. At these poles the fibre is I1: the coefficients are regular, c4 is a unit, and Delta has a simple zero. For each prime l, consider the finite cover C_l of the smooth open parameter line parametrizing cyclic subgroups of order l of E_t (the projectivized l-torsion local system). Take its smooth projective normalization, and work first over C. Each geometric connected component corresponds to an orbit of monodromy on P^1(F_l), so its covering degree d is <=l+1. At each of the six I1 places, inertia acts by a nonidentity transvection (Tate curve parameter of valuation one, or the integral nodal Picard-Lefschetz monodromy). On P^1(F_l) it has one fixed point and a single l-cycle. Hence on ANY component of degree d>1 it acts nontrivially, with one l-cycle: otherwise all d elements would be fixed, whereas only one fixed point exists. The ramification contribution of each such place is l-1. Riemann-Hurwitz gives
    2g(C)-2 >= -2d + 6(l-1) >= 4l-8.
For every l>=3, every component of degree >1 has genus at least 2l-3>=3. No assertion of full geometric monodromy is necessary.

## 2. No degree-one components, including l=2

A degree-one component would be a cyclic l-subgroup over C(t) and give a nonconstant morphism P1_t -> X0(l)_C whose composite with the forgetful j-map is j(t). Since the latter modular map has degree l+1, multiplication of degrees requires l+1|6. Only l=2,5 are possible. For l=5, the map P1_t->X0(5) would have degree one, so the cusp of width 5 of the forgetful j-map (equivalently the l-cycle at j=infinity) would force a j-pole of order 5. This contradicts the six simple poles. For l=2 there is a direct proof.

The 2-division cover is the cubic
    f(t,x)=(1+t²)x³+4(1-t²)x-16t=0.
A root in C(t) cannot have a pole at any t away from +/-i because the cubic after dividing by 1+t² is monic with integral coefficients there. At t=+/-i the two coefficients of x and 1 have valuation -1. If a rational root has negative integral valuation v<=-1, the term x³ has valuation 3v strictly smaller than v-1 and -1, impossible. At infinity both coefficients of the monic cubic are regular so no pole there either. Thus a rational root would be constant. The coefficient of t in f(t,x) is -16 for every constant x, impossible. The cubic is irreducible over C(t), so the degree-three cover C_2 is geometrically connected. Its discriminant before making monic is 256(t²+1)D(t). The six simple discriminant zeros give transpositions. At each t=+/-i the monic polynomial has discriminant of odd valuation -3; its local permutation is odd, hence a transposition in S3 (over C((t-i)) the finite inertia image is cyclic; an odd permutation in S3 has order two). All other t including infinity have regular coefficients and nonzero discriminant for the monic model. Thus there are exactly eight simple ramification contributions; Riemann-Hurwitz yields 2g-2=-6+8=2, so g=2.

Therefore for every prime l the cyclic l-isogeny cover has no genus-zero or genus-one geometric component. Any rational point lies on a component defined over Q, or, equivalently, Faltings can be applied to each component over its fixed finite field of definition, which contains its rational points.

## 3. Finiteness simultaneously for all degrees

By Mazur's rational prime-degree isogeny theorem (Mazur, Rational isogenies of prime degree, Invent. Math. 44 (1978), 129–162; https://arxiv.org/abs/2209.03153 for a later exposition), the only possible prime degrees over Q are
    2,3,5,7,11,13,17,19,37,43,67,163.
For each, Faltings gives finitely many rational points on each of the finitely many geometric components of C_l. Consequently there is a FINITE set S of rational parameters for which E_t has any rational prime-degree isogeny. This is ineffective: neither S nor its intersection with the orbit is enumerated.

Quadratic twists multiply the mod-l representation by a scalar quadratic character, so they preserve its action on cyclic subgroups (also for l=2). The same finite exceptional set S therefore governs the possibility of a rational prime-degree isogeny on any twist of E_t, in particular the nodal-square companion V_t.

For t outside S, every Q-isogeny out of E_t or V_t is multiplication followed by a Q-isomorphism. Indeed if a finite isogeny kernel has invariant factors a|b, it contains E[a]; after factoring through [a] its remaining cyclic kernel has order b/a. If b/a>1, its unique subgroup of prime order l is Galois stable and gives a rational l-isogeny from the source, a contradiction. Thus the Q-isogeny class has one Q-isomorphism class. This statement permits scalar multiplication maps and does not deny the existence of isogenies over Qbar.

By the previous note's genus-five twist-squareclass finiteness and circle normalization, V_t is Q-isomorphic to some E_s with s rational for only finitely many t. Combining the two finite sets yields the new unconditional result:
    { t in Q : there exists s in Q with V_t Q-isogenous to E_s } is finite.
The finitely many undefined or projective exceptional parameters do not affect the assertion. This generalizes section85, which gives an explicit pointwise obstruction on the negative arc of a certified progression. The new result needs no sign, progression or squarefree hypothesis, and applies to all rational starting parameters as well as the thin orbit.

## 4. Consequence for the auxiliary degree-two base isogeny and the parity question

For J':Y²=X³+4X²-4X, the dual isogeny to J has x=(X+4-4/X)/4. The parameter t=1/X-X/4 is invariant under the kernel translation X->-4/X (not the distinct reflection X->4/X). Thus the two points over a geometric point of J give the same parameter and same specialized E_t and V_t. Pullback along this base isogeny gives no new relation between different fibre signs; the deck transformation acts identically on the parameter-dependent fibres. A rational nonconstant map between smooth genus-one fibres would become an isogeny after translating the rational image of the origin, and by section3 cannot exist along infinitely many distinct companion parameters, even with arbitrary destination E_s. A rational fibrewise isogeny on any degree-two parameter correspondence with infinitely many distinct rational source specializations is excluded by the same result.

The existing exact relative parity transfer (section75) is unaffected:
    W(V_tn)=(-1)^(n+1) sign(d(t_n)) C_*(n) W(E_tn).
The two root-number signs are not forced equal by a base isogeny, and on the opposite-sign population they are necessarily unequal. The finiteness theorem rules out an infinite transfer of rational Mordell-Weil ranks by isogenies, not arbitrary nonisogenous rank equality or arithmetic parity relations. Under rank parity the established disjunction of rank>=2 infinitely often on at least one family remains, with identification of the original family still open. No proof of H.

## 5. Checks and sources

Actually executed SymPy: gcd(D,D')=1; D modulo t²+1=-8; D(+/-1)=-54; numerator and denominator of j both degree six with no common factor; discriminant_x(f)=256(t²+1)D. All finite identities needed for the local ramification check reproduced. Mazur prime list checked against the paper/exposition search results. Standard modular cover degree and Tate nodal monodromy used as classical inputs, not new calculations. No Faltings point enumeration, Magma run, full CI or independent human review.
