# Unconditional quartic fibre theorem via an explicit conic

AI-authored, independent review pending. Continues 71c1cd4. Removes the conditional Sha step for ordinary rational solubility and for lifting all admissible local unit conditions on a fixed t. Does not prove infinitely many weakly successful original orbit indices.

## 1. Smooth conic defined over Q in every nonaxial fibre

D(T)=T^6-30T^4-24T^2-1, d(T)=6T(T²-1), K=Q(theta), D(theta)=0. L_r is the representative of d(theta)r² of degree <=5. X_t in P6 has equations [T^5]L_r=0, L_r(t)=w². As in 71c1cd4 the pencil determinant has seven simple roots (one w-axis, six eigenvalues D(t)/(t-theta_i)), so X_t is smooth geometrically integral, non-conical.

Take the projective plane with r=a+z theta(theta^4-30theta²-23), coordinates (a,z,w). Actual SymPy exact remainder yields
 L_r(T)=6[T(T²-1)a²+2(T^4-1)az+T(31T²+23)z²].
In particular the quintic coefficient vanishes identically. The determinant of the ternary form L_r(t)-w² is exactly 36(t²-1)D(t), verified by Hessian/2 determinant. Thus this plane cuts out a smooth conic defined over Q for every rational t != ±1. The conic need not have a rational point itself.

Per Salberger, On the arithmetic of intersections of two quadrics containing a conic, arXiv:2305.02289, Theorem 3.4 (and Theorem 3.1), proves smooth Hasse principle AND weak approximation for geometrically integral non-conical intersections in P^n, n>=6, containing a smooth k-conic. Read the actual theorem statement and proof in https://arxiv.org/abs/2305.02289 (web-rendered full text, lines 155-206); corroborated by J.-L. Colliot-Thélène, Crelle 806 (2024), 147-185, DOI 10.1515/crelle-2023-0081, abstract. No Sha finiteness, Schinzel or GRH hypothesis. All conditions verified above. Consequently X_t satisfies HP and WA for every rational t != ±1. Prior appeal to the conditional Morgan-Skorobogatov theorem is unnecessary.

## 2. Ordinary rational solubility on ALL multiples of six

Replay of 71c1cd4: actual SymPy exact polynomial remainders and discriminant/resultant, Fraction local evaluation, modular elliptic addition at 3,23, verify all twelve exceptional local witnesses for n=2,3,6,9, all PASS. At 2, n even implies v2(t)<=-2; L2 as in 71c1cd4 square. At 3, n divisible by3 implies v3(t)<0; L3 leading valuation4 unit1, other valuations>=4, hence square. At 23, three quartics L2,L3,L23 in 71c1cd4 suffice for every reduction class n mod10, not merely n=6 mod10. At O test leading coefficient (scale by t^4), elsewhere evaluate at reduced t. Actual residues (n,t,L2,L3,L23):
0,infty,5,13,2
1,0,3,10,6
2,18,16,2,3
3,16,16,12,11
4,22,2,20,16
5,1,6,5,21
6,22,2,20,16
7,16,16,12,11
8,18,16,2,3
9,0,3,10,6.
Each row has a nonzero square mod23. At all other primes and real place apply 71c1cd4 trace local proof. Thus X_{t_n}(Q) nonempty and WA for EVERY positive n divisible by6; also n=2,3,9 by individual witnesses. There are infinitely many ordinary rational quartic laws on original orbit unconditionally. This is not an admissibility result: e.g. n=12 has p83 forbidden and nonetheless rational quartic points.

## 3. Exact admissible quartic equivalence

