# Elliptic norm sieve on the joint product and a reduced mod-4 parity target

2026-12-17. Proof given (AI-derived); independent review pending. Checked PR93 at f1a9117 and refreshed 590a5bd. Continues relative_liouville_real_sign_small_chunk.md, elliptic_quartic_liouville_squareclass_obstruction.md, isogenous_sextic_cyclotomic_norm_reciprocity.md. Main and PR83 untouched. New application of a published elliptic sieve to the actual joint norm product, and unconditional fresh odd-depth support in the cyclotomic factor. No actual Liouville bias or Problem H conclusion.

## 1. Apply the elliptic norm sieve to the joint product itself

For odd n>=3 use the positive coprime c,d, Z from the isogenous chart, and the signed coordinate product P=cd(d^8-c^8)/4. Let M=|F|P0, where P0 is the positive 6-free part of P. Put C: y²=h(x)=(x^4+2x²-1)/2 and
    G(x)=x^24-126x^20+111x^16-36x^12+111x^8-126x^4+1,
    f(x)=G(x)x(1-x^8).
Choose origin O_C=(1,1) on the smooth projective genus-one curve C. The degree-two morphism pi:C->J' has X=2x²,Y=4xy, and pi(O_C)=R=(2,4). Therefore phi=pi-R is an isogeny. With Q0=(3,-7), pi(Q0)=3R, phi(Q0)=2R, and Q0 is nontorsion. At kQ0, pi=(2k+1)R, so x=+-c/d for n=2k+1. C(R) is connected: h has exactly two real simple roots, and the two real sheets above the closed arc h>=0 of the real projective line join at the branch endpoints. In particular Q0 lies in the real identity component. Directly,
    f(c/d)=256 F P/d^34.
Thus |f(x(kQ0))| and M_n differ by a rational square and a member of the finite squareclass list {1,2,3,6}. The sign of x is immaterial to this absolute-value statement. The rational points where f vanishes on the kQ0 orbit are exactly k=0,-1, each a simple zero: G has no rational root (monic, constant1, G(+-1)=-64), x=0 gives no real y, and the only rational roots of 1-x^8 are +-1. Their images under pi have X=2 and Y=+-4. The poles at infinity are not Q-rational (leading coefficient 1/2). For every fixed nonzero rational a, the conic bundle
    u²+v² = a f(Q) w²
over C admits a nonsingular conic bundle model (local valuation normalization, characteristic zero), with a nonsplit fibre at O_C: f has simple zero and the residue lines split over Q(i). Apply Bhakta, Loughran, Rydin Myerson and Nakahara, The elliptic sieve and Brauer groups, Proc. LMS (2023), Theorem 1.2, https://doi.org/10.1112/plms.12520 (HTML theorem checked). Its hypotheses are a nonsingular conic bundle over an elliptic curve, infinite-order point in the real identity component, and nonsplit fibre over a multiple with imaginary quadratic splitting field. All hold here, including for a negative twist. It yields O(B/(log B)^omega) norm-soluble specializations |k|<=B for some omega>0 depending on the fixed data.

For any fixed finite rational prime set T, if every p=3 mod4 outside T has even valuation in M_n, multiplication by a squarefree product of primes in T makes M_n a positive norm from Q(i) (the elementary sum-of-two-squares norm criterion for positive rationals). Absorb that finite twist, sign and 2,3 factors into a in the preceding theorem, using that rational squares are norms. Taking the finite union, there is omega_T>0 with
    #{odd 3<=n<=N : no p=3 mod4 outside T has odd v_p(M_n)}
         <<_T N/(log N)^omega_T.
The same bound restricts to ANY fixed arithmetic subprogression of odd indices. This is genuine all-prime arithmetic, not a finite-cutoff extrapolation. It does not count the parity of the number of such primes. It concerns the joint M_n, not specifically F_n: the rational simple zero used in the sieve comes from P.

## 2. A multiple-shift version (independent inert support, not independent signs)

Fix distinct integer shifts j_1,...,j_s in the k-index. For any nonempty subset I, replace f(Q) by product_(i in I) f(Q+j_i Q0). At k=-1-max_(i in I) j_i there is a simple zero of exactly one factor, since the only rational orbit zeros are at k=0,-1 and the other arguments are <-1. No poles occur at rational orbit points. The same nonsplit fibre hypothesis applies at this multiple of Q0. Apply the theorem for all nonempty subsets and finitely many twists as above. For all but O(N/(log N)^omega) positive odd n (omega>0 depending on shifts and T), the vectors
    v_i(n)=(v_p(M_(n+2j_i)) mod2)_(p=3 mod4,p notin T)
