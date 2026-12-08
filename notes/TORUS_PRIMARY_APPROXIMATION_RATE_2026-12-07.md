# Exact primary-depth approximation asymptotic and a necessary resolution rate for compensation (2026-12-07)

AI-authored proof given; independent mathematical review pending. Continues TORUS_INTEGER_SHIFT_FIRST_BLOCK_PARITY_2026-12-07 and TORUS_EXCEPTIONAL_MASK_AND_RARE_ORDER_TAIL_2026-12-07. Uses the complete local law at 599 in REVIEW_RELAXED_ELIGIBILITY_AND_599_VALUATIONS_2026-12-05 and the uniform primary-tail bound in TORUS_REGULAR_SQUARE_DIVISOR_TAIL_2026-12-06. No new CAS execution, no numerical estimate of full compensation, no solution of Problem H.

## 1. Definitions

Write ell=599 and q=ell^h, h>=1. On the original nP branch, R(n)=product_p R_p(n) is the full rare-correction product, R_diag(n)=product_(p<=n) R_p(n) its diagonal truncation, T(n)=product_(p>n) R_p(n), and C(n)=product_p C_p(n) the exceptional deterministic mask product. Then R=R_diag*T and K=R_diag*E where E=C*T. The products at actual indices are finite. Include the separately treated fixed factor R_23, whose approximation periods are 10*23^e, with no ell-primary dependence.

On Zhat with normalized Haar measure let R^H=product_p R_p be the previously constructed a.e. rare product; its existence uses sum_p 1/(p*r_p)<infinity. Define the sigma algebra F_h consisting of the information n mod q together with all primary coordinates at primes other than ell. Let P_h be all +/-1 periodic integer functions admitting a period M with v_ell(M)<=h, with no restriction on the prime-to-ell part of M. For f in P_h, the natural density of R_diag(n)!=f(n) exists and equals the Haar disagreement probability of R^H and f. Indeed for fixed prime cutoff Y the congruence approximation proof works jointly with the fixed periodic function f, while the uniform actual-index tail for Y<p<=n has upper density O(Y^(-1/3)/log Y). Then take Y->infinity. It follows that the same logarithmic density exists and equals that natural density.

Set A_h=inf_(f in P_h) density{R_diag!=f}. This equals the infimum of Haar disagreement probabilities over all F_h-measurable sign functions. One direction holds because P_h functions are F_h-measurable; for the reverse direction, finite congruence cylinders generate F_h, and any F_h-measurable sign function can be approximated in measure by such cylinder signs, whose periods have v_ell(M)<=h. Equivalently use finite-coordinate conditional expectations and a majority sign. All infima here are over fixed functions at each fixed h, not periods moving with the averaging variable N.

## 2. Separate the fixed-prime singularity from high-primary interference

Let G_h be the Haar product of all rare factors at p!=ell with v_ell(r_p)<=h, including R_23. This product is a.e. defined by the same absolute support summability. It is F_h-measurable: each such factor can be approximated by a congruence function with period dividing r_p*p^e for suitable e, and the ell-primary part is bounded by q. The fixed 23 factor is treated as above.

Let S=R_ell. Then
 mu(R^H != G_h S)
 <= sum_(p!=ell:v_ell(r_p)>h) mu(R_p=-1)
 <= 12 sum_(p:ell^(h+1)|r_p) 1/(p*r_p)
 << 1/(q log q).
No independence between factors is used in this union bound.

For any F_h-measurable sign function f the disagreement probabilities with R^H and G_h S differ by at most mu(R^H!=G_h S). Therefore their optimal approximation errors differ by at most this amount. Multiplication by G_h is a bijection of the F_h-measurable sign functions, so the optimal error for G_h S is exactly that for S. It remains to solve a single local conditional-majority problem.

## 3. Exact local optimal error

