# Vertical transfer with intrinsic nodal four-torsion ranks

AI-derived; independent review pending. On m=864k+3 translated orbit, keep W original root sign, V normalized nodal companion sign, g_F=sign(F), g_H=sign(H), C_O=Wg_F, C_V=Vg_F. Existing exact law C_O C_V=-g_H. Let N=|F|/54, gamma=2t(1-t^2), A={p|N: (gamma/p)=+1}, I={p|N: p=3 mod4 and v_p(N) odd}. Earlier notes establish W=-(-1)^|A|, C_O=(-1)^|A triangle I|, T=(-1)^#{p|N: p=3 mod4 and v_p(N)>0 even}. N is odd, prime to 3, and gamma is a unit modulo N. All formulas use distinct primes where indicated and allow arbitrary positive valuations.

## 1. Intrinsic common nodal group

In R=Z/NZ define the finite norm-one group
    T_gamma(R) = {a+b sqrt(gamma) in R[sqrt(gamma)]: a^2-gamma*b^2=1}.
The algebra is quadratic etale, including the split case. Its group law is ordinary multiplication.

This is the smooth nodal group of the original cubic over R: put r=3B/A, then f(x)=(x-r)^2(x+2r) modulo N by the exact nodal difference identity in translated_sextic_octic_mutual_norm_bridge.md. All denominators, 3r, and 1-t^2 are units modulo N. The tangent squareclass 3r=9B/A differs from gamma by the square (3/(1-t^2))^2. Normalizing the cubic by slope s=y/(x-r) gives x=s^2-2r and the usual multiplicative coordinate (s+sqrt(3r))/(s-sqrt(3r)), identifying the smooth nodal group with the norm-one torus (over the quadratic etale algebra, conjugation acts by inversion). This holds componentwise over the prime-power rings, including the point at infinity.

The nodal companion twist d=f(144-6B/A) is congruent to [12(144-9B/A)]^2 modulo N. The square root is a unit, since the sole possible common tame discriminant/octic prime 767397887 is excluded on this progression by the existing certificate. Thus original and actual twisted cubic are isomorphic modulo N by the explicit square-root scaling; the group is genuinely common to both curves. V denotes the normalized SIGN of the latter, which does not change this algebraic statement. The isomorphism and units can be checked by modular arithmetic and gcd, without factoring N.

## 2. Two four-torsion ranks separate the corrections

Let U=R^*, B2=|U[2]|, B4=|U[4]|, D4=|T_gamma(R)[4]|. Define
    r4=log2(D4/B2),
    eta=log2(B2^2/B4).

For p^e||N, p odd, prime-to-p torsion reduces bijectively to the residue group; the norm-one group over F_p is cyclic of order p-(gamma/p). This follows from split algebra F_p x F_p or the norm kernel F_{p^2}^* -> F_p^*. Consequently B2=2^omega(N), B4=2^(omega(N)+#{p|N:p=1 mod4}), and
    r4=#{p|N:(gamma/p)=(-1/p)},
    eta=#{p|N:p=3 mod4}.
Indeed its 4-torsion has four elements when the residue group order is divisible by 4, and two otherwise. The logs are nonnegative integers. Equivalently r4=dim_F2(T_gamma[4]/T_gamma[2]) and eta=dim_F2(U[2]) - dim_F2(U[4]/U[2]).

For each p the indicator of eligibility plus the indicator of p=3 mod4 equals the indicator of the character equality modulo 2. Thus |A|=r4+eta mod2, while |I|=eta+#{positive even-depth inert primes} mod2. This yields the augmented transfer:
    T=(-1)^eta * (-1/N)       (Jacobi symbol),
    C_O=(-1)^r4 * T,
    C_V=-g_H * (-1)^r4 * T,
    W=-(-1)^(r4+eta).
The character (-1/N) is only N mod4; on this cylinder it equals -g_F. The two ranks must have equal parity if W is eventually negative. Infinitely many rank-parity disagreements would give infinitely many original positive root numbers. Unlike a weighted character, this invariant sees the distinct-prime contribution accurately even at even valuation. On original nP branch the same local identity for C=(-1)^|A triangle I| holds with N=|F| and W=+(-1)^(r4+eta), adjusted carrier (-1)^n g_F as in original_sextic_symmetric_difference_parity_carrier.md. The companion's corresponding formula uses its already established vertical ratio rather than -g_H from the translated cylinder.

## 3. Factorization-free direct evaluation and its limitation

For any odd modulus N>1 and unit gamma, the counts have exact modular definitions
    B2=#{a mod N:a^2=1},
    B4=#{a mod N:a^4=1},
    D4=#{(a,b) mod N:a^2-gamma*b^2=1, a*b=0}.
The last equivalence follows by squaring a+b sqrt(gamma): its square is order dividing 2 iff it is scalar and squares to 1 (the norm-one 2-torsion is scalar on every local component, hence globally). Under the norm condition, ab=0 implies that scalar's square is 1. For N=1 take all counts to be 1.

One exact counting algorithm loops a in [0,N), sets h=gcd(a,N), loops b=0,N/h,...,(h-1)N/h, tests the norm congruence, and simultaneously counts a^2=1 and a^4=1. No factorization or divisor-oracle is required. It uses sum_a gcd(a,N)<=N*tau(N) modular tests, exponential in the input bit length in general. It is NOT a fast replacement for factorization. The important new invariant is the pair of binary torsion dimensions, not a claim that their computation is cheap on large orbit values. The preceding cubic modular root-count identity also encoded absolute signs without factoring; this augmentation instead relates the sign to the intrinsic common nodal group and independently recovers the reflected even-depth correction T.

Executed exhaustive BigInt modular counts (no factorization used by the counting routine). N=1909 from the two anchor primes 23,83, gamma=31*80=2480 (same squareclass), B2=4,B4=4,D4=16,r4=2,eta=2,T=+,C_O local product+. At the p=83 eligible inert chart, gamma=1 represents the local squareclass: N=83 and 83^2 both have B2=B4=D4=2, r4=0,eta=1; T and the local C factor reverse from + to - as depth changes from 1 to 2, but eligible-prime parity is unchanged. At N=23 and 23^2, gamma=2480 ineligible, B2=B4=2,D4=4, r4=1,eta=1; local C changes from - to +, while eligible-prime parity stays even. Additional mixed moduli 385,1925,2695,4235 with gamma=2 all have (B2,B4,D4)=(8,16,16), r4=1,eta=2; T is +,+,-,- respectively. These are modular checks, not complete new orbit root-sign computations.

Using the already archived anchor factorization only as a reference (not an independent factoring-free computation on N=3933969841), the third prime 2060749 is split mod4 and ineligible, so full (B2,B4,D4)=(8,16,32), giving r4=eta=2, T=C_O=+, W=-, and C_V=+ since H<0.

## 4. Scope

This gives an exact common-group augmentation retaining the studied corrections and all even depths. Finite-prime truncations can evaluate these ranks cheaply by modular reduction, but the unrestricted torsion count at the full N is as yet not efficiently controlled. No assertion that the eventual rank-parity equality is impossible, no proof of root-number infinitude, and no claim of factorization-free polynomial time. No changes to main or PR83.