For each t with ordinary local solubility at S={2,3,23}, assume t!=±1. At p outside S with p|F and (-3/p)=-1, require the open condition on projective fibre X_t(Q_p) that on integral primitive r,w coordinates, r(t) is a p-unit. At these p t integral and D simple mod p. The local trace theorem in 71c1cd4 gives such points iff d(t) is square mod p; it gives ordinary points without this condition even if d nonsquare. There are finitely many such primes for each t. Salberger WA now imposes ALL these local unit conditions simultaneously on a rational point. After globally primitive integral normalization, r(t) is still unit at the selected places (p-local primitive reps differ by unit). Conversely such a global r certifies absence of common-inert good primes. Hence admissible quartic witnesses are equivalent to weak norm support avoidance, for every locally soluble t, in particular for n divisible6 and n=3,9. No extra global arithmetic obstruction in quartic parameter fibre. This differs from quintic theorem only in the auxiliary curve remaining genus one.

One can choose genuine separable degree4 representatives and w nonzero using WA: over Qbar the coefficient map r->L_r is diagonal squaring at six distinct roots composed with invertible linear interpolation, so all degree<=4 L occur and at fixed t each has some w. Thus the excluded degree<4, discriminant=0, w=0 loci are proper. A nonempty real open subset of smooth geometrically integral X_t is Zariski dense; choose a real point outside these loci and approximate it as well.

In fact can impose positive rank of the auxiliary curve: use the two rational points (t,±w), origin one, and require their difference not torsion. By Mazur, torsion order <=12; each order condition is a closed locus on the open smooth family of pointed quartics. None is universal: over Qbar any degree4 separable L occurs, and one can choose a genus-one double cover of P1 with fibre at t consisting of O and an infinite-order point (e.g. on a positive-rank elliptic curve over Qbar use degree2 linear system |O+P|, move target coordinates so this fibre is t and infinity is a different unramified fibre; quartic model). Thus all torsion loci are proper, and real WA avoids them along with previous proper loci. This shows existence, not explicit coefficients. Varying the real choice yields infinitely many distinct quartic laws modulo scalar square scaling: coefficient map finite on projective space over Qbar (coordinatewise squaring), and X_t(Q) Zariski dense by WA.

For a weak-success seed t0, any such quartic law yields infinite weakly neutral full-circle t: take primitive integral r polynomial by scaling, exceptional primes among S and Res(D,r) finite. For each first-inert exceptional good p retain a p-adic neighborhood of t0 where either no sextic hit or d square at a hit (possible by weak success at seed and continuity of projective evaluation). Outside exceptional primes the square-law identity ensures d split at hits. Take multiples of the infinite-order difference in an open subgroup of the auxiliary elliptic group at finitely many primes, translated by seed. Compactness gives a nonzero arithmetic step meeting all neighborhoods; distinct rational points give infinitely many distinct t (degree2 map). Therefore each established weak original success is contained in infinitely many positive-rank auxiliary elliptic laws, each with infinite weak circle solutions, but finite intersection with J by distinct branch sets. This is NOT evidence that the union covers infinitely many original points; it covers exactly known weak successes on the adelic progression (and any further weak successes).

## 4. Quantitative exceptional-prime obstruction

At a forbidden p outside S with e=v_p(F)>0, let alpha be the p-adic sextic root congruent t and decompose K_p=Q_p x K'_p. For integral r,w, the evaluation identity is w²=A r_alpha²+D(t) Tr'(c/(t-theta) r'^2), where A=d(alpha)D(t)/((t-alpha)D'(alpha)) is a unit reducing to nonsquare d(t). The valuation of w²-A r_alpha² is 2 min(v_p(w),v_p(r_alpha)) when not both zero (anisotropic unramified binary form); hence both valuations >=ceil(e/2). Since t-alpha has valuation e, r(t) has valuation >=ceil(e/2) as well. Norm(r)=Res(D,r) then divisible by p^ceil(e/2). Consequently for B_bad=product of full p^e at common-inert hits, B_bad divides Res(D,r)^2. Nonzero r degree<=5 implies resultant nonzero, and |Res|<=C H(r)^6 gives H(r) >= c B_bad^(1/12). This does not imply that any forbidden prime exists, nor a useful upper bound; it quantifies forced vanishing.

Main and PR83 unchanged. Independent review pending. No new weak-success index, explicit global quartic at 3,6,9 not computed; the unconditional existence and WA are theorem-based.
