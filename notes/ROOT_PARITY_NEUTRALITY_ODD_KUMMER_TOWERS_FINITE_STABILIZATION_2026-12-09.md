# Odd Kummer towers and finite stabilization of the sieve exponent

AI-authored; independent review pending. Continues b0ddd20. Strong neutrality, fixed eligible field L=Q(t,y,b) degree24. No new neutral index, no actual orbit asymptotic. Main and PR83 unchanged. Actual local Python/SymPy modular factorization and point arithmetic; standalone replay code 77d9ae7a5a473b29a71ebd783f2874157db1ce66 ran PASS. Prior level2,3 certificates independently replayed. Direct degree81 scan for level9 timed out after partial factor patterns, but theorem below proves the entire ternary tower, not a numerical extrapolation.

## 1. Coprime degree lemma

Fix R=Q-[k]P. If Gal over L acts transitively on each [a]^-1 R and [b]^-1 R, gcd(a,b)=1, the fields of a chosen a-division point and b-division point have degrees a²,b². Compositum degree a multiple of both and at most product, hence product. The points correspond bijectively and Galois equivariantly to [ab]^-1 R, by sending W to ([b]W,[a]W) and using Bezout. Thus transitivity at prime-power components implies transitivity at product. Prior certificate for k mod m applies to all integer k since rational P translates preimages when k changes by m. In particular kappa_6=1/2 unconditionally.

## 2. Exact new prime-level certificates

For each k mod m, use degree-one place of L at rational p supplied by simple t root and nonzero square Y,gamma. At good p not dividing m choose Qbar=(1-t,y), ensure Rbar=Qbar-[k]P is not O or 2-torsion, then factor x([m]V)=x(Rbar). This monic polynomial has degree m² and distinct roots, each identifying one division point. Good reduction makes modular factorization degree sums necessary for any proper factor over L. Different places/ordinate signs permitted.

m=5: p=7,t=3,y=6 for all k, factor degrees [1,24]. p=71,t=16,y=60 except k=3 use y=11, degrees [5,5,5,5,5]. Incompatible proper sums.
m=7: p=47,t=9,y=40 except k=1 use y=7, degrees [7,42]. p=83,t=18,y=77 for all k, degrees [1,16,16,16]. Incompatible proper sums (7,42 versus 1,16,17,32,33,48).
Use standard division polynomial recursion with A=x³-2x²+2x, psi3=3x⁴-8x³+12x²-4, V=2x⁶-8x⁵+20x⁴-40x²+32x-16 (psi4=2yV), psi5=16A²V-psi3³, psi6/(2y)=psi3(psi5-V²), psi7=psi5*psi3³-16A²V³, psi8/(2y)=V*((psi6/(2y))*psi3²-psi5²); x([m]V)=x-psi_(m-1)*psi_(m+1)/psi_m². Direct multiplication checked maps m=5,7 at every finite point for good p in {7,47,71,83} not dividing m. Replay output all transitivity certificates PASS m=2,3,5,7.

## 3. Odd tower lifting lemma

Let q be odd and R a point over L. On the compatible tree of q^j division points choose origins, giving closed affine image G_R in Z_q² semidirect GL2(Z_q). Suppose mod q action transitive and linear image contains -I mod q. Choose g in G_R whose linear part mod q is -I. Its mod q affine square is identity. Sequence g^(q^j) converges q-adically (g² in first principal congruence subgroup in the 3x3 affine embedding, exponent differences divisible by 2q^j) to c=(-I,w), with linear part exactly -I because original linear A=-(I+qB). c has order2. Translate coordinates to its fixed point w/2. For any h in G_R, c h c^-1 h^-1 has linear part identity and is pure translation by -2h(0) in these coordinates. Mod q, h(0) ranges over entire F_q² by transitivity, and 2 invertible. Thus closed subgroup of pure translations surjects mod q and equals Z_q² (Nakayama, or lift basis vectors). Hence all q^j division torsors are transitive. No full linear image required, no assumption of independent affine towers.

