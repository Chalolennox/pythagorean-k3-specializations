# Safe conic union: arithmetic and geometric obstructions to transport onto J

AI-authored; independent review pending. Continues 6602faf. Actual local Python/SymPy calculations this turn; no new original weak-success index.

Let D(T)=T^6-30T^4-24T²-1, d(T)=6T(T²-1), u²+3s²=4 and L_u(T)=(d(T)(T²+uT+1)²-6TD(T))/T². All rational points on these quartic laws are weak successes by 6602faf. This note explains why the family does NOT cover all weak successes and why fixed algebraic moving seeds cannot supply infinitely many original orbit intersections.

## 1. Hidden norm valuation obstruction

For any t!=0 with w²=L_u(t),
 w²-d(t)(t+u+1/t)²=-6D(t)/t.
At a good prime p outside {2,3,23} dividing F=v^6D(t), d(t) and t are units. If d(t) nonsquare modulo p, Q_p(sqrt(d(t))) is unramified quadratic and every nonzero norm has even valuation. Therefore v_p(F)=v_p(D(t)) is even, regardless of u, even if u has a denominator at p. This is necessary for the entire family, stronger than weak avoidance: it excludes first-split, second-inert primes with odd valuation. No assumption of squarefree F.

Actual exact computation using the original t6=-2047837/2965284, t9=360706316862320/1115133122044881, archived primes:
 n6,p631: v_p(F)=1, Euler(d)=630, Euler(-3)=1;
 n9,p505725298418800171: v_p(F)=1, Euler(d)=505725298418800170, Euler(-3)=1;
 n9,p941088050120417071: v_p(F)=1, Euler(d)=941088050120417070, Euler(-3)=1.
Compute F from primitive numerator/denominator and modular d=6u_t(u_t²-v²)/v³; divide F repeatedly by p, evaluate pow(d,(p-1)//2,p). No new primality proofs of these archived prime factors. Thus no member can pass through 6P or 9P, independently of real tests or bounded searches. The real exclusion at 3P can be verified from the quartic parameter equation below, all coefficients negative at t3.

For general safe square law w²=d(t)r(t)²+k(t)D(t), at any second-inert hit with nonzero RHS one similarly needs v_p(k(t))+v_p(D(t)) even. In particular a correction coefficient with even valuation at all good hit primes cannot cover known mixed-allocation successes. Allowing moving correction coefficients capable of odd valuation at first-split second-inert hits is necessary for a complete family of this form, but not sufficient for rational solubility. The safe sextic union of 6602faf allows such coefficients.

## 2. Parameter fibres and explicit moving seed

Write u=2(q²-3)/(q²+3), s=4q/(q²+3). Then (q²+3)² L_u(t) equals
 (24t^4+210t³+114t-24)q^4+972(t³+t)q²-216t^4+1890t³+1026t+216.
Exact SymPy discriminant in q:
 -2229025112064*(t-1)²*(t+1)²*(4t^4-35t³-19t-4)*(4t^4+35t³+19t-4)*D(t)².
Thus generically the parameter fibre is itself genus one. At t3=-40/9 the polynomial equals -8*(2625071q^4+24508980q²+69587541)/2187, strictly negative for every real projective q. No global rational solubility claim at other t.

Use the explicit moving doubling seed T2(u)=N(u)/V(u) archived in 6602faf, with N,V of degree8. Actual exact SymPy polynomial substitution (using the archived N,V, not rederiving the group-law formula):
 A=2(q²-3), B=q²+3,
 n(q)=sum N_i A^i B^(8-i), v(q)=sum V_i A^i B^(8-i).
 Both degree16, gcd constant 4 over Z[q]. Pullback of J: y²=(1-T2)(1+T2²), after multiplication by v^4 yields Y²=v(v-n)(v²+n²). This polynomial has degree64; its squarefree decomposition has one degree60 factor with exponent1 and one degree2 factor with exponent2 (up to constants). Hence normalization has genus29. Even before parametrizing the conic, V(V-N)(V²+N²) in u is squarefree degree30, genus14. Faltings gives finite rational parameters for this specific fixed doubling seed to land on original J. This is not a proof that the union of all multiples on all members intersects J finitely. Reproduction: SymPy Poly(V*(V-N)*(V*V+N*N),u).sqf_list(); same with n,v and q.

## 3. No fixed algebraic curve can transport infinitely many original orbit points in this safe family

Consider the surface defined by Q in J, t=1-x(Q), u²+3s²=4, w²=L_u(t). Any fixed algebraic curve in it defined over Q with infinitely many rational points projecting to distinct nP must, after normalization and choosing a rational point as origin, have genus1 (Riemann-Hurwitz and Faltings) and map to J by an isogeny phi followed by translation by aP. We show this impossible, even without imposing integrality on rational specializations.

Fresh modular check at p83: P order39, 12P=(51,48), t=33, D(t)=0 mod83, D'(t)=30 mod83, both Euler(-3) and Euler(d(33))=82. J good at83, y!=0, hence this is a simple zero divisor of D(t) locally. Write m=deg(phi)=2^k d0, d0 odd; compose with dual isogeny from J, giving [m]+aP. As [2^k] invertible on <P> mod83, choose point V over 12P under [2^k]+aP mod83. This map etale at83, and D(t) has simple zero there, so Hensel lifts to a closed point over Q whose residue field embeds into Q83, and both -3 and d(t) nonsquare. Pull back by [d0]; odd total degree d0² guarantees a preimage of odd residue degree. Its image on the genus-one curve has a residue subfield in which both radicands remain nonsquare. This is the same affine-isogeny obstruction argument from 6a29780, here used for the algebraically safe conic parameter rather than homogeneous certificate integrality.

At the resulting closed point B of the normalized curve, t is finite nonzero, D(t)=0, t²!=1. The conic relation forces u,s regular at B: if either has a pole, both have equal pole order and leading residues satisfy U²+3S²=0, impossible since -3 nonsquare in residue field. Therefore w is also regular by its square equation. Reducing at B, t²+ut+1 is nonzero: if s!=0 its discriminant -3s² nonsquare, if s=0 then u=±2 and only possible roots ±1. The identity at D=0 gives w²=d(t)*(t+u+1/t)² with nonzero multiplier, contradicting nonsquareness of d(t). Thus no fixed genus-one curve of such witnesses with a rational point projecting to the orbit exists. Any fixed curve has only finitely many distinct rational orbit projections. Stronger than just finiteness for each fixed u or each fixed auxiliary multiple. An infinite union with genuinely two-dimensional parameter variation is not ruled out. Main and PR83 unchanged.

No new original success or root-number sign conclusion. The specific safe conic union is now known to miss all three reference successes (3 by real, 6 and 9 by norm valuation). Recommend varying the correction term k rather than only u in this family; no rational solubility or infinitude theorem for such enlargement is established here.