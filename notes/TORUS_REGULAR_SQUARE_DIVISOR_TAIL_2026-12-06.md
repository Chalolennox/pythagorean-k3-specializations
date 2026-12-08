# Regular square-divisor tail and nonconstant profinite torus parity (2026-12-06)

AI-authored proof, independent mathematical review pending. Continues TORUS_WEIGHTED_NEUTRALITY_EVEN_POWER_ESCAPE. Original nP branch. Uses previous weighted neutrality and independently AI-reviewed 599-adic lifting certificate. No claim of full K_n variation or Problem H.

Let F_n be the signed primitive sextic value, N_n=|F_n|, k_p=(-2t_n/p) at a hit. K_n=product over p with positive even valuation of k_p, by weighted neutrality. For p>=5 exclude 23 (ramified sextic roots); call p regular when [r_p]P lies in J_1(Q_p) but not J_2(Q_p), where r_p=ord(P mod p). On each hit class modulo r_p, D has a simple root and the ordinate is nonzero; the t-coordinate is etale. Formal logarithm and the first nonzero derivative then give precisely one class modulo p*r_p with valuation >=2. There are at most 12 initial hit classes (each of six roots at most two ordinates). Hence square-hit Haar density <=12/(p*r_p), and on 1<=n<=N the number of such hits <=12(N/(p*r_p)+1). Exact positive even valuation events are subsets of square hits. Nonregular primes with no square hits are harmless; no bound on the remaining exceptional primes is asserted.

## 1. Elementary summable density bound

Canonical height comparison for the fixed P gives log of the denominator root of x(dP) <= C d² (uniform d>=1). If r_p=d then p divides this denominator root. For dyadic prime band X<p<=2X, the number of primes with r_p=d is <= C d²/log X. Consequently
 sum_(X<p<=2X,r_p<=T) 1/r_p << T²/log X.
For r_p>T use pi(2X)<<X/log X. Taking T=X^(1/3) gives
 sum_(X<p<=2X) 1/(p*r_p) << X^(-1/3)/log X,
 sum_(p>Y) 1/(p*r_p) << Y^(-1/3)/log Y.
No GRH or independence. The first-power height argument counts ALL good primes, but the square-hit density application requires regularity. Summing the individual counting bounds for regular Y<p<=N gives
 (1/N) #{n<=N: exists regular Y<p<=N with p²|F_n} << Y^(-1/3)/log Y + 1/log N.
This is an actual index-count estimate, not merely a sum of limiting densities. The upper bound N can be replaced with any B(N) with pi(B(N))=o(N), e.g. N(log N)^(1-delta) for fixed 0<delta<1. For a fixed progression, dividing by its positive density gives a conditional upper bound (constant depends on progression), not uniformity over changing moduli.

## 2. Refined summability for a fixed primary component

For any large integer q, restrict to q|r_p. In X>=q² use the same height bound, summing d<=T restricted to multiples of q. For T>=q the reciprocal-order sum is << T²/(q log X). Balance with X/(T log X) at T=(X q)^(1/3). Thus the weighted dyadic mass is << (X q)^(-1/3)/log X. Sum bands X>=q² to get <<1/(q log q).
For X<q², Hasse confines each N_p=#J(F_p) to O(X) and p to an interval of length O(sqrt X) around each possible N_p. Necessarily q|N_p, so there are O(X/q+1) possible group orders and, by the standard short interval prime upper bound (Brun–Titchmarsh with modulus one), O(sqrt X/log X) possible primes per order. If there is a hit q|r_p then X>>q for large q by Hasse. Using r_p>=q gives dyadic weighted mass << sqrt X/(q² log X). Sum bands X<q² (and X>>q) to get <<1/(q log q). Therefore
 sum_(p:q|r_p) 1/(p*r_p) << 1/(q log q).
All implicit constants uniform in q. This is a bound for actual orders, independent of regularity. The elementary short interval upper bound is standard, no prime distribution in arithmetic progressions to growing moduli required.

## 3. The regular-prime product is genuinely nonconstant in Haar measure

