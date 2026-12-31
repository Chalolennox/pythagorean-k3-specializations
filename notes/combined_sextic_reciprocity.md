# Reciprocity for the combined sextic and a four-twist identity

2026-12-22. Unconditional derivation, pending independent review. This concerns the two torsion translates of the driver in eligibility_isogeny_rank_intersections.md. The auxiliary twists below differ from the octic companion.

## Statement

Write E_0 and E_T for the original family at t=1-x and t'=1-2/x, with (x,y)=nP, P=(1,1) on J, n positive. Put X=x-2+2/x=a/b in lowest terms, b positive. Define

    G = 27a^6 - 999a^4 b^2 + 2030a^3 b^3 - 1365a^2 b^4 + 312a b^5 - 32b^6
    c = 2(a-b)
    N = |G| stripped of all 2 and 3 factors.

Let N_i be the positive absolute homogeneous sextic value on branch i, also stripped at 2 and 3. The preceding note gives N=N_0 N_T and gcd(N_0,N_T)=1. The eligibility symbol at every p dividing N equals (c/p) because b is a square. Let J_i=(c/N_i), with the Jacobi symbol of denominator one equal to 1. Then

    J_0 = (-1)^([2|n]+[3|n])
    J_0 J_T = (c/N) = (-1)^([n = 2 or 7 mod 9]).

The second law has exact period nine. It implies exact period eighteen for J_T. For n=1 both N_i=1 and c=0. For the twist formula alone use c=1 at this index.

Take k in {+1,-1,+5,-5,+11,-11,+17,-17} congruent to N modulo 24 and let d=kN. For a curve E define

    B(E) = W(E) W(E^(c)) W(E^(d)) W(E^(cd)),

where superscripts denote quadratic twists, counted with repetitions. For every nonzero rational q we prove B(E_i^(q))=J_i. The two branches may use different q, including their respective octic companions. Thus B(E_0) B(E_T) is given by the period-nine law. This computes an actual product of global signs without extracting the squarefree part of N. It does not tell us an individual sign without additional information.

## Combined reciprocity proof

Both x and X are rational squares. For x use the usual descent map with kernel the dual-isogeny image, since x(P)=1. Equivalently the product of the three x-coordinates on a nonvertical chord is the square of its intercept. For X use X=(y/x)^2. Thus a and b are squares. The point 2P has x=1/4 and reduces to infinity at 2, while P reduces to a nonsingular point with x=1. Thus odd multiples have odd unit x and X, and even multiples have negative 2-adic valuation of x and X. In particular a is odd, and b is odd for odd n and divisible by four otherwise.

For n>1 take the Hilbert symbol

    (2(a-b), -3G)_v.

At p>=5 dividing a-b the second entry reduces to 81 b^6, a nonzero square, because G(1,1)=-27. Thus the product over p>=5 is exactly (c/N). At infinity, X<1 implies 1<x<2, so both t and t' are in (-1,0), and both sextics are negative. Their product is -2G/b^6, so -3G>0. This handles the only case with negative first entry.

At 2, G is 5 modulo 8 for odd n and 3 modulo 8 for even n. In the first case -3G is a square. In the second it is 7 modulo 8 and a-b is 1 modulo 4, giving symbol +1 by the dyadic formula.

On L with Y^2=X^3+4X^2-4X the image point R=(1,-1) has 2R with X=25/4 and 3R with X=1681/441. The curve has good reduction at 3, R has order three modulo 3 and 3R lies in the formal group. Thus 9R reduces to the identity modulo 9 (the linear term of formal multiplication by three is 3z). For 3|n we have 9|b, a is a unit, and v_3(G)=3 from the displayed polynomial, so the symbol at 3 is +1. Otherwise b is a unit, and the X values of R, 2R, 4R modulo 9 are 1, 4, 7 respectively (X(4R)=474721/384400). Put z=(X-1)/3. Then

    H(z) = G(1+3z,1)/27
         = 729z^6 + 1458z^5 - 1782z^4 - 1426z^3 - 288z^2 - 18z - 1
         = -1 - 4z^3 mod 9.

The local entries up to squares are 6z and -H(z). For z=0 mod 3 the second is a square unit. For z=1 mod 3 it is a nonsquare unit and the first has valuation one, giving -1. For z=-1 mod 3, H=3 mod 9. Both valuations are one, with respective unit parts 1 and -1 modulo 3, giving +1. The unique negative case is n=±2 mod 9. Hilbert reciprocity now proves the formula. It also follows that v_3(G)=4 for n=±4 mod 9 and 3 otherwise.

