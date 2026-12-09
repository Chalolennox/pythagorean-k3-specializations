# Infinite globally safe quartic union via a parameter conic; explicit safe sextic seed laws

AI-authored, independent review pending. Continues 772bbd9 and f962a94. Actual container SymPy, Fraction, exact modular arithmetic and finite search this turn. No new original weak-success index or explicit restricted degree-four multiplier at 6P or 9P.

## 1. Infinite rationally parametrized safe quartics

D(T)=T^6-30T^4-24T^2-1, d(T)=6T(T²-1). Let u,s be rational with u²+3s²=4, and R_u(T)=T²+uT+1. Exact expansion:
L_u(T)=(d(T)R_u(T)²-6T D(T))/T²
=12uT^4+6(u²+31)T³+6(23-u²)T-12u.
For every good first-inert p (p outside {2,3,23}, p=2 mod3), u and s are p-integral: if a negative valuation occurs both have equal negative valuation and the leading units would satisfy U²+3S²=0 mod p, impossible. If p|F(t), t, t²-1 and d(t) are units. R_u(t) cannot vanish mod p: if s unit its discriminant -3s² is nonsquare, and if s=0 mod p its only root is ±1 (D(±1)=-54). Thus L_u(t)=d(t)*(R_u(t)/t)² mod p, with multiplier unit. Every rational square value L_u(t) yields weak support avoidance, unconditionally, without checking moving resultant primes. No off-J substitution of 2t for d(t).

This is a quartic LAW with degree-five multiplier r=T^5-30T³-23T+u, since 1/T=T^5-30T³-24T in Q[T]/D. It is not in the restricted degree<=4 multiplier space. The rational conic parametrization u=2(a²-3b²)/(a²+3b²), s=4ab/(a²+3b²) is complete including u=-2. All u satisfy |u|<=2 and u=0 impossible over Q. Exact SymPy disc_T L=186624*(u^12-24u^10-1947u^8-281216u^6-1131213u^4-17239704u²-362467097), strictly negative on [-2,2] (u^12<=4096). Thus every rational parameter gives a separable genuine quartic. Its coefficients of T³ and T sum to 324, so proportional laws must have equal scale, and T^4 coefficient then recovers u. Hence infinitely many distinct laws even modulo rational square scaling.

## 2. Uniform rational seed and positive rank on infinite parameter subset

L_u(1)=324=18² for every parameter. Shift x=T-1, write L=a*x^4+b*x³+c*x²+d0*x+q², q=18, a=12u, b=6u²+48u+186, c=18u²+72u+558, d0=12u²+48u+696. Use the birational cubic and point formula in b9f4443:
C=c, B=b*d0-4q²a, K=q²b²+a*d0²-4q²ac, X=d0²/(4q²)-c, Y=-(X*d0+2q²b)/(2q). Actual symbolic substitution verifies Y²=X³+C X²+B X+K identically. At u=2 mod11, (C,B,K)=(4,7,2), cubic discriminant=9 mod11, point=(10,8), order=13 by exact modular addition. Mazur therefore proves infinite order for every rational u congruent 2 mod11. For a=1,b=11j (j positive) in conic parametrization, denominators units at11, u=2 mod11, all u distinct. Hence infinitely many distinct positive-rank globally safe laws, each itself with infinitely many weak full-circle points.

There are also explicitly moving seeds, not just the common axial seed T=1. Doubling the above point on the cubic and using x=(2qY+Xd0+2q²b)/(X²-4q²a) gives the rational function T_2(u)=
(u^8+16u^7+220u^6+1744u^5+7600u^4+19072u³-129752u²+651616u+1503076)/
(u^8+16u^7+4u^6-848u^5-5360u^4-15488u³+133336u²-649568u+2748964).
Actual SymPy exact rational function calculation. Nonconstant, hence finite-to-one (at most 8) on Q, so infinitely many distinct successful full-circle seeds T_2(u) on the positive-rank parameter subset, excluding finitely many poles. Example u=2 gives t=658417/437233, w=6009606111186/191172696289; u=-2 gives t=-5/59, w=13122/3481. Exact square verification. These are full-circle points, not claimed original J points. Fixed auxiliary quartics intersect J in finitely many t by Faltings, as before. Also the pullback of J along the fixed moving seed T_2 on rational parameter conic has only finitely many rational points (nonconstant map from rational curve to J impossible; if pullback genus1 possible, do NOT claim finiteness without checking branch locus). We do not use this pullback claim; no original intersection theorem follows from moving seed.

## 3. Tests at original seeds

L_u(t3) and L_u(t6) strictly negative for all real |u|<=2: at t3 derivative positive throughout interval (derivative 12(t^4-1)+12u(t³-t), check endpoint u=2 since t³-t negative) and value at u=2 negative; at t6 quadratic convex since t³-t positive and both endpoint values negative. These comparisons exact by rational substitution; no global claim for other original t. At t9 finite scan primitive 0<=a,b<=500, gcd=1, yielded 152233 positive values, some nonzero Q2 square values, no exact square; evaluate homogeneous integer B²v^4 L_u(u_t/v) with A=2(a²-3b²), B=a²+3b². This is not an exclusion theorem at t9. No new original index, and this family cannot recover 3P or6P.

## 4. Explicit globally safe genus-two laws through EVERY weak seed, including 6P and 9P

This is a complementary enlargement, not an elliptic law. For any weak seed t=u_t/v_t in lowest terms, let M contain full p-powers in F=v_t^6 D(t) for good first-inert p. Choose integer b with b²=d(t) mod M by Hensel and CRT (d(t) unit square at every such p). Then set k=(b²-d(t))/D(t). It is integral at all good first-inert primes: for p|F by lifting; otherwise k=v_t³*(b²v_t³-6u_t(u_t²-v_t²))/F and its denominator divides F. Thus sextic law S_k(T)=d(T)+kD(T) is globally safe at every rational square value, since for first-inert sextic hit k is integral and S_k(t')=d(t') mod p. S_k(t)=b². Conversely any seed lying on such a law with k integral at every good first-inert p is weakly successful. Can vary b in a CRT progression to avoid k=0 and the finitely many singular members (multiple roots require critical point of the nonconstant rational map -d/D). Generic separable sextic genus2, finite rational points on each by Faltings, but union over k covers exactly ALL weak successes on full circle. This exact union has no multiplier-root exceptions, and each member is safe without factoring any new sextic. The construction still requires a weak seed (or square congruences), so no new original infinitude theorem.

Actual CRT computations using main:data/factorizations.json entries 3,6,9, verified F products, Euler square roots, reduced denominators and exact separability by gcd(S_k,S'_k). No new primality certifications of archived factors.
n3 M=7743563, b=1623381, k=-180865252107/307.
n6 M=69736487, b=33662538, k=-11046670826487503281358102193237201979416088704/186799790814290755206455348451169, denominator=631*6907*42860533277935211047396357.
n9 M=15508276722630206721475040889470529134027326854883256141, b=3200465277883696984284840480730826960087859684154211380, k=-1270056353296762983008970591151194798482566065036522120913413499029170771202217206982753300226176106005220367645748890216935025008533162534337520/475932034985514695432249397926119141, denominator=505725298418800171*941088050120417071.
All denominator primes 1 mod3. All three S_k distinct, exact seed square identity and separability passed. Unlike the new globally safe elliptic family, this construction covers known seeds 6,9. No new original index or root-number parity inference. Main and PR83 unchanged.
