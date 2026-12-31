# Folded joint ordinary tail: binary-neighbor filter, two-torsion reciprocity, and refined compensation criterion

2026-12-17. Proof given (AI-derived), independent review pending. Checked PR93 head 4710073cd8f9078004ad6e2e6d42a9c45f7c90b2. Continues torsion_paired_isogenous_primitive_spectra.md, relative_selmer_division_clock_zeta.md, split_ordinary_primitive_harmonic_obstruction.md and the beta/gamma reductions. No full tail or Problem H closure. Main and PR83 untouched.

## 1. Exact folded coefficients

Use the original Q(n)=A(n-1)A(n+1)B(n)C(2n)C(n), primitive bits beta,epsilon,gamma, and index digit I(m) from relative_selmer_division_clock_zeta.md. On odd n=2k+1 define for positive d, in F2,
    rho(d)=beta(2d)+epsilon(2d)+1_(d odd)*(beta(d)+epsilon(d)),
    kappa(d)=beta(d)+gamma(2d) for d odd, zero otherwise.
For odd d put tau(d)=beta(2d)+gamma(2d), i.e. the distinct p=1 mod4 parity of the rational T half-point core. Then rho(d)+kappa(d)=tau(d)+epsilon(d)+epsilon(2d) at odd d. The two-scale identity is
 Q(2k+1)=I(2k)I(2k+2) *
 (-1)^[sum_(d|k)rho(d)+sum_(d|k+1)rho(d)+sum_(d|2k+1)kappa(d)].
Proof: a divisor of 2k is either 2d, d|k, or odd d|k. The same holds for 2k+2. At the odd central index only beta(d) and gamma(2d) occur. This yields the identity including all formal depths. Equivalently F(m)=B(2m) has folded divisor coefficients theta(d)=beta(2d)+1_(d odd)beta(d), and the beta/gamma part alone is F(k)F(k+1)F(2k+1) times the rational T sign (-1)^sum_(d|2k+1)tau(d). The torsion-paired primitive exchange identifies beta(d) with the parity difference of U_(2d),V_(2d); it does not evaluate either bit. The folded coefficients capture actual cross-order cancellation before any incidence estimate.

## 2. Sharper compensation criterion on the two cylinders

Let U={n=163 or 463 mod510}, and use global normalization d_N(E)=#(E intersect U intersect [2,N])/N. Here k=81 or 231 mod255. Any d divisible by 5 or 17 is inactive in all three clock positions. If 3|d, only the k position can occur: both cells have k=0 mod3, k+1=1 mod3, 2k+1=1 mod3. The central kappa position requires gcd(d,510)=1. On either cell, a compatible divisibility condition has conditional natural frequency gcd(d,255)/d (for the central position d must be odd). For d>1 the three possible positions are disjoint since gcd(k,k+1)=gcd(k,2k+1)=gcd(k+1,2k+1)=1. These statements do not claim independence between different d.

For R fixed take Q_R to be the ordinary finite prime selection with folded order d=r_p if r_p odd, d=r_p/2 if r_p even, satisfying d<=R. Each selection is finite by divisibility of finitely many nonzero EDS terms. Truncation preserves both original orders d and 2d at odd d, so the above rho,kappa apply exactly up to R. Set
 H_R(N)=sum_(R<d<=N,gcd(d,85)=1) rho(d)/d
          +sum_(R<d<=N,gcd(d,510)=1) kappa(d)/d,
 T_R=2 sum_(p>=5,p=3 mod4, folded order>R) 1/(p*r_p).
T_R tends to zero by the established convergent index-digit sum. Pointwise sign mismatch requires at least one omitted active bit or omitted index digit. Each of the two neighboring positions contributes at most floor((N+1)/(2d)) hits in [2,N], and the central at most floor(N/d); counting all these indices rather than only U is an upper bound. There is no per-order +1 error. Thus
 d_N(Q != Q_R) <= (1+1/N)*(H_R(N)+T_R).
All bits are interpreted as integers 0 or 1 in the upper bound. This is sufficient, not necessary; periodic divisor sums may have divergent raw harmonic spectra.

The existing finite-model separation with S_Y at Y=999983 gives liminf d_N(S_Y != L Q_R)>=c=0.00193402093678... for every fixed R and every fixed 17-free periodic sign L (in particular L=1). The mismatch triangle inequality yields
 c <= liminf_N [d_N(S != LQ)+d_N(S != S_Y)+(1+1/N)*(H_R(N)+T_R)].
Consequently if the two folded harmonic series over rho,kappa converge, then liminf d_N(S != LQ)>=c-limsup d_N(S != S_Y). Conversely if S=LQ eventually on U and limsup d_N(S != S_Y)<c, at least one folded series must diverge. This is a weaker sufficient summability hypothesis than the earlier separate beta/epsilon/gamma absolute harmonic condition: cross-order parity cancellations occur before summation, and additional 3,5,17 exclusions are built in. No convergence or divergence of either new series is established here; nor is the full split tail bounded. The numerical c is reused, not a new cutoff scan.

## 3. Extra exact signed rational two-torsion law

For odd n let c_n=|g_(2n)/w_n| (as in torsion_paired_isogenous_primitive_spectra.md) and c_n^*=g_(2n)/w_n. It is a signed integer. The normalized isogenous Ward congruence gives g_(2n)=n mod8, and original w_n=n mod8 for odd n, hence
 c_n^* = 1 mod8.
Every prime dividing c_n is 1 or 7 mod8 by the earlier descent restrictions, and c_n is odd. Therefore
 (-1)^sum_(p=7 mod8) v_p(c_n) = sign(c_n^*).
In particular the complementary multiplicity parity of the rational T spectrum is resolved by a signed EDS ratio. Its desired distinct-prime sign is exactly
 (-1)^sum_(d|n)tau(d) = lambda(c_n)*sign(c_n^*)*(-1)^# {p|c_n:p=1 mod8,v_p(c_n) positive even}.
The last correction splits, using v_p(c_n)=s_p+v_p(n) at m_p=r_p/2|n, into even primitive depth and the already controlled index digit. This is not a Liouville evaluation. It complements the earlier period-three character (3/c_n)=(-1)^1_(3|n); no claim that these characters determine lambda(c_n).

## 4. Executed finite checks

Actual Python/SymPy exact arithmetic: signed ratio through odd n=41, complete factorizations of original division terms through order12 and H_n*c_n at n=7,9,11, all exact finite-field reduction orders for the resulting prime factors by scalar multiplication and prime divisors of the order. Replayed Q at odd n=3,5,7,9,11 via direct and folded formulas. The local script printed:
T 1 1 {}
T 3 -7 {7:1}
T 5 -23 {23:1}
T 7 39889 {113:1,353:1}
T 9 -27466831 {7:1,1831:1,2143:1}
T 11 -204734091383 {79:1,337:1,2351:1,3271:1}
Columns (d,beta(d),beta(2d),gamma(2d),tau(d),rho(d),kappa(d)):
3 0 1 1 0 1 1
5 1 1 1 0 0 0
7 1 1 1 0 0 0
9 0 0 0 0 0 0
11 1 1 0 1 0 1
Q signs 1,1,1,1,-1; PASS.
At d=7 the entire paired primitive order contribution (7 and 14) vanishes for every odd index, including on U, with epsilon zero there. At d=11 the neighboring positions cancel but the central survives. These demonstrate the genuine improvement over summing separate primitive incidence bounds. No extrapolation to infinite orders. No new large-prime primality proof, full CI, or independent human review.