## Individual branch calculation

Write t=u/v in lowest terms with v>0 on the original branch. Then v and v-u are squares since x is a square. The eligibility class is [2u(v+u)]. Set F=u^6-30u^4v^2-24u^2v^4-v^6. For n>1 use the product of symbols

    (2u(v+u),F)_w (u,-1)_w (v+u,-6)_w.

At p>=5 dividing u or v+u use F=-v^6 mod u and F=-54v^6 mod (v+u), respectively. The corresponding two nontrivial candidates cancel, leaving the product over p>=5 equal to J_0. The real product is +1 by separating u<-v, -v<u<0 and u>0. In the middle case F<0.

For odd n, u=0 mod 8 and v=1 mod 8 since v and v-u are odd squares. Then F=-1 mod 8 and v+u is a square unit at 2. The dyadic product is +1. For even n, 4|v, u=-1 mod 4, v+u=2v-(v-u)=-1 mod 8, and F=1 mod 8. The dyadic product is -1.

At 3, P has order three on reduction. If 3 divides n then 3|v and u=-1 mod 3, giving product -1. Otherwise x=1 mod 3, u=0 mod 3, v=1 mod 3 and F=-1 mod 3. The first two local terms cancel and the last is +1. This proves the stated J_0, and division gives J_T.

## Global root-number proof

The eight k represent all units modulo 24, each its own inverse. Therefore d=1 mod 24 and d is a local square at 2 and 3, so the four factors cancel in pairs there. The real contribution is +1. The sextic D(t)=t^6-30t^4-24t^2-1 has no roots modulo 5, 11 or 17 by direct enumeration. Thus k is coprime to N.

For p>=5 the family y^2=x^3+4A x-8B, A=(1-t^2)/(1+t^2), B=2t/(1+t^2), has j-invariant 1728(t^2-1)^3/D(t). At a sextic hit both 1+t^2 and 1-t^2 are units (D at t^2=-1,1 equals -8,-54). The model has multiplicative reduction. Elsewhere j is integral, including t with a pole, so the reduction is potentially good. For potentially good reduction a unit twist leaves the sign unchanged at p>=5, as is seen from the minimal discriminant valuation formula. Among 1,c,d,cd the two valuation parities occur with even counts. Each pair of the same parity differs by a unit up to squares. This proves cancellation even at primes introduced by k or c.

At p|N_i, c is a unit and v_p(d)=v_p(N_i) by disjointness. Multiplicative reduction contributes a ratio (c/p) under the unit twist by c. If v_p(d) is even the other pair contributes the same ratio. If odd the two twists by d and cd have additive potentially multiplicative reduction and the same sign (-1/p). Thus the local product is (c/p)^v_p(N_i), exactly as required.

References for standard formulas include Serre, A Course in Arithmetic, Chapter III (Hilbert symbols), and Theorem 2.8 of https://doi.org/10.1007/s40993-016-0060-8 (local root numbers).

The same argument gives the claimed uniformity under arbitrary initial twist q. At 2, 3 and infinity nothing changes. At potentially good places the pairing by equal valuation parity still works. At p|N_i with v_p(d) odd, exactly one of q and qd is unramified up to squares, so the two pairs exchange roles when q has odd valuation. When v_p(d) is even both pairs have matching types and their product is +1. There is no coprimality condition on q.

For example, if V_i(q)=W(E_i)W(E_i^(q)) denotes a vertical transfer sign, then

    V_i(q) V_i(qc) V_i(qd) V_i(qcd) = J_i.

This is an exact relation between four transfer signs. Knowing three determines the fourth. The identity includes the anchor transfer V_i(1)=+1 and all repetitions as written.

## What remains for the two original correction signs

With C_i the parity sign of the symmetric difference of the eligible distinct primes and the primes 3 mod 4 of odd valuation, put

    S = sum of v_p(N) over p=1 mod 4,
    U = number of p|N with positive even valuation and (c/p)=+1.

Then C_0 C_T = J_0 J_T (-1)^(S+U). This follows prime by prime. At odd valuation (c/p) counts the ineligible bit, and multiplying by -1 at split primes gives the desired correction bit. At even valuation only the eligible bit survives. This leaves two parity terms for the two original corrections. No independence, squarefreeness, or eventual sign hypothesis is used.

The checker in scripts/verify_combined_reciprocity.py verifies the Jacobi calculations and twist inputs for n=1,...,72 and direct prime parities through n=4. It does not independently compute the global root numbers.
