# Torsion-free rational translates and improved shrinking-strip lower count

AI-authored; independent review pending. Continues b432eaf. Strong neutrality, original p^-2 weights. Actual Python/SymPy finite-field computations over F_2621, exact Fraction sums on existing active prime table, replay code commit 04a45414880e4ddbc94420e612cc6a3bade1a8cf. No new exact neutral index, no infinitude proof. Main and PR83 unchanged.

## 1. No torsion point on any rational translate of sextic divisor

J:y²=x³-2x²+2x, h(x)=x^6-6x^5-15x^4+100x³-189x²+162x-54, D the twelve points h(x)=0. Claim: Q-Q0 is nontorsion for every Q in D and Q0 in J(Q).

Irreducibility of monic h follows from exact modular factorization into irreducible degrees 3,3 at5 and 2,4 at29, incompatible with any proper rational factor. Explicit factors mod5: x³+x²-2x+1, x³-2x²-x+1; mod29: x²-2x+12, x^4-4x³-6x²-9x+10. SymPy verified these factorizations. At prime2621 (small prime, good reduction), all twelve D points have distinct reductions, all rational over F_2621. Actual enumeration gives #J(F_2621)=2680=2³*5*67, ord(P)=1340. For one sign at each x, coordinates and orders:
(65,451):268;
(271,1240):1340;
(1072,627):670;
(1551,943):1340;
(2352,597):10;
(2558,555):134.
For every one of all 2680 possible centers C in J(F_2621), exact scalar multiplication and order calculation give empty intersection of the six sets {ord(Q_i-C),ord(-Q_i-C)}. Also separately checked all 1340 centers in <P>, same result.

