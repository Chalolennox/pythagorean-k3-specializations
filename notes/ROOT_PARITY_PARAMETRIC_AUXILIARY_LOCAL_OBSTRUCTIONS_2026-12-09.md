# Local obstructions to parametrized auxiliary elliptic laws

AI-authored, independent review pending. Continues 1ffcde8. These obstructions concern the particular all-second-field-split quartic family, NOT the full weak primitive multinorm problem or every varying family.

For projective lambda=(a:b), let
A=39a^4+16a^3b-108a^2b^2+108b^4,
B=31a^4+232a^3b+540a^2b^2+432ab^3+108b^4.
The auxiliary parameter fibre at rational t is w^2=2t(A t^2-B). Scaling a,b by a common scalar scales RHS by a fourth power, so take a,b 2-adically integral with at least one odd. Direct expansion gives:
- a odd: A and B odd, both congruent 7 mod 8;
- a even, b odd: v2(A)=v2(B)=2, A/4=B/4=3 mod8.
Thus their valuations agree and are even. If j=v2(t)!=0, write t=2^j eta with eta a 2-adic unit.
For j>0 the term -B dominates At^2; for j<0 the term At^2 dominates -B. Consequently valuation of 2t(At^2-B) is respectively 1+j+v2(B) or 1+3j+v2(A). It must be even, forcing j odd. After removing this power of 2, the unit is eta times one of {1,5} mod8 for j>0 or {3,7} mod8 for j<0. This includes j=+/-1, where the smaller term changes the residue by 4. Both possibilities are attained by (a,b)=(1,0),(0,1). Therefore the local Q2 fibre is soluble iff j is odd and eta=1 mod4 for j>0, or eta=3 mod4 for j<0. No claim here for j=0. No degenerate zero RHS for j!=0, since the two terms have different valuations.

For every even n on the original nP branch, 2P=(1/4,-5/8) is in the formal kernel at 2; hence x(nP) has negative even valuation and t=1-x has the same valuation. All even n fail, independently of exceptional primes or search height. In particular n=6 fails although its full weak multinorm succeeds. Odd n=3 and 9 also fail: (j,eta mod8)=(3,3),(4,7).

At an odd prime p where B has no projective root over F_p, take p-primitive a,b. If v_p(t)>0 is odd, B(a,b) is a unit, At^2-B a unit, and 2t(At^2-B) has odd valuation. Direct enumeration of B(x,1) for x=0..p-1 and B(1,0)=31 verifies no projective roots at 7,19,47. These are additional obstructions, unrelated to forbidden sextic hits.

Actual Python Fraction elliptic recurrence at n=1..39, exact valuations and normalized units: every n=2..39 fails at one of 2,7,19,47. Only six pass Q2: n=5,11,15,21,27,37, with (j,eta mod8)=(3,1),(3,5),(5,5),(3,5),(3,1),(3,1). They fail respectively at p=7,7,47,19,47,7 with v_p(t)=1 in each case. n=1 axial excluded. This is a finite exact test, not a proof every odd n fails.

Independent SymPy check of previous quartic identity and invariants: for f(z)=A_z*s-B_z, standard binary quartic invariants I=15552(4s^2+3s+2), J=-373248(83s^3+102s^2-48s-29), disc=2^18*3^9*23*g(s)^2. Jacobian j-invariant=186624(4s^2+3s+2)^3/(23*g(s)^2). It is non-isotrivial; twisting by 2t does not change j. No universal rational point follows from discriminant being a constant times a square. Prior parameter family cannot cover n3,6,9 even if parameter-dependent exceptional primes are allowed, by Q2 alone.

Recommendation: discontinue this degree-one representative family as an explanation of original successes. Vary the actual two-norm allocation (including primes split only in the fixed -3 field), not only the second-field square certificate. The full primitive equation is still exact and no new successful original index or infinitude proof is claimed. Main and PR83 unchanged.
