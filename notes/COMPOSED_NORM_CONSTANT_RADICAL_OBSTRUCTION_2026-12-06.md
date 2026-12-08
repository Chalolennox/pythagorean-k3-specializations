# Can the composed norm collapse to sqrt(3)? (2026-12-06)

AI-authored deduction, independent mathematical review pending. Continues COMPOSED_REVERSE_NORM_FIELDS_2026-12-06.md. Clarifies a possible conditional mechanism proposed by the owner. No implication from root-number parity to radical collapse is assumed or proved.

Let F=Q(J), J:v²=z((1-z)²+1), t=1-z, a=3(z-2), b=6(z-1), and z_n=r_n² on the original nP orbit. Exclude the finitely many points where a,b,r vanish or are undefined. Define u=sqrt(b_n)/r_n, w=sqrt(a_n)/r_n, xi=u+w. Then u²-w²=3 and (u+w)(u-w)=3. The two relative norms in the biquadratic case are +3 and -3, and the total norm is 9. These identities hold regardless of W. Taking a square root of a rational norm need not produce a field norm. In particular any norm to Q belongs to Q, hence cannot equal sqrt(3). A relative norm to an intermediate field could equal sqrt(3) only if that field contains it. Equality xi=sqrt(3) would imply u-w=3/xi=sqrt(3), hence w=0, a=0, outside the regular domain. After adjoining sqrt(3), the normalized radical xi/sqrt(3) has relative norm +1 or -1 in the two quadratic directions and total norm 1 (over the enlarged base in the biquadratic algebra). This is already an exact normalization, not an additional constraint imposed by W.

## Fixed square-root containment is impossible eventually

For any fixed rational nonsquare c, sqrt(c) lies in Q(sqrt(a_n),sqrt(b_n)) iff [c] is in the F2-span of [a_n],[b_n]. This also handles degenerate specialized fields. Hence at least one of [a_n]=[c], [b_n]=[c], [a_n b_n]=[c] must hold.

On J, a has two distinct simple zeros (2,±2), b two distinct simple zeros (1,±1), and each has a double pole at O. Thus ab has four simple zeros and a pole of order four. For fixed c the covers
    s²=a/c, s²=b/c, s²=ab/c
are geometrically integral quadratic covers of J, with respectively 2,2,4 geometric branch points. Riemann-Hurwitz gives genera 2,2,3. Faltings implies finitely many Q-rational points on their smooth projective models, hence only finitely many regular n in the union above since nP are distinct. This applies both to c=3 and c=-3, and indeed any fixed finite list of nonsquare constants. The same argument with c=1 proves that for all sufficiently large n the two classes are independent and the specialized compositum is genuinely biquadratic. No effective bound on these finite sets or enumeration is supplied.

Over Q(J) the odd divisors also show that no nontrivial constant squareclass lies in the span of a,b. Thus Q(J)(sqrt(a),sqrt(b)) does not contain sqrt(3) or sqrt(-3). The factorization sqrt(a)=sqrt(-3)sqrt(1+t) is valid in a larger field, but does not put either factor individually in the original compositum.

Consequently a hypothetical eventual W=-1 law cannot be accompanied by eventual containment of sqrt(3) in these *particular* composed fields. If an independent argument derived that containment from H^- it would contradict Faltings, but no such implication is known. Equality of parity signs supplies no equality of norms or squareclasses. The genuine constant relative norms ±3 and full norm 9 do not require H^- and cannot by themselves distinguish W. No new numerical run or factorization; proof uses elementary squareclass theory, Riemann-Hurwitz and Faltings. Main and PR83 unchanged.