Proof: if Q-Q0 torsion of order m, every conjugate Q^sigma-Q0 has order m because Q0 rational. Since h irreducible, for each of six x-roots some conjugate has that x-coordinate, with one of the two signs. Fix a prime of the splitting field over2621; all x and both ordinate signs reduce bijectively, since mod2621 h splits with simple roots and nonzero y. Good-reduction torsion injectivity on prime-to-2621 part shows every translated conjugate has reduction order equal to prime-to-2621 part of m (the 2621-primary part maps to O since #J(F_2621) coprime to2621). Consequently that order must occur in all six sets for C=red(Q0), contrary to certificate. This proves the assertion without needing irreducibility of ordinate extension. Replay script certifies all centers by finite-field operations, not a numerical order fit.

## 2. Conditional residual order bound

Fix an exactly neutral starting point Q0=n0P (also Q0=O with n0=0) and let M=M_B=lcm(d_p for active p<=B), B>=23. Examine indices n=n0+Mk, 1<=k<=K, so all low-prime contributions vanish. For p>B define g_p=gcd(M,d_p), e_p=d_p/g_p, c_p=#{r in R_p:r=n0 mod g_p}. Along this progression the congruence hits comprise c_p distinct classes modulo e_p, each with at most K/e_p+1 representatives. If c_p>0, there is Q in D with [e_p](Q-Q0) reducing to O at some prime above p: because the hit is Q0+[Mk]P modulo p, and [M]P has order e_p. All D points lift every sextic point outside the fixed discriminant primes, which are <=B.

Choose once a number field L containing all D points. For each positive integer e, let C_e(Q0) be the product over Q in D of norms of denominator ideals of x([e](Q-Q0)) in L. The translated torsion theorem ensures all coordinates exist and C_e is a finite positive integer. If a finite field hit as above occurs, p divides C_e for e=e_p (good reduction, a nonidentity rational point reducing to O has nonintegral x). Standard absolute logarithmic Weil height comparison to canonical height gives log C_e <= [L:Q] sum_Q h(x([e](Q-Q0)))=O_Q0(e²). Therefore for each e and B, the number of compatible primes p>B having e_p=e is O_Q0(e²/log B). This bound is independent of M, crucially not merely a bound in terms of d_p. Constants depend on fixed Q0, not B,M,K. Applies for fixed exactly neutral seed on either branch; for branch nP+T use Q0=n0P+T, same difference relation. Active table in this turn only branch0.

## 3. Improved shrinking-strip theorem

Average the obstruction mass a_n=sum p eligible at n p^-2 over K terms of progression. Nonnegative sums, exact finite hit count, |R_p|<=12:
 (1/K)sum_{k<=K} a_(n0+Mk)
 <= sum_{p>B,c_p>0} (c_p/p²)(1/e_p+1/K).
For e<=R use prior bound on number of compatible primes at e, giving
 O_Q0((R²+R³/K)/(B² log B)).
For e>R, standard prime tail sum p>B p^-2 = O(1/(B log B)) yields
 O((1/R+1/K)/(B log B)).
Taking R=floor(B^(1/3)), K>=R, gives
 (1/K)sum a_(n0+Mk) = O_Q0(B^-4/3/log B).
At least K/2 indices have a_n at most twice this upper bound, by Markov. Uniform local zero theorem from 5397d0d gives two zeros with |Im z|=O_Q0(B^-2/3/sqrt(log B)) at each such index, including real double zero if a_n=0. Disjoint disks radius1/8 avoid double counting.

Fix 0<epsilon<1, X positive integer and B=(epsilon/2)log X. By Hasse and prime number theorem, M_B<=X^epsilon for X large; choose K=floor((X-n0)/M_B), which is >=R for large X. Therefore
 N(X,C_epsilon,Q0/((log X)^(2/3)*sqrt(log log X))) >>_epsilon,Q0 X^(1-epsilon).
Enlarge C for strict strip inequality. This improves b432eaf exponent1/2 to2/3 for the SAME original p^-2 function. The use of progression conditional average rather than pointwise sum is essential. An analogous theorem for weights p^-sigma (fixed sigma>1) has average O(B^(2/3-sigma)/log B), zero heights O(B^(1/3-sigma/2)/sqrt(log B)), since same balance R=B^(1/3). Changing weights also shrinks arithmetic separation threshold; no implication for exact neutral count.

By exact rounding formula from b432eaf, at any slightly larger height within a fixed factor of the improved strip and not coinciding with a zero height, U_X'(y)/(2*pi) >= (1/2)N(X,delta)-25y/(3*pi) >> X^(1-epsilon). The derivative bound is unconditional at this scale, not at exp(-C X²). The new argument does not control isolated high-order eligible primes on every index, and there is no lower count at the exact arithmetic scale.

## 4. Exact conditional exposure in existing 100k table

Actual Fraction summation over previously generated list of642 active primes up to100000. For B below that cutoff, compute c_p,e_p and sum c_p/(e_p*p²) on each progression. This is exact periodic conditional mean for omitted primes B<p<=100000, not a certified estimate of full infinite tail; report decimal rounding. For comparison also unconditional partial tail mean sum |R_p|/(d_p*p²). No fresh finite-field generation of full table this turn.
B,n0,compatible primes,min e,conditional mean,unconditional mean:
83,0,477,92,8.55034993987238e-7,2.091890839889613e-6
83,9,480,92,8.550475937527019e-7,2.091890839889613e-6
149,0,282,89,3.5088907356708645e-7,1.0194380760715954e-6
149,9,311,23,1.3891536654182032e-6,1.0194380760715954e-6
197,0,266,89,3.507797086230683e-7,4.592811425050874e-7
197,9,289,25,2.69500916678158e-7,4.592811425050874e-7
307,0,264,89,9.040634180109138e-8,1.989083289939255e-7
307,9,287,25,9.127549856181103e-9,1.989083289939255e-7
1000,0,243,125,1.1714309322993503e-8,1.9512465027238004e-8
1000,9,262,25,8.766681461514497e-9,1.9512465027238004e-8
10000,0,100,317,1.4186631293332305e-10,3.314376652572657e-10
10000,9,116,317,1.2334426764659832e-10,3.314376652572657e-10.
Conditional mean need not be below unconditional mean, as B149,n0=9 demonstrates. Thus cannot assume prime independence or transfer unconditional average to sparse progression. The translated torsion/order argument resolves this particular gap in conditional weighted tail estimates. Exact real neutrality infinitude remains unresolved.
