# Hilbert class polynomial budget closes the noncyclic damped window: Re z>1

AI-derived; independent review pending. Continues c506640, 1aaafbe and f4574fb. New actual-prime quantitative theorem, improving Re z>4/3 to Re z>1 under same Dedekind GRH and all-level finite-weight mean as previous notes. Uses fixed non-CM j and classical ordinary CM lifting, not new assumptions on point correlations or zero spectra. Gives unconditional tail count for the first invariant of the reduction group itself and bounded limiting common Smith moments for all 0<u<1. Does not prove bounded normalized first moment, convergence at z=1 or z=0, individual rank-one convergence or Problem H. Main and PR83 unchanged. Executed local exact reduced-form aggregate checks, 13 ordinary reductions attached to class-number-one singular moduli, ten rational exponent checks. No class polynomial computation for general discriminants, new asymptotic prime scan or L-values.

## 1. Full torsion and discriminant

Keep J:y²=x³-2x²+2x with j=128, non-CM, good p>=5. Non-CM follows e.g. the known rational CM j list, or the ordinary reductions at 5 and 7 with Frobenius fields Q(i), Q(sqrt(-3)) respectively (CM would give same field at ordinary primes). Let H=J(F_p)/<P,U>=C_A x C_B, A|B, and let g_p be the smaller invariant of J(F_p). Then A|g_p (invariant factors of a quotient of a two-generator finite abelian group). A²|N_p and A|p-1 (full rational A-torsion and Weil pairing); p does not divide A. For ordinary p let O_p=End_Fp(J_p), D_p=disc O_p<0. Full rational A-torsion means pi_p-1 kills J[A], so factors through separable multiplication [A], giving alpha=(pi_p-1)/A in O_p. Since pi is nonreal, alpha is nonreal and Z[alpha] is an order inside O_p. Its discriminant is (a_p²-4p)/A², equal to [O_p:Z[alpha]]² D_p. Thus
 |D_p|<=4p/A².
Same bound holds with g_p in place of A. Supersingular p>=5 have a_p=0, so A|p-1 and A²|N_p=p+1 imply A|2 (indeed same for g_p). Thus supersingular reductions do not affect large-A tail.

## 2. Fixed-j class polynomial budget, unconditional

For each negative quadratic order discriminant D let H_D(X) in Z[X] denote its monic ring class polynomial. Ordinary Deuring reduction/lifting (equivalently canonical CM lift) gives H_(D_p)(j(J))=0 mod p: the geometric endomorphism ring of an ordinary elliptic curve over F_p equals its F_p endomorphism ring, and a lift exists with exactly this imaginary quadratic order. This also follows from the ordinary CM characterization of the roots; p does not divide D_p since a_p is a p-unit. The reference for the class polynomial and its reduction property is Enge, The complexity of class polynomial computation via floating point approximations, Math. Comp. 78 (2009), 1089-1107, and MIT 18.783 Lecture 21, Deuring lifting theorem (search excerpts). The FLINT class polynomial documentation https://flintlib.org/doc/acb_modular/class-polynomials.html and https://link.springer.com/article/10.1007/s40993-022-00400-2 describe standard class polynomials and their height calculation. No assertion of novel classical CM theory.

Because j=128 is non-CM, every H_D(128) is a nonzero INTEGER. Define B(Y)=prod_(0<|D|<=Y) |H_D(128)| over quadratic order discriminants. Every ordinary good p with |D_p|<=Y divides B(Y). Prove the aggregate logarithmic budget
 log B(Y) <<_J Y^(3/2) log(2Y).
Indeed H_D(j0)=prod_(reduced primitive forms [a,b,c] disc D) (j0-j(tau)), tau=(-b+sqrt D)/(2a). In standard fundamental region Im tau>=sqrt(3)/2, the convergent q-expansion of j gives |j(tau)|<=C exp(2pi Im tau), with absolute C (q lies in fixed disk of radius exp(-pi sqrt3)). Thus log|j0-j(tau)|<=C_j0+pi sqrt|D|/a, also when difference small (upper bound is all that is needed). Use all reduced forms, including nonprimitive and duplicate boundary representatives, to majorize aggregate of positive upper bounds. For |D|<=Y, reduced forms satisfy |b|<=a<=c, 4ac-b²<=Y, hence a<=sqrt(Y/3), c<=Y/(4a)+a/4<<Y/a. For each a, O(a) choices of b and O(Y/a) of c give O(Y) triples. Consequently total #triples O(Y^(3/2)), total reciprocal-a mass O(Y log(2Y)). Multiply latter by sqrt Y. This direct aggregate proof avoids requiring a uniform individual class-number or divisor estimate. No class polynomial values for high D need to be computed.

It follows unconditionally, for V>2, p~X,
 sum_(p ordinary, A>=V) log p <= C (X/V²)^(3/2) log(2+X/V²).
Here if 8X/V²<3 no discriminants possible; constants absorb Hasse range. Degree-one eligible target multiplicities bounded, so
 M_X(1_(A>=V)) << X^(1/2) V^-3 log(2+X/V²)/log X,
 M_X(f)=sum_(eligible degree-one places,p~X) f/N_p.
