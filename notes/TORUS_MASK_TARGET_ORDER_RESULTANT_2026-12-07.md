# Deterministic mask formula, target-order square-lift exclusions and a summable small-target sector

AI-authored proof given and executed finite arithmetic; independent mathematical review pending. Continues TORUS_EXCEPTIONAL_MASK_AND_RARE_ORDER_TAIL_2026-12-07 and TORUS_EXCEPTIONAL_ORDER_CERTIFICATE_2026-12-06. No assumption about H and no proof of full G or K variation. Only original nP branch. All primes below refer to p>=5,p!=23 unless stated.

## 1. Exact arithmetic formula for the grouped mask

Write w_r^prim for the valuation-preserving primitive division-polynomial part, to avoid confusing it with the previous residue count b_r. For a residue h represented by 1<=h<r define G_(r,h)=gcd(w_r^prim, F_h), taking positive gcd. The homogeneous sextic may use the primitive t fraction or the division-polynomial coordinates; valuations at these primes agree. At p|G_(r,h), v_p(G)=min(s_p,e0), where s_p=v_p(w_r) and e0=v_p(D(t_h)). The baseline in the depth law is exactly min(s_p,e0). Therefore
 C_r(h)=product_(p|G_(r,h), v_p(G)>0 even) (-2t_h/p).
C_r(0)=1, since reduction O cannot hit. This formula includes parity cancellation across different primes of the same order at the same residue. In particular C_r(h)=C_r(r-h) since [r]P reduces to O to depth s_p and the x-coordinate is even. Neither h=0 nor h=r/2 (if r even) can contribute: at any 2-torsion reduction the t-coordinate is 1 or a root of t²+1, and D there is -54 or -8. Hence b_r is even. Pairing h with -h does not imply cancellation at an individual index, and no universal same-order cancellation is proved.

## 2. The target order is a sharper restriction

On a square-hit disk at an exceptional prime let A be the Hensel lift of the sextic point reducing to hP. Then A=hP mod p² and [r]P=O mod p². If m=ord(A mod p)=r/gcd(r,h), then [m]A=O mod p², by multiplying the congruence by m. This is stronger than [r]A=O mod p² and does not require a bound on the size of p or r.

Let H(X)=D(1-X) (monic sextic), f_m(X)=psi_m(X) for odd m, psi_m/(2y) for even m. For the simple affine targets y is a unit. The integer L_m=Res_X(H,f_m) is nonzero by nontorsion of all geometric targets. At a degree-one target place, [m]A=O mod p² implies p² divides f_m(x(A)) (division-polynomial denominator law at good reduction and unit ordinate), hence p²|L_m. This follows also directly from the product formula for the resultant, since the roots of H are algebraic integers and the degree-one root contributes a factor of valuation >=2. The converse does NOT hold: repeated rational-prime factors of the norm may come from distinct target places. Do NOT strip all factors of lower-order resultants when using this test: different target roots at the same p can have different orders.

## 3. Executed finite target-order certificate

Computed f_m modulo H with exact SymPy polynomial arithmetic, using the normalized division-polynomial recursion, and raw resultants with only 2,3,23 stripped. Factored the resulting integers for m=2..6, checked multiplicative reconstruction and verified the listed 13 distinct primes by complete trial division up to their square roots. Results:
 m=2: 1
 m=3: 19*797*7351
 m=4: 7*103*257*96001
 m=5: 1303*109386611*129482728939
 m=6: 19*797*4073*5273*7351*4573216980961.
All are squarefree. Thus no simultaneous exceptional square hit can have target order <=6, for ANY prime size or ANY r. Order one is impossible for an affine target. This complements the earlier certificate for r<=450, which bounds the order of P rather than the order of A. In particular 797 appears among the target-order-3 norm factors but cannot contribute: r_P=136, and no order-three point can lie in its cyclic group. The earlier prime scan also found no sextic hit at 797.

Reproduction: code/verify/torus_target_order_resultant.py. Local arithmetic and a separate trial-division check were executed; the repository script combines them. No Magma run. Computed larger resultants as exploratory diagnostics only: m=7 has a 46-digit probable-prime good part (not rigorously certified), m=8,9 have unresolved composite cofactors. No global exclusion claimed at m>=7.

A useful exact example of the norm-place distinction: at m=9, the good resultant contains 229². The two x roots of H with f_9=0 mod229 are 53 and 178; Hensel lifts modulo 229² are 50433 and 2010. The f_9 values there modulo 229² are 50838 and 30228, respectively, both nonzero multiples of 229. Their ordinates are rational mod229. Thus the repeated norm factor 229² does not give depth-two lifting at either place. At p=19 the lifted x=3 root (307 mod361) has f_9=0 mod361, but y²=15 mod19 is nonsquare; the x=18 root also has nonsquare ordinate. Hence neither contributes a degree-one point of J at p=19. These are exact checks at known factors, not a full factorization of L_9.

## 4. Unconditional summable part of condition G

Let d_p=r_p/599^v_599(r_p) be the prime-to-599 part, as in the previous note. For each contributing baseline hit class h, define m=r_p/gcd(r_p,h). By the target-order condition above, p divides L_m (indeed p² does). Fixed target heights give log |L_m|=O(m²) using the normalized division polynomial evaluated at the fixed algebraic target; alternatively use the norm of the denominator ideal of [m]A, whose logarithm is O(m²) by canonical height comparison. The denominator ideal approach avoids any estimate on the sizes of division-polynomial coefficients. Since the target field and points are fixed, the total log p mass of distinct p supporting target order m and a simultaneous exceptional square hit is O(m²). There are at most 12 hit classes per p, so this bound also holds counting classes, with a constant factor.

For any eta>0 restrict to the sector
 d_p >= m³ (log(2m))^eta.
By Hasse p>>r_p>=d_p (adjust constants for small primes). Consequently each such p has log p >> log(2m), and the sum of 1/d_p over the corresponding hit classes with fixed m is
 << m²/[m³ (log(2m))^(1+eta)].
This is summable over m>=2. Taking a union bound on the XOR of masks of each exact r proves G for the masks formed only from this sector:
 sum_r b_r^(small-target)/(r/599^v_599(r))<infinity.
Here b_r^(small-target) counts residues surviving parity after restricting to the sector, not the full b_r. Thus these masks may be included unconditionally in the profinite nonconstancy and order-cutoff transfer arguments alongside the rare corrections. They cannot supply the missing compensation by themselves. All remaining deterministic masks have m³(log(2m))^eta>d_p for the chosen eta. No claim about how frequent this remaining sector is. In particular the generic target order m comparable to r is not controlled.

The original same-order symmetry, finite certificate, and small-target summability do not prove full G, and very large high-order rare divisors remain unresolved. Main and PR83 unchanged.
