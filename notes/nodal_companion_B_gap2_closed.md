# Gap-two B/B cancellation closed by owner factorization and square-coordinate descent

2026-12-16. Continues c0782f7 and e147065. Owner supplied the complete factorization of the 95-digit obstruction. Exact local container verification completed; all factors proved prime by recursive Lucas certificates, not probable primality. Proof given: for every positive n on the original nP branch, gcd(B_n,B_(n+2)) in {1,3}, with the respective natural densities derived below 16/27 and 11/27. Main and PR83 unchanged. No conclusion about absolute sign infinitude. Independent review pending.

## Complete factorization and certificates

C = p1*p2*p3, where
p1=18388247496629,
p2=585239074882692309867765137,
p3=1739945861985964713922159477883248286470222120571082299.
The exact product equals C in the prior resultant. Also verified the owner's divisor sum, totient and four-square representation by exact integer arithmetic. Distinct primality gives 8 divisors and Mobius -1.

The 55-digit p3 has full p3-1 factorization
2*29*31*18688705268533*6560657690576262724387*7892588394422881.
The last two factors were recovered by executed ECM on a 38-digit residual of p3-1. For the 22-digit factor q=6560657690576262724387, q-1=2*3^3*13*1263659*7395718485677. For p2, p2-1=2^4*2657*4639*6659*18097*24625315549. For each prime candidate n, fully factor n-1 and recursively prove each factor, starting at 2. For each distinct prime q dividing n-1 verify a^(n-1)=1 mod n and gcd(a^((n-1)/q)-1,n)=1 for a chosen witness a. These imply every prime divisor of n is 1 mod n-1, hence n is prime. For p3 the witnesses in the listed order are 2,3,2,2,2,2; for p2 they are 3,2,2,2,2,2. For q above they are 2,3,2,2,2. The executed recursive script proved 68 distinct primes including all other factors of the double resultant.

## Exclusion of p3

p1 and p2 are 1 mod4 and irrelevant to B=mu(H). Only p3 is inert. Recomputed the entire exact double resultant D and its decomposition from c0782f7. With G(x)=N(1-x), q(x,w)=(4x-1)^2 w^2-2(4x^2+17x+8)w+(x-8)^2, R(x)=Res_w(q,G(w)), the monic gcd of G and R over F_p3 equals (x-r1)(x-r2), where
r1=419064334791665718838607367988796736371860683274776494,
r2=331028992914564561785860773603405741770292552920214140.
Both have Euler criterion r_i^((p3-1)/2) = -1 mod p3 (executed exact modular powers). Here x is the original curve coordinate x(nP), NOT the parameter t_n. Indeed G(x)=N(1-x) and the addition biquadratic q uses x=x(Q), w=x(Q+2P), so the roots r1,r2 of gcd(G,R) are candidate reductions of x(nP)=1-t_n. Both are nonsquares. The infinity chart is excluded because the leading coefficient of G is 46647, a unit at p3.

On J, x(nP) is a rational square: x(P)=1, and a nonvertical line through nP and P (tangent when n=1) with intercept b meets J in three points whose x-coordinate product is b^2. Thus x(nP)x(P)x((n+1)P)=b^2. No point here is O or T, since P is nontorsion, and a vertical line cannot occur for positive n. Induction proves the square property. At any prime where the reduced x-coordinate is finite and nonzero, it is consequently a square unit modulo p. Therefore neither r1 nor r2 is accessible on the original orbit. No elliptic discrete logarithm or group-order computation is needed. In particular p3 cannot divide both H_n and H_(n+2).

At 23, the exact order-10 orbit and all nonzero H residues were independently replayed. All other primes in D except 3 are split or 2. Consequently gcd(B_n,B_(n+2)) divides 3 for all n. Here B_n is squarefree by definition. This resolves the finite candidate set completely.

## Ternary density

Replayed the 81-class computation in c0782f7 exactly: 30 classes have both valuations fixed odd, four unresolved classes are n=4,6,73,75 mod81, with respective truncated valuations (1,>=5),(>=5,3),(3,>=5),(>=5,1). All other classes have a fixed even valuation. The formal-group simple-root argument of the prior note yields conditional odd probability 3/4 on each of the four classes. In more detail, on n=3k, w=-x/y has w(3P)=21/41, so w(3k)/3=2k mod3, with unit analytic derivative from the formal logarithm. For s=1/t=-w^2+O(w^4), the reversed N polynomial divided by 9 reduces to 2+k^2 mod3. Its roots at k=+/-1 are simple. To justify the all-depth step, normalize the good-reduction formal logarithm by L(u)=log_J(3u)/3. Its linear term is u and its remaining coefficients are divisible by 3: integrating the integral invariant differential gives denominators dividing the degree j, and 3^(j-1)/j lies in 3 Z_3 for every j>=2. The coefficients tend to zero, and L=u+3h(u) has a restricted analytic inverse by contraction. Since w(3P)=21/41, w(3k)/3=L^(-1)(k L(7/41)) is restricted analytic with linear reduction 2k. The integral expansion s=-w^2+O(w^4) then gives Nrev(s)/9=2+k^2 mod3 coefficientwise (46647/9=5183 and 11663=2 mod3); its derivative is 2k mod3. Hensel gives a unique simple root kappa in each k=+/-1 disc, and on that disc v3(Nrev(s)/9)=v3(k-kappa). Since the numerator of t is a 3-adic unit on n=3k, this is v3(H_n)=2+v3(k-kappa). On an unresolved n=n0+81j class the fixed congruence k=k0 mod27 is the root class, hence v3(H_n)=5+v3(j-j0) for a 3-adic j0. Among these integer j, exact extra valuation d has density (2/3)*3^(-d); the probability of odd 5+d is sum over even d, namely (2/3)/(1-1/9)=3/4. This proves the stated tail density by finite congruence cylinders and a vanishing deepest cylinder, without a randomness assumption. Thus density of gcd=3 is (30+4*3/4)/81=11/27, and density of gcd=1 is 16/27. This holds also separately on either parity class.

The result concerns support overlap, not neutrality of B_n or the full fourth norm, and does not resolve the inherited triple parity. The fixed-cutoff numerical prediction of companion sign balance is unchanged. Exact verification script code/verify/pr93_fourth_norm_gap2_closed.py reproduces the actual executed arithmetic. Full CI and independent human review pending.