Use the profinite integers Zhat with normalized Haar probability. For each regular p, the hit and exact valuation events are defined by congruences, with the p-adic infinite-valuation exceptional sets Haar-null. Define B_p(nhat)=-1 exactly at a positive even valuation hit with k_p=-1 and +1 otherwise. The preceding density summability and first Borel–Cantelli lemma show that almost surely only finitely many regular B_p are negative. Thus K_reg=product of regular B_p is well-defined almost everywhere.

The archived 599 certificate proves p0=599 regular, r=306, one hit disk n=9 mod306, and exact valuation 1+v_599((n-9)/306-z_*) on that disk, with k_599=-1. This is a p-adic index formula, not an actual infinite integer at the root. For q=599^h, translate Zhat by delta_h having 599-adic coordinate q and all other primary coordinates zero. Translation preserves Haar measure. At p0, on the subset n=9 mod306, v_599((n-9)/306-z_*)=h+1, the translation changes valuation from h+2 to h+1, hence flips B_599. This subset has measure (1-1/599)/(306*599*q).

For every other regular p, the complete finite valuation and character data are determined by n modulo r_p*p^e for appropriate e. If 599^(h+1) does not divide r_p, delta_h is zero modulo each of these moduli; B_p is unchanged. A changed B_p requires a square hit at one of the two arguments. By translation invariance and union bound the probability that ANY such other B_p changes is bounded by
 24 sum_(p!=599:599^(h+1)|r_p) 1/(p*r_p) << 1/(q log q).
For h sufficiently large this is strictly less than the p0 flip-set measure (fixed positive constant times 1/q). Thus K_reg(nhat) differs from K_reg(nhat+delta_h) on a set of positive Haar measure. In particular K_reg is not almost surely constant; both signs have strictly positive Haar measure. No numerical evaluation or effective h furnished. This uses the actual 599 lift and primary period constraints, not an independent-prime model.

## 4. Transfer to integer indices for a growing regular-prime cutoff

Let K_reg,N(n) be the product over regular p<=N of B_p(n), for n<=N. For fixed Y, the finite-prime product has a limiting natural distribution equal to its Haar distribution: each exact valuation can be approximated by a finite congruence test, and the unbounded-valuation tail for these fixed regular primes has density tending to zero. By section 1, the upper fraction of indices where K_reg,N differs from the fixed-Y product is << Y^(-1/3)/log Y + 1/log N. The Haar distribution of the fixed-Y product converges to that of K_reg by summability. Letting N tend to infinity and then Y to infinity proves convergence of both sign frequencies of K_reg,N to those of K_reg. In particular both limiting frequencies are strictly positive. This is a result for the varying truncated product, NOT the full K_n.

If K_n is eventually +1, then on every sufficiently large n with K_reg,N(n)=-1 (n<=N), at least one omitted prime has positive even valuation and k_p=-1: either p=23, a nonregular prime, or p>N. The analogous statement holds for eventual -1. Thus eventual collective constancy forces a positive lower density (in these finite windows) of omitted nonneutral square hits, not merely arbitrarily rare exceptions on cutoff-dependent CRT progressions. The prime 23 may be included in the base product and in the proof: its period is 10*23^e and its valuation-zero exceptional set is Haar-null by the archived simple target formal lifting, so delta_h fixes it; it has no impact on the regular tail estimate for Y>=23. With 23 included, the omitted alternatives are only nonregular p>=5,p!=23 or p>N.

This isolates two precise barriers: exceptional degenerate lifting and square divisors above the growing index cutoff. A theorem making their combined nonneutral even-valuation hit proportion o(1) would imply both signs of the full K_n have positive lower density, and indeed the limiting frequencies of K_n equal the Haar frequencies. No such estimate proved. Even a theorem on K_n does not by itself decide W_n, because C_n is another distinct-support product. No new Magma execution, no prime scan; proof based on canonical heights, Hasse, standard prime count, formal group, and the archived 599 certificate. Main and PR83 unchanged.