Exact linear scalar certificates via characteristic polynomial T²-a_p T+p at degree-one places:
q=3,p=47,#J=56,a_p=-8, exponent4;
q=5,p=7,#J=12,a_p=-4, exponent12;
q=7,p=83,#J=78,a_p=6, exponent8.
In each case T^exponent+1 reduces to zero modulo characteristic polynomial in F_q[T] (computed exact SymPy); Cayley-Hamilton gives Frobenius power -I. Thus every q-power level for q=3,5,7 is transitive for every k. Together with coprime lemma and level2:
 kappa_m=1/2 for all m=2^e 3^a 5^b 7^c, e in {0,1}, a,b,c>=0.
This includes arbitrarily high levels, not just bounded scan.

## 4. Full exponent stabilizes at a finite level

P and Q are independent modulo torsion over L: the squareclass independence from 652d9ab gives automorphism of L over Q(t,b) negating y, thus Q->-Q, fixing P. If uP+vQ torsion, subtract conjugate relation to get 2vQ torsion, so v=0 by translated torsion-free theorem 7242ac6. Then u=0 by P infinite order. J is non-CM (j=128), End over algebraic closure Z. Hence (P,Q) is a nondegenerate point on A=J², meaning its cyclic subgroup Zariski dense; otherwise proper algebraic subgroup identity component supplies nontrivial integer linear relation modulo torsion (Poincare reducibility, End^0(J)=Q).

Use Ribet/Bertrand adelic Kummer theorem for nondegenerate point on abelian variety, precise statement Theorem6.9 in Corvaja, Demeio, Javanpeykar, Lombardo, Zannier, On the distribution of rational points on ramified covers of abelian varieties, Compositio Math. 158 (2022), https://www.cambridge.org/core/journals/compositio-mathematica/article/on-the-distribution-of-rational-points-on-ramified-covers-of-abelian-varieties/775198D2DDCD37DC7E16DF3406EA70CB (publisher HTML checked). For every m, translation image N_m=Gal(L(A[m],[m]^-1(P,Q))/L(A[m])) subgroup of A[m] has index bounded by fixed c. Thus with M=lcm(1,...,floor(c)) (enlarge c to integer if needed), N_m contains M A[m] for EVERY m. No effective value of c computed here.

For any k, an m-division point W of Q-kP can be chosen W=V_Q-kV_P. N_m induces translations by every M times J[m] on W, using independent translations of V_Q from subgroup M A[m]. Put g=gcd(m,M). This translation subgroup equals kernel of [m/g]:J[m]->J[g]. Consequently all fibers of the equivariant map [m/g]:[m]^-1(Q-kP)->[g]^-1(Q-kP) are transitive under Gal(Lbar/L). The orbits at level m are therefore in bijection with orbits at level g. As k runs mod m each class mod g repeated m/g times:
 r_(m,k)=r_(g,k mod g), kappa_m=kappa_g.
In particular kappa_(j!) eventually equals kappa_M, hence kappa_infty is a finite rational number and attained at finite level. This is stronger than monotone existence in extended reals. Also kappa_m=1/2 for every m coprime to M. This does NOT prove kappa_M=1/2, or that only primes2,3,5,7 divide a suitable M. The individual odd tower transitivity result above does not require this unknown M. No uniform limit interchange with prime cutoff X follows.

## 5. Actual unresolved level4 obstruction

At p7, t3,y6, all four k give [8,8] for degree16 polynomial, so only possible proper factor degree is8. Expanded scan every p<300 good, eligible t and both signs, all k=0..3 with Rbar neither O nor 2-torsion:128 exact polynomial factorizations. Intersected possible proper degree sums for each k. Result {8} for all four. This is NOT a factorization over L: cycle partitions of each Frobenius can all admit size8 subset even if global action is transitive. Each fiber has either one degree16 orbit or two degree8 orbits. Hence kappa4 in {1/2,5/8,3/4,7/8,1}. Any genuine decomposition would raise kappa_infty above1/2. For m=4*3^a*5^b*7^c the odd factors all transitive of odd square degree; each orbit of level4 has degree8 or16, coprime, so same compositum argument gives kappa_m=kappa4.

Remaining target: resolve actual degree8 factor over L (or certify transitivity via joint finite Galois group), then higher dyadic powers and other exceptional primes; compute explicit stabilization level. The critical heuristic depends on actual orbit asymptotic and correlations, not solely finite-level invariant. No new neutral index or proof of either outcome.
