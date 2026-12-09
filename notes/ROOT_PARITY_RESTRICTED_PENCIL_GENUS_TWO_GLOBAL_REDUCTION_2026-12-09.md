# Restricted degree-four multiplier global reduction: smoothness, WA, and genus-two pencil

AI-authored; independent review pending. Continues 4c3da64. No unconditional global rational point proved on the restricted P5 fibres and no new weak-success index. Prior ordinary local solubility used as input, not rerun. Actual exact SymPy computations and bounded integer search performed in container this turn.

## 1. Pencil determinant and uniform smoothness

Let D(T)=T^6-30T^4-24T²-1, d(T)=6T(T²-1), r=a+bT+cT²+eT³+fT⁴. Define L=rem(d*r²,D). Set C_i=rem(d*T^i,D), i=0..8. Matrices A=(coeff(T^5,C_{i+j})/6), B_t=(C_{i+j}(t)/6) for i,j=0..4. Thus A=[[0,0,1,0,29],[0,1,0,29,0],[1,0,29,0,894],[0,29,0,894,0],[29,0,894,0,27517]], det A=-2862. X_t^(4) is r^t A r=0, r^t B_t r-w²/6=0.

Exact SymPy determinant and rational substitution lambda=D(t)/(t-z) give
 det(B_t-lambda*A) = 54*D(t)^4*G_t(z)/(t-z)^5,
 G_t(z)=53*t*z^5+z^4-1591*t*z³-29*z²-1243*t*z-53.
 det B_t=-2862*t*D(t)^4. G_t(t)=53D(t).
 disc_z G_t=-11664*H(t), H=1090591890510012668591*t^8+12239981065758979551*t^6+236786313504930*t^4-11190978716*t²+80613.
 Homogenization of H mod2 is u^8+u^6*v²+v^8, nonzero at all three projective F2 points. Thus H has no rational roots. For every rational t !=0, D(t) nonzero by irreducibility, G_t degree5 and separable, its roots distinct from z=t. The full 6-variable binary determinant has the additional simple root at lambda=infinity (Q0, rank5; det A nonzero). Therefore its six projective roots are distinct and X_t^(4) is a smooth complete intersection. Standard simultaneous diagonalization proves smoothness (a singular common zero would lie in a unique eigenline of the pencil, nonisotropic for a nonsingular member).

## 2. Unconditional WA once a rational point exists

Public source actually read: Colliot-Thelene, Retour sur l'arithmetique des intersections de deux quadriques, arXiv:2208.04121 (HTML, Theorem 1.21 and immediately following paragraph, lines 313-330 in returned text). It explicitly recalls CT/Sansuc/Swinnerton-Dyer Intersections of two quadrics and Chatelet surfaces II (1987), Thm 3.11: smooth complete intersections in P^n with n>=5 satisfy weak approximation provided a rational point exists. Thus previous open HP/WA step is reduced to existence of one rational point; WA requires no further assumption. Salberger's smooth conic Hasse principle also applies in P5, unlike his more general possibly singular P6 theorem. See CT Theorem 1.21, and Salberger arXiv:2305.02289. Morgan-Skorobogatov arXiv:2407.16459 conditional HP (assuming finiteness of relevant genus-two Jacobian Sha) applies now that smoothness proved; together with unconditional WA once a point exists, conditionally every adelically soluble fibre from 4c3da64 has rational points and WA. None of this proves infinitely many weak successes.

## 3. No lines even over R; explicit conic criterion

Let C=c+29f, A'=a+(29/2)C+53f, B'=b+29e. Then Q0=2A'C+B'^2+53e²+54f². Nondegenerate five-variable real signature (4,1); w-axis is radical in six variables. X contains no real projective line: the vector space of any line in X projects injectively to the five r coordinates (w-axis not in X), giving a two-dimensional totally isotropic subspace of a form of Witt index1. In particular no rational line and the theorem 'locally contains lines implies rational point' cannot apply at real place.

A smooth Q-defined conic in X spans a rational plane on which restrictions of the two quadrics are proportional, hence some pencil member vanishes identically on that plane. Q0 has maximum totally isotropic vector dimension2 even including radical, so cannot supply a plane. A nonsingular rank6 pencil member must be hyperbolic (Witt index3), in particular signed determinant a square. Its signed determinant is det(B_t-lambda A)/6; for lambda=D(t)/(t-z), modulo rational squares this equals (t-z)G_t(z). Therefore the associated discriminant curve is
 C_t: Y²=(t-z)G_t(z).
 This is smooth genus2 for t!=0. Rational branch point (z,Y)=(t,0) corresponds to Q0 and cannot yield a plane. A rational nonbranch point (including infinity if rational) is necessary for a split nonsingular pencil; not sufficient: its even Clifford invariant must vanish, equivalently the 6-dimensional form must have Witt index3. See CT arXiv:2208.04121 Thm 4.8. A split member gives a rational plane, whose intersection with X is a conic (if not smooth, use CT Thm1.21 allowing conic, or choose general plane in the ruling); then unconditional HP+WA by the cited theorem. No split member found.

## 4. All but finitely many original parameters have no second rational singular pencil member

If G_t(z)=0 at rational z, then t=U(z)/V(z), U=-z^4+29z²+53, V=53z^5-1591z³-1243z. gcd(U,V)=1. Since t!=0 the z=infinity case does not occur (det B_t nonzero), and V=0 is impossible. Pull back original curve y²=(1-t)(1+t²) to z: after multiplying y by V²,
 Y²=V(V-U)(V²+U²).
 Exact SymPy factorization/gcd confirms squarefree degree20: factor degrees 1,4,5,10 all exponent1. Thus smooth projective normalization has genus9. Faltings implies finitely many rational z and therefore finitely many original rational t with second rational singular pencil member. For all but finitely many orbit points, a rational conic on restricted X must come from a nonsingular pencil member, so the genus-two discriminant curve must have a rational nonbranch point with split Clifford invariant. This rules out the obvious branch-point approach generically; does not rule out moving nonbranch points, does not prove finiteness of rational points on X, and no effectivity claimed.

## 5. Exact bounded search

For z=a/b primitive, b>0, t=u/v primitive, square condition on C_t is equivalent to square integer
 N=(u*b-v*a)*(u*(53*a^5-1591*a³*b²-1243*a*b^4)+v*(a^4*b-29*a²*b³-53*b^5)).
 Denominator v²*b^6 square. Actual Python exact loop |a|<=500, 1<=b<=500, gcd(a,b)=1: 304463 candidates per t, require N>0 and use modular square filters mod64,63 then isqrt. At t2=3/4,t3=-40/9,t6=-2047837/2965284,t9=360706316862320/1115133122044881 no positive squares. Points at infinity require -53*t square (leading coefficient of sextic), which is not square at these four t (obvious sign for t2,t9; t3,t6 exact integer square check via numerator/denominator). Branch points excluded by N>0. This is a bounded search for nonbranch rational points, not a rational-point computation or proof of absence. No Clifford evaluations needed because none found. General conditional HP remains available. No new success index, no proof of original infinitude; main and PR83 unchanged.
