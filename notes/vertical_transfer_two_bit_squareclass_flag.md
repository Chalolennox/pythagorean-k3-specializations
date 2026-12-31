# Vertical transfer: a two-bit 2-adic squareclass flag for the shared multiplicity

2026-12-20. AI-derived proof given, independent review pending. Continues vertical_torsion_bernoulli_valuation_slope.md and original_eventual_even_two_packet_types.md. The squareclass here flags auxiliary local-Euler-factor zero multiplicities, not analytic ranks. It deliberately augments the old scalar transfer with a higher-power Euler ratio; no sign infinitude is assumed or proved.

Let N=|F| with primes 2,3 removed, chi=the real eligibility character of gamma=2t(1-t^2), equivalently of a=2uv(v^2-u^2), a unit on N. Define B_chi(k)=prod_{p|N}(1-chi(p)p^k). On the original nP branch W=(-1)^m where m=#{p|N:chi(p)=1}. Let R=W(E)W(V) be the existing exact vertical transfer (sign(d) C2 C3 C_P). Set
    X=B_chi(8)/B_chi(4),   T=R X.
For the empty support take X=1 (including gamma=0 at P). Each eligible local quotient equals 1+p^4, which is 2 mod16; each ineligible quotient is (1+p^8)/(1+p^4), a 2-adic unit equal to 1 mod8. Consequently
    v2(X)=m,
    2^(-m) X in 1+8 Z_2,
    [T] in Q_2^*/Q_2^{*2} = [R 2^m].
Thus the four distinct squareclasses 1,-1,2,-2 encode independently the relative sign and shared eligibility parity. Equivalently (T,-1)_2=R, (T,5)_2=(-1)^m=W on the original branch, via the usual local Hilbert-symbol formula. This lifts the relative transfer to two bits. Taking degree 4 and 8 rather than 2 and 4 is important: it guarantees that the stripped unit is 1 mod8 and hence a square, not just 1 mod4. The exceptional prime correction stays in R as usual; the definition of m refers to the original, so no exceptional-prime equality with the actual companion local eligibility is asserted there.

## Factorization-free flag representative

If chi is odd, use X itself. If chi is even, let psi=chi*chi4, chi4=(-4/.); psi is odd. Let eta=#{p|N:p=3 mod4}. Per prime m is congruent to s_psi+eta modulo2. Also
    h=sgn[B_1(1) B_chi4(2)]=(-1)^eta,
    b=(3-h)/2 in {1,2}.
Then X*=b B_psi(8)/B_psi(4) represents exactly the same 2-adic squareclass as X, though its integer valuation need not equal m. Use T*=R X* on the even-character chart. All B values now have a rational negative-integer Dirichlet special-value representation: B_lambda(k)=L_N(-k,lambda)/L(-k,lambda). For odd lambda, k=4,8 (or 2) are nontrivial values; for lambda=1, k=1 is nontrivial. Compute directly by generalized Bernoulli sums with period qN masked by gcd(j,N)=1 and unmasked period q, where q can be a nonminimal character period (e.g. 4|a|). For k=8 the integer polynomial for 10 B_9, homogenized at period M, is 10j^9-45Mj^8+60M^2j^7-42M^4j^5+20M^6j^3-3M^8j. The ratio is S_8(qN)/(N S_8(q)), as in the earlier Bernoulli valuation note. No factorization or squarefree-kernel computation is needed by this algorithm; direct sums can be prohibitively long. No polynomial-time assertion.

Exact local-product checks using the known factorizations at n=1,2,3:
    n   F               m   v2(X)  unit of X mod8
    1   -1              0      0          1
    2   -97543          1      1          1
    3   -2377273841     1      1          1
Trial division and Euler criteria independently checked the factors and eligibility for these small norms; these checks are not a factorization-free full Bernoulli evaluation. At P and 3P the relative transfer R is + (even coordinate dyadic chart, good at 3, exceptional disc avoided, d>0), but the respective T squareclasses are 1 and 2. Thus the unaugmented sign really cannot distinguish these two anchor parities.

## Exact remaining structural target

An open congruence neighborhood of P on which X is square in Q_2 along infinitely many actual nP returns would exclude eventual negative original signs; an analogous neighborhood of 2P with X in 2 times the squares would exclude eventual even multiplicity. More generally it suffices for the squareclass map X to be continuous at the corresponding anchor in the topology induced by finite congruences on the orbit. Finite-prime truncations have this property, but no continuity of the full moving product is established. The new squareclass is not claimed to be an algebraic rational function of t; it includes every eligible prime and so does not automatically inherit recurrence of the real circle or of any fixed p-adic orbit. This is an exact factorization-free flag, not a proof of its recurrence. No edits to main or PR83.

## Fixed-modulus multiplicity readout

On nP, N is prime to 3 by the existing local identity, and is prime to 5 unconditionally: D(t) mod5 is t^6+t^2-1, taking nonzero residues at 0,+/-1,+/-2, and the homogeneous leading coefficient is 1 at infinity. Thus every prime p|N has p^4=1 mod15. In the local quotient defining X, eligible factors are exactly 2 mod15, and ineligible ratios are 1 mod15 (denominator 2 is a unit). Consequently X is a 3- and 5-adic unit and
    X = 2^m mod15,    T = R 2^m mod15.
In particular m mod4 can be read off X mod5 (1,2,4,3 in order), and T mod3 equals the actual companion sign on the original nP branch. These are congruences of rationals whose reduced denominators are units, not congruences of unreduced Bernoulli sums. The original m parity is also X mod3. The even-character surrogate X* above need not preserve the finer residues; these statements refer to the exact X.

More generally let L_r=4*3^(r-1) for r>=1. The exact ratio X_r=B_chi(2L_r)/B_chi(L_r) has the same 2-adic squareclass as X and satisfies X_r=2^m mod 3^r. This follows from the exponent of (Z/3^rZ)^* dividing L_r. The order of 2 modulo 3^r is 2*3^(r-1) by the elementary lifting-the-exponent identity, so these residues eventually distinguish any two different finite multiplicities. At fixed n, X_r converges 3-adically to 2^m as r tends to infinity; this is not uniform convergence in n nor a proof of recurrence. It makes the exact transfer augmentation an arbitrary-resolution multiplicity readout, while the original relative sign is computable already. The new flag still requires the moving Euler-factor ratio or a theorem identifying its residues without this ratio. No claim that the known scalar R alone computes m.
