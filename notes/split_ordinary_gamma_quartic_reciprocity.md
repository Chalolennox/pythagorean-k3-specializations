# Odd-index gamma: cyclotomic norm, exact mod-16 reciprocity, and primitive consequences

2026-12-17. Proof given (AI-derived), independent review pending. Continues relative_selmer_division_clock_zeta.md and split_ordinary_primitive_harmonic_obstruction.md on PR93. No full-tail or Problem H closure.

## 1. All-order odd-index restriction and quartic norm

On A=163 mod510 and B=463 mod510 n is odd and coprime to 255. The b-coordinate clock r|2n, r not dividing n requires r=2m with m|n odd, gcd(m,510)=1. For other odd n the same statement without the gcd restriction applies.

Use J':Y^2=X^3+4X^2-4X, R=(2,4), and the dual isogeny to J whose x-coordinate is (X^2+4X-4)/(4X) and y-coordinate is Y(1+4/X^2)/8; it sends R to P=(1,1). The standard descent squareclass X(nR)=2 for odd n gives X(nR)=2(a/b)^2, gcd(a,b)=1, a,b positive. The descent squareclass x(nP)=1 gives x(nP) a rational square. Substitution gives
 t_n=(b^4-a^4)/(2a^2 b^2),
 x(nP)=(a^4+2a^2 b^2-b^4)/(2a^2 b^2).
If a,b have opposite parity the latter has odd 2-adic valuation, impossible for a square. Thus both are odd, and gcd(b^4-a^4,2a^2b^2)=2. Writing t_n=u/v in lowest terms, set H_n=sqrt(u^2+v^2); then
 H_n=(a^4+b^4)/2, v=a^2 b^2,
 x(nP)=c_n^2/(a^2 b^2), c_n^2=(a^4+2a^2b^2-b^4)/2.
Here c_n is integral since the numerator of the reduced square is square. H_n is odd. a^4+b^4 is the norm of a+b*zeta_8 from Q(zeta_8), also of a^2+i b^2 from Q(i), and of a^2+b^2+sqrt(2)ab from Q(sqrt(2)). An odd prime dividing H_n has a/b of exact order 8 modulo p, hence p=1 mod8. Therefore for every odd n
 C(2n)C(n)=(-1)^omega(H_n).
No unproved factorization assumption.

