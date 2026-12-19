# Dyadic antisymmetry and improved zero-twist orbit hybrid density (2026-12-16)

Status: Proof given, AI-derived, human review pending. Uses the canonical first-branch local signs and conductor, section45 zero-twist formula, sections40/46/47 lifting and growing-hybrid transfer (in particular the named rank-two accessible-order height bound), and translated_orbit_joint_transfer_density.md formal depth calculation. Exact arithmetic independently replayed locally; scripts and observed output archived. No full omitted-prime tail bound or Problem H conclusion. Main and PR83 untouched.

## 1. Wild factor on the original branch

Let J:y²=z³-2z²+2z, P=(1,1), t_n=1-z(nP). For n>=2, Z=E_t^(d0), d0=64tD(t)/((1+t²)(1-t²)^3), D=t^6-30t^4-24t²-1. Section45 writes W(Z)=G K product L_p with G=sign(d0), K=-w2(Z)w3(Z)(-1,d0)_2(-1,d0)_3 and L_p=-(2(F_n/p^e)/p) when e=v_p(F_n)>0 is even, +1 otherwise. The first branch has square hypotenuse. E_t has good reduction at 3 on this branch (P has order3 in J(F3), so t=0 or infinity mod3). The good-reduction twist rule gives w3(Z)=(-1,d0)_3, hence K=-w2(Z)(-1,d0)_2.

For even n, z is a rational square of negative even 2-adic valuation, and s=1/t belongs to 4Z2. Rewrite
    d0=-64s*(1-30s²-24s⁴-s⁶)/((1+s²)(1-s²)^3).
The quotient after -64s is 1 mod8; -s=1/(z-1) has squareclass 1 or 5 since z is a square and 1-1/z=1 or5 mod8. Thus d0 is square or the unramified class5. The original w2=-1 and f2=6 on even indices, so w2(Z)=-1 for both classes. The Hilbert symbol is +1. Consequently K=+1 at every even index.

For odd n the two cosets +/-1 mod4 are separately uniform on t in 8Z2. Indeed 4P=(961/400,21359/8000) has formal parameter depth exactly2; the formal logarithm at depth2 identifies its generated closure with 4Z2. On either translate +/-P the local y-coordinate is +/-1+4u with u uniform on Z2 (dy/(3z²-4z+2) is the invariant differential, denominator unit). Write z=1+8v. The relation
    (y²-1)/8=+/-u+2u²=v+8v²+64v³
is an isometry on Z2 on each side, by unit difference quotients and bijectivity mod2, hence v uniform. More precisely j -> t_(epsilon+4j)/8 is an isometry of Z2 onto Z2: differences in formal logarithm and y have equal valuation 2+v2(j-j'), and differences in y² and z then have valuation 3+v2(j-j'). Consequently the measure-preserving involution t -> -t on each such coset corresponds to j -> j' with j'=j mod2, so n'=n mod8.

The zero-twist short model is unchanged under local t -> -t, whereas d0 changes to -d0. Since (-1,-1)_2=-1, K changes sign. Extend the involution to the profinite index group by changing its 2-component only and fixing all odd components. This proves E[K|odd]=0 and E[K]=1/2, where E denotes profinite expectation. Null pole/zero points are immaterial. This is not a global rational reflection of orbit points. In particular all finite-local factors at an odd prime whose period divides r_p*p^m with 16 not dividing r_p are fixed by this involution, even if the factor depends on arbitrarily deep p-adic lifts. Only clocks with 16|r_p can obstruct odd-index antisymmetry.

## 2. Prime 23 is regular on its accessible roots

Although disc(D) is divisible by 23, D mod23=(t-5)(t+5)(t²+9)^2. The exact finite orbit has order10; its only hits are n=2,8 mod10, both t=18=-5 mod23, with D'(18)=9 mod23. The ordinate there is a unit. The formal parameter of 10P has valuation1 at 23: z(10P)=5979893522075890561/178248417060236644 has denominator valuation2. Therefore both accessible hit discs have the simple-root, depth-one isometry of section47.3. Positive even valuations have conditional mass 1/24, half of those normalized units have negative L_23, and the total negative mass is (2/10)/(2*24)=1/240. The full L_23 is fixed under the odd-index involution (it is also identically +1 on odd indices).

## 3. Improve the explicit rare-mass estimate using square denominators

For p>=5,p!=23 retain section47.3 decomposition L_p=A_p H_p, baseline and rare part. For r_p=ord(P mod p), h_p accessible signed hits, mu(H_p=-1)<=h_p/[2 r_p(p+1)]. For odd-index incidence with r even use h_p^odd instead. These statements apply to exceptional formal depths as in section47.3. Section40.2 proved log H_r<=r² log8 for the primitive projective x-height of rP. Its denominator is a square (standard integral Weierstrass denominator property); each good prime of exact order r divides that denominator with exponent >=2. Thus the number of primes in (X,2X] of exact order r is <= r² log8/(2 log X), improving the previous estimate by a factor of two in its low-order term.

