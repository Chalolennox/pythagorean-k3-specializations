# Odd-order beta: normalized isogenous EDS and exact inert-prime reciprocity

2026-12-17. Proof given (AI-derived); independent review pending. Continues split_ordinary_beta_dyadic_reciprocity.md and ordinary_primitive_isogeny_liouville_reduction.md, current PR93 head 39520b6cc8d8d2666cc357c53c96217c318b3934. Main and PR83 untouched. No full-tail or Problem H conclusion.

For odd n write X(nR)=2(a_n/b_n)^2 with a_n,b_n positive coprime odd. The preceding isogeny primitive split associates primes of a_n with nR reducing to T'=(0,0), and primes of b_n with nR reducing to O. These imply respectively ord(R)=2r_p and ord(R)=r_p for odd r_p=ord(P). All odd primes are good on both curves. At p=3, R has exact order 6 (3R reduces to T'), so 3 never divides b_n at odd indices.

## Stronger residue restriction for the denominator

If p|b_n then R has odd order and therefore is a double in J'(Fp). The x-descent character of R is 2, so p=+-1 mod8. Choose zeta16 in F_(p^2), and d=zeta16^2+zeta16^-2, a square root of 2 in Fp. The full rational 2-descent on J' requires 4+-2d to be squares. Since 2 is a square, 2+d=(zeta16+zeta16^-1)^2 must be a square. Frobenius sends the indicated square root to itself for p=+-1 mod16 and to its negative for p=+-7 mod16 (the square root is nonzero). Thus p=+-1 mod16. Changing d to -d does not change this test, since (2+d)(2-d)=2. The earlier numerator restriction p|a_n => p=1,3 mod8 follows from the x-descent character of R and T': since n is odd the squareclass is 2, and the descent value at T' is -4, forcing (2/p)=(-1/p). These are necessary, not sufficient, conditions. In particular the previous forced (k,l)=(+,-) class belongs to the denominator and (-,+) to the numerator; the latter is p=9 mod16, quartic character of 2 positive. No claim of separating these forced classes from all other primes in their respective factors.

## Normalized isogenous EDS

Let v_n=psi_n(R) on J':Y²=X³+4X²-4X with initial v_0=0,v_1=1,v_2=8,v_3=64,v_4=-8192, from the standard division polynomials. Define e(n)=3 floor(n²/4), g_n=v_n/2^e(n). Substitution in the Ward recurrence gives an integral recurrence:
 if m even, g_(2m+1)=8 g_(m+2)g_m³-g_(m-1)g_(m+1)³;
 if m odd, g_(2m+1)=g_(m+2)g_m³-8 g_(m-1)g_(m+1)³;
 g_(2m)=g_m(g_(m+2)g_(m-1)²-g_(m-2)g_(m+1)²).
The initial g values are 0,1,1,1,-2. Thus integrality holds by induction. Define G(n) mod16 by
 odd n: G(n)=(-2/n), with the residue formula +1 at n=1,3 mod8 and -1 at n=5,7 mod8;
 even n=2m, m even: G(n)=-m;
 even n=2m, m odd: G(n)=m if m=1,7 mod8, 9m if m=3,5 mod8.
G is 32-periodic mod16. Exact substitution in the displayed recurrences for m=0,...,63 verifies all residues (finite certificate). Initial values agree, so g_n=G(n) mod16 by induction. In particular g_n is odd for odd n and g_n=(-2/n) mod16.

At every odd good prime the valuation of v_n equals the valuation of the denominator root of X(nR), since R integral and adjacent division values do not have common good-prime factors. For odd n this denominator root is b_n; g_n is odd, so b_n=|g_n| exactly. Similarly |w_n|=a_n b_n from the original denominator root at all odd good primes and oddness at 2. To determine sign, the established H_n=(a_n^4+b_n^4)/2 congruence H_n=n² mod16 and H_n=(a_n/b_n)² mod16, together with b_n=+-1 mod16, imply (2/a_n)=(2/n). Because every p|a_n is 1 or 3 mod8, (-1/a_n)=(2/a_n)=(2/n). Therefore a_n g_n mod4=(2/n)(-2/n)=(-1/n)=n mod4. The original EDS congruence w_n=n mod4 at odd n implies w_n=a_n g_n, not its negative. Thus sign(g_n)=sign(w_n).

## Weighted beta decomposition with explicit multipliers

For odd n let b_B(n)=sum_{p|b_n,p=1 mod16} v_p(b_n) mod2, b_C(n)=sum_{p|a_n,p=1 mod8} v_p(a_n) mod2. Their complementary weighted populations are completely determined:
 (-1)^sum_{p=15 mod16} v_p(b_n) = sign(w_n)*(-2/n),
 (-1)^sum_{p=3 mod8} v_p(a_n) = (2/n).
The latter includes 3 if present, which is correct because its valuation is removed automatically by the Liouville identity below. Consequently
 (-1)^b_B(n)=lambda(b_n)*sign(w_n)*(-2/n),
 (-1)^b_C(n)=lambda(a_n)*(2/n).
These are separate exact formulas for the two weighted odd-order beta populations; multiplying gives lambda(|w_n|)*sign(w_n)*(-1/n). This is consistent with the previous combined Liouville reduction, but now isolates the numerator and denominator contributions, with every complementary odd-prime class resolved.

The distinction from the distinct-prime counts is exactly the parity of positive even valuations in the respective beta classes. As before, for each such prime at odd n its valuation is s_p+v_p(n) when r_p|n. Thus each correction splits into an even primitive-depth bit and an index valuation digit; the latter has actual-integer-density tail bounded by sum_{p>Y}1/(p r_p), convergent by the earlier height/order theorem. The residual Liouville factors lambda(a_n), lambda(b_n) (or primitive cores) are not evaluated. In particular the denominator congruence cannot distinguish p=1 mod16 primes at all, let alone separate the forced quartic-nonresidue class; numerator mod16 has a carry from 3 mod8 factors. No claim of harmonic summability of the residual distinct beta spectrum.

## Checks executed

Standard Python Fraction, SymPy factorint and prime enumeration: all 64 modular recurrence substitutions; exact normalized EDS through index 101, exact rational isogenous additions at odd n through 81 including b_n=|g_n| and w_n=a_n*g_n. All passed. Factorization checks at n=1,3,5,7,9,11 reconstructed both a_n,b_n: respectively (1,1), (3,1), (11,17), (233,47), (3²*593,6257), (19*24121,379087). No new large-prime primality claim. Exact finite-field orders of P,R at every p>=5 below 10000, via BSGS and prime-divisor scalar tests. Among odd r_p, observed denominator counts p=1,15 mod16: 80,60; numerator counts p=1,3,9,11 mod16: 4,154,74,156. All passed. These counts are finite checks, not actual orbit parity-density estimates. No full CI or independent review.