A related exact beta coupling: for r=2m with m odd and p=1 mod4 of exact order r, the half point is either T or non-T. In the latter case p|H_m and so p=1 mod8. In the former case descent on J gives alpha(P)=1, alpha(T)=2, so 2 is a square and again p=1 mod8. Thus beta(2m)=gamma(2m)+tau(2m) in F2, where tau counts p=1 mod8 with half point T. For odd n, T(n)=(-1)^(# p=1 mod4 dividing c_n) satisfies B(n)C(2n)C(n)=B(2n)T(n), hence Q(n)=A(n-1)A(n+1)B(2n)T(n). This does not remove the T-prime parity.

## 2. Exact reciprocity H_n = n^2 mod16 (odd n)

For odd a,b their fourth powers are 1 or 17 mod32, according as their squares are 1 or 9 mod16. Direct comparison gives H_n=(a^4+b^4)/2 = (a/b)^2 = X(nR)/2 mod16.

Compute 2R=(1,-1), 4R=(25/4,155/8), formal parameter z(4R)=-10/31 of 2-adic valuation one. The integral formal doubling law [2]z=2z+O(z^2) gives z(8R) in 4Z_2, and hence z(8kR) in 4Z_2 for every integer k. The point at infinity is smooth even in the bad reduction model; the usual integral formal neighborhood and addition expansion apply.

Explicit proof of the translation congruence: if Q is in the formal neighborhood with parameter z=-X_Q/Y_Q, then X_Q=z^(-2)-4+4 z^2+O(z^4). For a finite integral point U=(X,Y) the secant slope is -1/z-(X/z+Y)/(X_Q-X). Expand the reciprocal as z^2(1+(4+X)z^2+O(z^4)); substituting into the addition formula gives
 X(U+Q)=X+2Y z+(3X^2+8X-4)z^2+O(z^3),
 with all higher coefficients integral over Z_2. At odd-index U=nR, X=2 times an odd 2-adic unit square, and Y has valuation 2 by the curve equation. In particular v2(2Y)=3 and 3X^2+8X-4 is even. With z in 4Z_2 every displayed correction is divisible by 32; the higher terms are divisible by 64. Therefore X(nR+8kR)=X(nR) mod32 (also trivially for k=0). The representatives n=+-1,+-3 have X/2=1,9 respectively (3R has X=18). This proves H_n=n^2 mod16 for every odd n.

## 3. Global reduction of gamma into a period-eight factor and two tails

Define G_1(n)=(-1)^# {p|H_n,p=1 mod16}, and E_9(n)=(-1)^# {p=9 mod16,v_p(H_n)>0 even}. Since every p|H_n is 1 or 9 mod16, the previous theorem gives
 (-1)^sum_{p=9 mod16} v_p(H_n)=(2/n),
 C(2n)C(n)=(2/n) G_1(n) E_9(n).
All statements are exact on the odd branch. In particular the entire multiplicity parity of the p=9 mod16 population is known globally.

For such p write m_p=r_p/2 (odd). The exact formal depth law gives v_p(H_n)=s_p+v_p(n) if m_p|n, zero otherwise. Proof: p|H_n iff nP is a non-T 2-torsion point modp. Then w_n and x(nP) are units at p, and w_(2n)=2y(nP)w_n^4 up to sign, so v_p(H_n)=v_p(y(nP))=v_p(w_(2n))=s_p+v_p(n). Equivalently use the formal expansion of doubling at that simple 2-torsion point. Consequently
 E_9(n)=(-1)^sum_{p=9 mod16,m_p|n} [1_(s_p even)+v_p(n)].
Only the positive even s_p (Wieferich) primes remain in the baseline; the other digit has an actual integer tail <= sum_{p>Y} floor(N/(p m_p))/N <= 2 sum_{p>Y}1/(p r_p), convergent by the previous height/order theorem. On A,B all clocks with gcd(m_p,510)>1 are absent. This is exactly the same exceptional-depth problem as epsilon but on the separate p=9 mod16 population. No convergence of its baseline is claimed. The former gamma harmonic condition can therefore be replaced for the separation argument by harmonic convergence of the primitive p=1 mod16 parity and even-depth p=9 mod16 parity, plus the known periodic multiplier and controlled digit. This is sufficient, not necessary.

## 4. Primitive reciprocity: forced support and obstruction to naive summability

Let delta_9(2m)=sum_{p=9 mod16,r_p=2m,half!=T} s_p mod2, for odd m. Let D_m=prod_{d|m} H_d^mu(m/d). Using the valuation law in section 3, D_m is an odd integer: for each p with half!=T and m_p odd its exponent is s_p if m=m_p, 1 if m=m_p*p^j (j>=1), zero otherwise. This follows by Mobius inversion of the divisibility law and coprimality of p and r_p. In particular the primitive distinct gamma bit is omega(D_m) plus the parity of the imprimitive primes (all divide m). This is exact and does not require factoring H_d individually in order to compute D_m.

Mobius inversion of H_n=n^2 mod16 gives in F2
 delta_9(2m)=1_{m=q^j for a prime q=3 or 5 mod8, j>=1}
              +sum_{p=9 mod16,m=m_p*p^j,j>=1} 1.
The first term follows because the bit of (2/n) is the completely additive function sum_{q=3,5 mod8} v_q(n); the second is the inversion of the extra index digits. For m=q^j with q=3 or 5 mod8, no prime p=9 mod16 can divide m. Hence delta_9(2q^j)=1, unconditionally. For every such q^j there is a p=9 mod16 of exact order 2q^j with odd formal depth and non-T half point. In particular the weighted primitive delta_9 harmonic series diverges, even restricting to gcd(m,510)=1, by divergence of the prime reciprocal sums in classes 3 and 5 mod8. Yet its divisor-summed sign is periodic modulo the controlled index digit. This shows why harmonic absolute summability of a raw primitive spectrum is stronger than required for density approximation. It does NOT prove divergence of the distinct gamma parity (other classes or even depths may cancel).

## 5. Executed checks

Exact Python Fraction point additions on J and J' for every n through 41, checked dual x-map for all and a,b odd, quartic norm, square numerator, H_n=n^2 mod16 for every odd n. All passed. Actual output for n=1,3,5,7 mod8 was H_n mod16=1,9,9,1 repeated. Independently factored H_n at n=1,3,5,7,9,11, reconstructed D_m, and used deterministic 64-bit Miller-Rabin bases (2,325,9375,28178,450775,9780504,1795265022) on each factor (all below 2^64) and exact finite-field scalar multiplication rP=O, (r/q)P!=O for each prime q|r to certify exact orders. D_3=41, D_5=49081, D_7=1476087601 (all prime); D_9=170537*167622593, D_11=7654513*4230683178308137 (all prime). Thus gamma(6)=gamma(10)=gamma(14)=1 and gamma(18)=gamma(22)=0. gamma(14)=1 is relevant on the two cylinders (gcd(7,510)=1), but does not prove full gamma sign there. Verified beta coupling by factorization of w_n,w_2n and c_n at n=3,5,7,9,11. See companion replay script if added. No full CI, independent review, or infinite-tail claim. Main and PR83 unchanged.