For X>=100000 split at T=floor(X^(1/3)). Using the elementary bound #primes in (X,2X]<=2X log2/log X from the central binomial coefficient:
    sum_(X<p<=2X) 1/(p r_p)
      <= [log8/4*(1+X^(-1/3))+2 log2]/(X^(1/3) log X).
As in section40.2 sum the dyadic blocks, bounding logs below by log B and using geometric series at B=100000. Multiply by12 to bound the support mass before the half-unit correction. With rational bounds log8<2.08, log2<0.6932, B^(1/3)>46.4, log B>11.51, 1-2^(-1/3)>0.2062, the resulting upper bound U_all=208539750/997998721<0.208958. This is a Haar mass estimate, NOT an actual integer-index large-prime tail estimate.

For the high dyadic clocks 16|r use T=floor(3 X^(1/3)). Since sum_(r<=T,16|r) r<=T²/32+T/2, the low-order contribution is <=log8*(T²/64+T/4)/(X log X). The high-order contribution <=2 log2/((T+1)log X). Multiply by6 to directly bound the negative rare mass (half the worst-case 12 hits), sum dyadic blocks as above. The resulting upper bound
    U_high=6*(2.08*(9/64+(3/4)/46.4)+2*0.6932/3)/(46.4*11.51*0.2062)
           <0.042948.
It bounds in particular the high-clock negative rare mass restricted to odd indices.

New exact finite scan p<=100000 (all primes >=5 except23) with the archived section40 C++ BSGS order and projective x-ladder algorithms, adapted to count odd hits at clocks divisible16. Exact orbit walks at p<=2000 or exceptional depth; conservative upper bound12 at other primes. Upward-round each h/[r(p+1)] to denominator10^12. Output:
    exception 29 12 hits 0
    exception 797 136 hits 0
    count 9589 exceptions 2 all support numerator 11186861360 high odd support numerator 808800177 scale 1000000000000
Thus all baselines A_p through B0=100000 are neutral (only the two exceptional primes, both with no hits). Combining the finite scan and analytic bounds, total negative rare mass including23 is at most
    M=(11186861360/10^12+U_all)/2+1/240 <0.114240,
and the negative high-clock rare mass on odd indices at most
    M_high=808800177/(2*10^12)+U_high <0.043352.
No independence among the primes is assumed. The estimates use the section47.3 normalized-unit lifting law, not independent root-number evaluations.

## 4. Stronger growing-hybrid threshold

Use exactly section47.4 growing hybrid with baseline cutoff B0=100000, full L23, and all H_p for p<=Y(N)=N sqrt(log N) or r_p<=T(N)=sqrt(N)(log N)^(1/4). Let Q be the profinite limiting product of these rare factors including23; it exists almost everywhere by summable negative masses. All finite-product means converge by the same union bound. By the previous growing-hybrid transfer theorem (including its rank-two accessibility estimate), the limit of the actual integer hybrid density is given by the real-local product average.

The lower bound for E[KQ] is 1/2-2M by comparison with K. For the upper bound, on even indices the contribution is <=1/2. On odd indices the product of K with all low-clock factors (16 not dividing r) is antisymmetric under the involution of section1. This holds for finite products and passes to the limit by summability; L23 is fixed as well. Adding the high-clock factors can increase the odd-index integral by at most twice the high-clock negative mass on odd indices. Therefore
    1/2-2M <= E[KQ] <= 1/2+2M_high,
    0.271521872... <= E[KQ] <= 0.586703324....

Let alpha=mu_real(G=+1); section47.2's rational interval certificate gives .386<alpha<.387. The limiting positive hybrid density is (1+(2alpha-1)E[KQ])/2. Real Haar distribution independent of finite index congruences, and the section47.4 truncation argument, justify this formula. Exact rational arithmetic now gives
    positive hybrid density >= 0.433115821... > .433,
    negative hybrid density >= 0.530681971... > .5306.
For the negative bound use 1/2+(.113)*(1/2-2M). These improve the earlier uniform >.386 lower bound in section47, and in particular show a definite negative bias in the growing hybrid, not the full sequence. The stronger upper bound for the wild-plus-rare expectation depends on the 16-divisibility clock separation.

Consequently, for the omitted negative PRODUCT discrepancy of section47.5, liminf density <.433 suffices for positive upper density of BOTH actual zero-twist signs; limsup <.433 suffices for positive lower densities. If negative signs alone are absent eventually, the omitted discrepancy must have lower density >.5306. If positive signs alone are absent eventually, it must have lower density >.433. No bound of either strength for the actual omitted discrepancy is established. Exceptional baselines above B0 and the high-high rare sector are still uncontrolled. No proof of sign infinitude on Z along nP or of Problem H for E.

## 5. Verification

Executed local C++ scan (0.31 s, g++ -O3 -std=c++17) and Python exact Fraction checks of 4P, 10P, the 23 hits and derivative, 2-adic reflection at finite precision for odd n<=32, even twist squareclasses for even n<=32, and rational analytic thresholds. See code/verify/pr93_zero_twist_phase.cpp, code/verify/pr93_zero_twist_phase.py and notes/data/pr93_zero_twist_phase_output.txt. These are observed arithmetic checks rather than an independent local root-number engine or full CI. No change to canonical paper.
