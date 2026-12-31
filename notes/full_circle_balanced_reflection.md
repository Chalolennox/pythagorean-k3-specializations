# Balanced original reflection and joint-positive height-density bounds (2026-12-16)

Status: proved using canonical sections 3–4, the completed local tables in full_circle_nodal_transfer_density.md, and the degree-six binary-form square-divisor tail theorem of Greaves. This is a new full rational-circle theorem, not an orbit theorem or an exact absolute-sign density. Independent review and full CI pending. Main and PR83 untouched.

The preceding PR93 notes already give exact nodal-transfer relative densities on the full circle, original orbit, and translated orbit. Section91 of conjugated_arithmetic_zeta_relative_hecke_spectrum.md gave positive lower joint-sign density in one congruence cylinder. Here we remove the squarefree restriction on the original reflection pair and establish quantitative absolute-sign lower bounds over the full circle.

## 1. Original reflection identity

Write t=u/v in primitive integers with v>0, F=u^6-30u^4v^2-24u^2v^4-v^6 (signed), e_p=v_p(F), A=(1-t²)/(1+t²), B=2t/(1+t²). Let L(t)=W(E_t)W(E_-t). Reflection is twist by -1. At odd p>=5 with multiplicative reduction the ratio is (-1/p), independent of e_p; all other odd p>=5 have ratio +1, including hypotenuse primes (p=1 mod4). At 3 it is (-1)^f3 because the twist is unramified, with f3 the canonical conductor exponent. At 2 use the canonical local signs. The archimedean ratio is +1. Factoring the Jacobi character of the signed odd part of F gives

    L(t)=sign(F) B2(t) B3(t) T(t),
    B2=w2(E_t)w2(E_-t) chi4(F/2^e2),
    B3=(-1)^(f3+e3),
    T=product_(p>=5, p=3 mod4, 0<e_p even) (-1).

This exact identity retains the even-valuation square-divisor correction, without assuming F squarefree.

The dyadic table follows directly from the canonical w2 table and F mod8:
    chart                        j=0  2  4  6 mod8
    t even (j=t)                   -  +  -  +
    1/t even (j=1/t)               +  +  +  +
    t unit                        -  (throughout)
For opposite parity u,v, F is odd and F mod4=-1 on the t-even chart, +1 on the reciprocal-even chart. For odd u,v, F=2 mod8, so chi4(F/2)=+1 and reflection reverses w2. Each even-chart cell has projective measure 1/12; the unit chart has measure 1/3. Therefore E[B2]=0 EXACTLY. At 3, e3=f3=0 when B=0 mod3; otherwise e3=3 for A=0,3 mod9 and e3=4 for A=6 mod9 by the canonical discriminant calculation. Thus B3=-1 precisely when A=0 mod9. No new wild-root table is needed for L.

## 2. The reflection ratio is balanced

For a fixed cutoff Y>=23, replace T by its finite product at p<=Y. Each local factor depends on v_p(F), with the arbitrarily high valuation tail of measure tending to zero (a nonzero polynomial has finitely many p-adic roots, each a measure-zero point). Primitive lattice pairs in the box [-H,H] x (0,H] equidistribute for finite residue conditions and fixed real sectors by CRT and Mobius inversion; distinct places are independent in this height measure. In particular the expectation of the truncated reflection product is zero, since B2 has mean zero and all its other factors depend only on real or odd places.

Pass from the truncated product to L using the binary-sextic tail:
    lim_(Y->infinity) limsup_(H->infinity) H^(-2)
       #{primitive (u,v) in the box : exists p>Y with p²|F(u,v)}=0.