Same holds for g_p over rational primes, and even unweighted bound independent of P,U. Old rank-two denominator count gives M_X<<X V^-4/log X; CM budget stronger throughout V<sqrt X by a power when V polynomially below sqrt X (logs harmless). At V=X^3/10 gives count O(X^3/5) versus old O(X^4/5/log X). This is a new use of classical CM lifting on the current research branch, not a claim that the bound for g_p is new in the literature. Earlier endomorphism note used Cojocaru–Fitzpatrick's near-maximal-discriminant density bound, not this fixed-j weighted tail. Literature checked: https://arxiv.org/abs/2003.01253 and https://arxiv.org/html/2604.21601v1 ; they concern density-one endomorphism discriminants and fixed smallest invariant respectively. No reliance on unverified stronger moment result.

## 3. Common Smith moment improvement

Reuse c506640 positive complete-splitting GRH estimate for s|A,
 M_X(1_(s|A)) << s^(-8+eps)/log X + X^-1/2 log^C X.
Take Y=X^1/4. For 0<u<=1, bound small part A<=Y by sum over actual s=A and majorize with s|A:
 M_X(A^u 1_(A<=Y)) << 1/log X + X^-1/2 Y^(u+1) log^C X.
For large A>Y, split V dyadically and use CM budget. Since u<3,
 M_X(A^u 1_(A>Y)) << X^1/2 Y^(u-3) (absorbing log(2+X/V²)/log X=O(1)).
The two power exponents are identical at this Y, namely (u-1)/4. Thus
 M_X(A^u) << 1/log X + X^((u-1)/4) log^C X.
For every 0<u<1 this yields bounded normalized mean and convergence of that mean by truncating A at fixed B0, fixed-level Chebotarev and letting B0->infinity. For fixed finite A truncation need not know exact A from finite level alone: use divisor truncation via positive Jordan function A^u=sum_{s|A} J_u(s), J_u(s)<=s^u, and tail bounded by A^u 1_(A>B0); latter bounded as above with small-s sum restricted to s>B0, O(B0^(u-7+eps)/log X) plus power saving. Alternatively for the pure g_p moment use linear splitting bound s^-4+eps, which also suffices for u<=1 and yields same power range. Finite mean limit not evaluated. At u=1 only M_X(A)<<log^C X (not bounded normalized mean). This is sufficient for damped tail.

## 4. Actual analytic domain Re z>1

Reuse exact coefficient bound |c_r|<=r gcd(r,A)<=r A from c506640. Set Z=floor X^1/4. For Re z>=delta, 1<delta<3, uniformly X<=Y'<=2X, small r<=Z signed GRH estimate of 93cd25a:
 error << X^-1/2 log^C X sum_(r<=Z) r^-delta sigma_2(r)
 << X^-1/2 Z^(3-delta) log^C X
 = X^((1-delta)/4) log^C X.
Main .5 integral_X^Y' dt/(t log t) from r=1 (half-degree-one normalization). For r>Z, |c_r|r^-delta<=A Z^(1-delta), at most tau(b)<<X^eps divisors of exp D=b<=3X. Apply endpoint moment M_X(A)<<log^C X:
 large tail << X^eps Z^(1-delta) log^C X.
Hence for every c with 0<c<(delta-1)/4, dyadic main plus O(X^-c), uniformly in Re z>=delta, X<=Y'<=2X. For delta>=3 simply use a smaller fixed delta in (1,3). Consequently C_epsilon(z) actual regular-part limit exists locally uniformly and is holomorphic for Re z>1 on both branches under preceding GRH. Two-variable F_epsilon(s,z)-.5 log zeta(s) holomorphic near s=1 locally in that z domain, as prior partial summation argument. For z=11/10 any saving c<1/40, z=101/100 any c<1/400. No actual regular-part value evaluated. This closes entire previously identified noncyclic Smith window for every fixed delta>1.

At z=1 pointwise bound for cyclic common quotient gives |c_r|/r<=1, not decaying. Moreover the critical first moment bound above is merely polylogarithmic. So neither z=1 nor smaller damping is established. To advance below 1, need exploit actual arithmetic support of large positive cyclic primitive coefficients (and signed cancellation), not just improve the smaller Smith invariant. Do not infer undamped convergence, rank-one convergence, or Problem H. This result supersedes the 4/3 analytic boundary, not the underlying coefficient identity.

## 5. Executed tests

Actual container Python: counted all reduced-form triples (including nonprimitive for upper bound) through Y=100,1000,10000,100000 with exact reciprocal-a sums; counts 218,6176,183861,5640393, all aggregate inequalities checked. Factored 128-j_CM for all 13 rational class-number-one singular moduli, tested ordinary good p<=100000 dividing these nonzero integers by exact finite-field square counts, 13 pairs (D,p), checked (a_p²-4p)/D positive square. These tests check necessary Frobenius discriminant relation, NOT computation of actual endomorphism ring, general class polynomials or sufficiency of the relation. Five exact u balances and five delta balances PASS. No new large-prime sample or numerical L-values. Main and PR83 unchanged.