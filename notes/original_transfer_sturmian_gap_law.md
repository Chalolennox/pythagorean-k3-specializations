# Odd-transfer return-gap law and exact eventual symbolic complexity

2026-12-18. PR93. Proof given, with exact executed rational interval certificate. Builds on original_transfer_sturmian_encoding.md and original_orbit_nodal_transfer_density.md. Independent review pending. Conditional only on the preceding exact relative-sign theorem, not a proof of absolute sign infinitude. Main and PR83 unchanged.

## 1. Exact return gap alphabet

Use h=q(P), a=q(1-alpha), b=1/2-h, c=q(1-beta) from the Sturmian encoding, with A=[a,b) union [c,1-c) union [1-b,1-a), and theta=2h. Put g_m=1_A({(2m+1)h}) for m>=0. The exceptional prime is absent on odd indices, so R_(2m+1)=(-1)^g_m. All boundaries and all their translates by multiples of theta are avoided on this orbit.

The precise alphabet of distances between successive ones in g_m is

    {5,8,9,17,22}.

Equivalently the gaps in original index n are {10,16,18,34,44}. Every length-22 odd block contains at least one one. No two ones occur at odd-step distance 1,2,3,4. All five gap types occur with positive natural frequency, including on any fixed arithmetic progression of starting m (there is no requirement that the subsequent return lie in that progression).

The exact length-23 cylinder enumeration is enough to prove all assertions. Form all boundaries e_j-k theta for k=0,...,22 modulo 1 (116 distinct cuts; the two pole boundaries differ by theta). Sort and sweep them; at a boundary flip the corresponding coordinate(s) of a length-23 bit word. The interval containing x=0 is initialized by direct interval membership, independently of the sweep. A circular sweep recovers the initial word. There are 92 distinct length-23 words. Every word has a one among its first 22 coordinates; those starting with one have a subsequent one at exactly one of the five distances. Since each distance appears on a nonempty open cell, irrational equidistribution proves recurrence and positivity of frequency. No finite sample inference.

## 2. Return frequencies

Let M_j be the Haar measure of starts in A with first return time j. Summing exact affine lengths of the sweep cells yields:

    j     M_j
    5     -2c+10h-2
    8     1-2a-2h
    9     1-2a-2h
    17    2a-2c-32h+10
    22    2c+24h-8

All are strictly positive by the interval certificate. Their sum gamma=2-2a-2c-2h is the established negative-region measure. Their weighted sum sum_j j M_j=1 is an exact affine identity (also Kac's mean return relation). Thus the exact conditional frequencies among successive gaps are M_j/gamma, numerically about 37.135%, 6.654%, 6.654%, 17.581%, 31.977%, respectively. The script prints certified enclosing intervals. In particular the two gap frequencies at 8 and 9 are exactly equal. The same conditional law holds when starts are restricted to any fixed progression because the real orbit on that progression is equidistributed.

## 3. Distinct endpoint translation orbits and exact complexity

The earlier bound p_odd(L)<=5L+1 can be sharpened to

    p_odd(L)=5L+1 for every integer L>=200.

The four endpoints other than the rational pole points (q-coordinate b and 1-b) lie in four distinct translation orbits under theta. To prove this, let N(t) be the degree-eight numerator of d in full_circle_nodal_transfer.md. N is irreducible modulo 43 (leading coefficient nonzero), hence over Q. For any root t let K=Q(t). The associated point on J has z=1-t, y^2=(1-t)(1+t^2). Its norm in K is

    Norm_{K/Q}((1-t)(1+t^2)) = 1123200 / 46647^3,
    1123200 = 2^7 * 3^3 * 5^2 * 13.

The odd 13-valuation proves the radicand is not a square in K. Consequently all sixteen points above the eight roots form one Galois orbit of degree sixteen. If two of them satisfy Q'=Q+[2k]P with nonzero integer k, take an automorphism sigma of a finite Galois closure carrying Q to Q'. Since P is rational, iterating sigma gives sigma^j Q=Q+[2jk]P. Some positive power fixes Q, contradicting non-torsion of P. None can belong to the translation orbit of a rational pole point, since integer translates of rational points stay rational. Therefore the six shifted cut families contribute exactly 5L+1 points for every L (the pole pair overlap in exactly L-1 cuts).

The certified sweep at L=200 gives 1001 distinct words from 1001 circular cells. Moreover the maximum cell length has upper bound 0.001956573, below the minimum separation of the six base boundaries (lower bound 0.002556762). The mesh only decreases as L increases. At each new step the six new shifted boundaries are separated by at least that same minimum, so at most one new point lies strictly inside each old cell. Since old cells have distinct length-L words, any split produces two distinct length-(L+1) words (the new bit changes). Induction proves equality for all L>=200. No asymptotic estimate for irrational approximation is needed.

## 4. A finite list of arithmetic obstructions

Let u_m=1_{W(E_{t_(2m+1)})=+1} and v_m=1_{W(V_{t_(2m+1)})=+1}. Transfer says v_m = u_m XOR g_m. Under eventual negativity of the original signs, v_m=g_m beyond the cutoff. Thus all the preceding constraints are obligatory for the companion eventually. In particular any of the following independent certificates would prove infinitely many positive original signs on odd indices:

* arbitrarily late simultaneous companion positives at odd-step distance j in {1,2,3,4};
* arbitrarily late blocks of 22 consecutive negative odd companion signs;
* arbitrarily late successive positive gaps outside {5,8,9,17,22};
* any nonzero persistent discrepancy from the five certified gap frequencies on any fixed progression of starts.

For the first criterion, write I_m=v_m v_(m+j). Since g_m g_(m+j)=0, I_m<=u_m+u_(m+j). Hence for every N, sum_(m<N) I_m <= 2 sum_(m<N+j) u_m. A pair-positive frequency delta on the odd companion proves an original odd positive limsup density at least delta/2 (analogous liminf bound when its frequency exists or has a positive liminf). For 22 consecutive negatives in v, at least one u must be positive among those 22 positions; the corresponding count is bounded by 22 times the original positive count through the enlarged range. These are exact finite inequalities, without independence assumptions.

The existing archived original sign replay (notes/data/pr93_horizontal_original_sign_replay_stdlib.txt; archived primalities premises, also SymPy replay) gives V signs positive at n=5,7,9, exhibiting the short-gap forbidden word already at finite indices. This does NOT prove recurrence arbitrarily far or disprove an eventual cutoff. No independent arithmetic companion recurrence/correlation estimate is obtained here. Proving a single forbidden word returns arbitrarily late is the new, more specific target, replacing the broader superlinear complexity proposal.

## 5. Reproduction and exact arithmetic

Run python code/verify/pr93_sturmian_return_gap_certificate.py (Python, SymPy). Executed successfully: real root count and rational isolating brackets; irreducibility mod 43; resultant norm; rational midpoint quadrature; sorting all cuts by strict rational interval comparisons; full 23- and 200-block sweeps, gap masses and weighted sum. The midpoint rule is rigorous: with z=u^2 and inversion, g0=2/sqrt(u^4-2u^2+2) and g1=2/sqrt(2u^4-2u^2+1) on [0,1] have |g''|<2000 (polynomial denominators >=1/2, derivative absolute bounds <=12 and <=28). Error <=2000 U^3/(24 M^2) on [0,U] with M=100000, plus integer-square-root enclosure 10^-13 U. Root brackets and variable square-root endpoints are enclosed rationally. No floating-point logic in certificates; float is used only in displayed interval approximations. Full CI and independent human review pending.