The archived complete 599 law states that the only hit disks are n=+9,-9 mod306, with the same nonzero negative norm-one character k_ell=-1 (indeed ell=11 mod12 so (3/ell)=+1). At each disk the exact valuation is 1+v_ell(n-alpha) or 1+v_ell(n+alpha), respectively; alpha is a fixed ell-adic unit with alpha=574 mod599. Thus on the disk of sign +/- the rare sign is -1 iff v_ell(n minus/plus alpha) is odd. Off both hit disks it is +1.

The congruence mod306 is F_h-measurable and independent of the ell coordinate since gcd(306,ell)=1. Except on the two residual cells
 n=9 mod306, n=alpha mod q;
 n=-9 mod306, n=-alpha mod q,
the local sign is already determined by F_h. The cells are disjoint, each of Haar measure 1/(306*q). On either residual cell the remaining ell-adic digits are Haar-uniform, conditionally on F_h. Thus v_ell(n minus/plus alpha)=h+j with probability (1-1/ell)*ell^(-j), j>=0. The probabilities for even and odd j are ell/(ell+1) and 1/(ell+1). The optimal measurable sign is the majority sign, which is the value corresponding to j even. Its conditional error is exactly 1/(ell+1). Information at any other primary coordinate cannot reduce this error, by the Haar product decomposition. This independence concerns only the coordinates of Haar measure, not actual prime contributions.

The optimal error for S is consequently exactly 2/[306*(ell+1)*q]. With ell=599 the constant is c0=2/(306*600)=1/91800. Combining section 2 gives
 A_h=c0*ell^(-h)+O(ell^(-h)/h),
 and lim_(h->infinity) ell^h A_h=c0.
The big-O constant is not evaluated and could dominate the leading term at small h. This is an unconditional asymptotic for the diagonal rare product, given the earlier archived rare-tail estimates and complete 599 local law; not an assertion about the full infinite-prime product on the integer orbit.

## 4. Necessary and sufficient implications for compensation

For an arbitrary sign sequence U on positive integers define
 a_h^+(U)=inf_(f in P_h) upper_natural_density{U!=f}.
Also define a_h^-(U) using lower natural density, and analogues using upper/lower logarithmic density. For R_diag all these definitions agree with A_h because each comparison density exists.

If full R is eventually a constant sign, T agrees with either R_diag or -R_diag outside a finite set. If K is eventually a constant sign, E agrees with either R_diag or -R_diag outside a finite set. The classes P_h are invariant under global sign negation. Consequently for the corresponding compensation sequence U=T or E all four errors equal A_h, and
 lim ell^h a_h^+(U)=lim ell^h a_h^-(U)=1/91800
 (with the same limits for logarithmic versions).
In particular no eventually periodic compensation, or compensation equal to a fixed periodic sign outside a density-zero exceptional set, is compatible with eventual constancy. This last observation also follows from the prior fixed-shift theorem, but the exact leading approximation rate is new.

A sufficient criterion for full R (U=T) or full K (U=E) to have both signs on sets of positive lower natural density is
 liminf_(h->infinity) ell^h a_h^+(U) < 1/91800.
Proof: fix a sufficiently large h along the liminf subsequence and choose a fixed f in P_h for which upper disagreement density e between U and f is strictly less than A_h (the strict gap permits the infimum not to be attained). Since both f and -f belong to P_h, the sign sequence R_diag*f has each sign with natural density at least A_h. Replacing f by U changes it on upper density at most e. Thus each sign of R_diag*U has lower density >=A_h-e>0. Exactly the same argument proves positive lower logarithmic densities from the corresponding logarithmic sufficient criterion.

For example an approximation error o(ell^-h) along an infinite sequence of h would suffice; it is not necessary to control the total number of collision primes or require the tail to be periodic. The condition is a quantitative restriction on the best periodic approximation, not merely a restatement of a fixed-shift flip probability. No estimate of a_h^+(T) or a_h^+(E) for the actual orbit is proved; the high-primary deterministic masks and unrestricted large-prime collisions remain capable of the required resolution rate in principle. The full root number W additionally includes its distinct-support constant-radicand component, so this result does not resolve W or Problem H. No new computational result, no main or PR83 change.
