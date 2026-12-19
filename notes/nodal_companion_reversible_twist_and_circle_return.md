# Reversibility of the nodal-square companion and obstruction to return to the untwisted circle

2026-12-16. Proof given, AI-derived, independent review pending. Owner asks whether the earlier arbitrary-start reversible deformation can be reversed for the nodal-square companion. Read sections37–38, 41 of conjugated_arithmetic_zeta_relative_hecke_spectrum.md. Section38 concerns a different moving auxiliary twist delta=(1+t)/(1-t); distinguish it from the nodal-square twist d(t). New result: finite intersection up to Q-isomorphism of the nodal-square companion family with the entire original rational circle family. No claim about isogeny, rank equality or global sign descent. Main and PR83 unchanged.

## 1. Exact inverse, retaining twist data

On the original base J, t_n=1-x(Q+nP), with any Q in J(Q); the group translation inverse is translation by -P. The original QRT invariant is H(s,t)=s²t²-2st+4s+4t-3=0, hence rational starts must satisfy H=0 (not every arbitrary rational t has a rational successor on this fixed curve). Reflection t->-t conjugates this recurrence to H(-s,-t)=0, equivalently s_(n+1)=2(s_n+2)/s_n²-s_(n-1), with the inverse obtained by interchanging the two neighboring indices. The moving-fiber construction in section38 does permit every rational parameter of the Pythagorean conic by t(lambda)=1/lambda-lambda/4, reflection lambda->4/lambda, and a rational inverse using the conic ordinate. That is a reversible parameter map, not fixed-fiber cyclic membership.

For E_t:y²=x³+4A(t)x-8B(t), put x_*=144-6B/A and d=f_t(x_*). Write a twist class c as E_t^(c) in the standard short model (c² a4,c³ a6). Away from poles and zeros the nodal transfer on decorated parameters is
    (t,c) -> (s,e)=(-t,-c d(t)).
Its rational inverse on nonzero twist representatives is
    (s,e) -> (-s,-e/d(-s)).
On squareclasses division equals multiplication. Hence this gives an invertible map of the moving twist resolution, and the conjugated recurrence is invertible by retaining the parameter state and twist label. Applying the same forward recipe twice instead multiplies c by d(t)d(-t), which need not be a square. At t=3/4 this product has v_19=1, as checked exactly below. In particular do not identify forward recipe with its inverse.

## 2. Rigidity of the normalized rational circle family

Suppose V_t=E_t^(d(t)) is Q-isomorphic to E_s for some rational circle parameter s (including infinity with its projective meaning). An isomorphism of short Weierstrass equations in characteristic zero fixing the origin has only rational scaling x=u² x', y=u³ y', u!=0. Thus for q=d(t)/u², with either orientation of the scaling absorbed in u,
    A(s)=q² A(t), B(s)=q³ B(t).
Since A²+B²=1 at both parameters, 1=q^4 A(t)^2+q^6 B(t)^2. For real |q|>0 this right side is strictly increasing in |q|, equals 1 at |q|=1, so |q|=1. Therefore q=+1 or -1. It follows that d(t) is a rational square or the negative of a rational square, respectively, and s=t or s=-t. Conversely those two squareclass conditions suffice by the rational scaling and the usual reflection identity E_-t=E_t^(-1). This excludes an arbitrary rational reparameterization as an escape from the twist, not just the specific reciprocal map.

## 3. Finiteness over the entire circle, not only the orbit

Symbolic exact expansion gives
    d(t)=64 N(t)/((t²-1)^3 (t²+1)),
    N=46647 t^8+11663 t^7-92304 t^6-11634 t^5-54 t^4
      -11640 t^3+92376 t²+11665 t-46665.
Its squareclass is that of H(t)=N(t)(t^4-1), since d/H=(8/((t²-1)^2(t²+1)))². H has degree 12 and gcd(H,H')=1 over Q, checked by exact SymPy polynomial gcd. In particular N(1)=54, N(-1)=-54 and remainder of N mod t²+1 is 8t-144. Therefore each smooth projective hyperelliptic curve w²=H(t) or w²=-H(t) has genus 5. Faltings gives finitely many rational t with d(t) square or negative square. Thus only finitely many specializations of V_t are Q-isomorphic to ANY member E_s of the original rational circle family, even before restricting either parameter to the original orbit. Undefined twists and excluded t=+/-1, infinity are at most finitely many exceptional parameters and do not affect this statement. This is an ineffective finiteness result, not an enumeration. It does not exclude infinitely many pairs with matching signs or ranks, or other correspondences weaker than rational isomorphism.

## 4. Exact arithmetic replay

Executed SymPy expansion, gcd(H,H')=1, gcd(N(t),N(-t))=1, and evaluation:
    d(3/4)=16125433152/8575
    d(-3/4)=1528889664/343
    product=24654008073615740928/2941225
    numerator factors 2^12*3²*19*1259*1811*3511*4397
    denominator 5²*7^6.
In particular the double-forward map is not an involution even on the original 2P specialization. No independent root-number engine, full CI or human review. The prior opposite-sign pair theorem remains intact; reversible decorated coordinates alone do not identify which family has infinitely many positive signs.