are linearly independent over F2. Each is a finite-support vector, and this assertion is precisely that no nonempty subset has all coordinates zero after addition. In particular at least s distinct inert odd-depth primes occur across the shifted products. This is stronger than existence of one local obstruction, but the functional sum of coordinates can still take arbitrary prescribed bits on independent vectors. Thus the theorem does NOT imply sign independence or a lower bound on agreement of the full corrected Liouville signs.

## 3. Fresh primes in the actual remaining 1 mod4 population

For every fixed squareclass a, a rational point on C with H=(c^4+d^4)/2 in a Q*² yields a rational point on the double cover w²=(x^4+1)/(2a). The branch sets in the x-line of h and x^4+1 are simple and disjoint (exact gcd); the biquadratic cover is geometrically connected of genus5 by Riemann-Hurwitz. Faltings gives finitely many rational points, hence finitely many odd n with H_n of that squareclass, because X(nR) determines n up to sign. For any finite prime set T only finitely many squareclasses are supported in T, so all but finitely many odd n have a prime p outside T of odd valuation in H_n. Every odd p|H_n is 1 mod8, by the order-eight ratio c/d. This produces a genuinely fresh prime in the unresolved 1 mod4 population at almost every index, not merely in the 3 mod4 population detected by the norm sieve. But its contribution to omega(H) may be cancelled by other primes, and even positive valuations also enter the distinct-prime sign.

Similarly G(x) is squarefree and coprime to h; adjoining sqrt(G(x)/a) gives genus25 over C (48 simple branch points, none at infinity). Thus for every fixed finite T, all but finitely many odd n have an odd-depth prime of F_n outside T. The full f has 68 odd geometric valuations and the associated double cover genus35. These Faltings statements rule out fixed finite squareclass support on any infinite subprogression. They do not give effective onset, parity, or equidistribution. No claim of bounded number of primes being impossible.

## 4. Remove the entire 3 mod4 weighted population from the sign target

Use chi4(M)=(-1/M) for positive odd M. Define
    R4_n=(-1)^[sum_(p=1 mod4) v_p(M_n)+j_n].
Here j_n is exactly the earlier even-valuation correction, not discarded. Then Lcal_n=lambda(M_n)*(-1)^j =chi4(M_n) R4_n. Since H0 is 1 mod4, chi4(P0)=chi4(UV). Since signed F=-1 mod4, chi4(N)=-sgn F. Inserting into the established formula SQ=lambda(M)*(69/N)*chi4(UV)*(-1)^j gives, for ALL odd n>=3,
    SQ=-(69/N)*sgn(F_n)*R4_n.
On n=1483 or2203 mod12240 the earlier character law gives (69/N)=-1, hence exactly SQ=sgn(F_n)*R4_n. This removes the entire weighted 3 mod4 population regardless of valuations (j remains, including its 3 mod4 even-depth component). Therefore proving nonzero bias of the original Lcal is not necessary. If eventual equality SQ=+1 holds on either progression, R4 must equal sgn F eventually. The real positive fraction of F is
    delta_F = int_(1+sqrt(s0))^infty dx/sqrt(x(x²-2x+2)) /
              int_0^infty dx/sqrt(x(x²-2x+2)),
where s0 is the unique positive root of g(s)=s³-30s²-24s-1. Indeed t=1-x<=1 and D(t)>0 iff x>1+sqrt(s0). Irrational rotation gives this density on every fixed progression. Numerical quadrature gives delta_F≈0.20386731291947445 (not an interval certificate). Thus any limsup fraction of R4=+1 strictly greater than delta_F, or liminf strictly less than delta_F, rules out eventual equality. More locally, a proof of positive density of R4=+1 on the F<0 arc suffices. This is an alternative target to real-sign Lcal bias, not a proof of any R4 distribution.

## 5. A small actual norm population and checks

Exact x-only modular ladder modulo 547² on the two real-sign progressions, using n=a+12240j for all j mod547: at a=2203, t=284 mod547 and D(t)/547 =68+258j mod547. The unique square hit is j=322; hence v_547(F)=1 for 546/547 of this progression. At a=1483, t=495 mod547 and D(t)=104 mod547, so no hit. Since 547=3 mod4 and gcd(N,P0)=1, the prime 547 alone supplies a norm obstruction to M in the first population. The elliptic sieve above implies there are further inert odd-depth primes outside {547} for almost every index, not that this local sign equals the full Liouville sign. Exact gcd/squarefreeness of G,x(1-x^8),h checked by SymPy; real integral evaluated numerically with mpmath at 50 decimal precision after x=z² substitution. No full large factorizations, no estimate of actual R4 sign, no full CI or independent review. The current concurrent even-Gaussian script at 590a5bd is relevant to the residual 1 mod4 factors but no unverified result from it is used here.