This is the large-square-divisor estimate in Greaves, Power-free values of binary forms, QJM 43 (1992) 45–65, DOI 10.1093/qmath/43.1.45; see the proof of Lemma 6.2 in Lemke Oliver–Thorne, Rank Growth of Elliptic Curves in Non-Abelian Extensions, DOI 10.1093/imrn/rnz307 (HTML proof checked: split at (log H)/3 and quote Greaves's tail). For the intermediate primes Y<p<=(log H)/3, the polynomial has at most six simple projective roots, so primitive pairs with p²|F number O(H²/p²+H) for each p, by counting u for each v (v must be a unit mod p). Summing gives O(H²/Y+H log H); the Greaves tail beyond the logarithmic cutoff is o(H²). F is separable with discriminant 2^6*3^18*23², degree six; all irreducible factors have degree <=6. The difference of signs is bounded by twice this tail count. This uses the tail estimate, not simply the positive-density squarefree-value conclusion.

Consequently E[L]=0 and the limiting opposite-reflection height density is EXACTLY 1/2. The same statement holds conditional on any positive-measure real sector and finitely many fixed odd-adic conditions (no restriction at 2). Reflection preserves height, so on L=-1 exactly half of the parameters have positive original sign and half negative. Thus each absolute root-number sign of E has lower height density at least 1/4 and upper density at most 3/4. The exact individual densities need not exist; no claim of their equality or a proof of Chowla is made. This is stronger than the previous infinitude/unspecified positive lower density for squarefree reflected pairs.

## 3. Quantitative joint-positive lower bound for E and V

Use the nodal twist V and the complete correction tables from full_circle_nodal_transfer_density.md. Put R(t)=W(E_t)W(V_t)=sign(d) C2 C3 Cp, P=767397887. Let gamma=(2+1/alpha-beta)/4=0.0203994061810861..., the negative-d height mass. The negative-d intervals (alpha,-1),(beta,1) and their reflections are disjoint, so both d(t),d(-t)>0 on a reflection-invariant real population of measure 1-2gamma. Exclude both exceptional P-discs t=+/-719407763 mod P, leaving measure (P-1)/(P+1) where Cp(t)=Cp(-t)=1.

At 3, the completed table gives C3(t)=C3(-t)=+1 on the good chart (mass 1/2), k=v3(A)=1,a=A/3=-1 mod3 (mass 1/6), and odd k>=3 (mass 1/24). Both are -1 on even k>=2 (mass 1/8). They differ on k=1,a=1 (mass 1/6). Thus the equal-ternary-sign population has total measure 5/6.

At 2 the exact joint table, with columns C2(t), C2(-t), B2(t), mass, is

    + + -    11/36
    + + +     1/6
    - - -     7/36
    - - +     1/6
    + - +     1/12
    - + +     1/12

Proof: t-even j=0,4 gives (+,+,-),(-,-,-), j=2,6 gives opposite C2 signs and B2=+; each has mass 1/12. Reciprocal-even j=0,4 gives (-,-,+), j=2,6 gives (+,+,+). Unit chart always has B2=-, with C2(t)=C2(-t) because A and its normalized unit are unchanged. The unit-chart odd k=v2(A) population has mass 1/9, with C2=+; even k has mass 2/9 split equally by its normalized unit modulo4. This proves the joint table.

Fix the real and odd-local data in the indicated populations, including the finite approximation to the reflection tail T. To achieve R(t)=R(-t)=+1, require C2(t)=C2(-t)=C3(t). To also achieve L=-1, require B2 opposite the sign of sign(F) B3 T. For each possible value of these odd/real signs, the required dyadic row has measure at least 1/6. Integrate the product measures and pass to the limit by the same Greaves tail estimate (and the null boundaries of local valuation conditions). We obtain

    lower density{R(t)=R(-t)=+1, L(t)=-1}
       >= (1-2gamma)*(P-1)/(P+1)*(5/6)*(1/6).

This set is reflection invariant. On it, exactly one of t,-t has W(E)=W(V)=+1 and the other has W(E)=W(V)=-1. Hence each joint-sign population has unconditional lower height density at least

    (5/72)*(1-2gamma)*(P-1)/(P+1)
       = 0.0666111934123575...

This is a numerical lower bound, not an exact density of joint absolute signs. In particular the rank-bearing modified family has infinitely many positive-sign fibres; rank >=2 needs the standard 2-parity/finite-Sha qualification. The unrestricted original family has no guaranteed nontorsion point. Nothing here establishes H: the elliptic orbit is thin and reflection does not preserve it, as documented in earlier PR93 notes. A square-divisor tail bound for the degree-six binary form over all rational parameters does not give the analogous tail on elliptic recurrence values.

## 4. Executed verification

Python 3 + SymPy verified the exact discriminant and replayed the reflection identity by factoring the small F values on 5039 primitive pairs |u|<=64, 1<=v<=64, including +/-1 for the original reflection. Joint dyadic replay excluded those two nodal poles, leaving 5037 points. Reflection (B2,B3) counts: (-,+)2109,(+,+)2100,(+,-)436,(-,-)394. Joint dyadic counts (++-)1539,(---)962,(--+)852,(+++)842,(+-+)421,(-++)421. Exact rational measure arithmetic checked. These are algebraic replays using the canonical and previously derived local sign tables, NOT independent global root-number engine evaluations. The proof of the limiting density uses Greaves, not the finite sample. See code/verify/pr93_balanced_reflection.py. Independent human review and full CI pending.
