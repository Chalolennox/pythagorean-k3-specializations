# PCC frequency leakage and averaged zero criterion

Proof given, human review pending. Strengthens KUMMER_PCC_UNIFORMITY_OBSTRUCTION_2026-12-02.md and KUMMER_ONE_SIDED_SMOOTH_EXPLICIT_FORMULA_2026-12-02.md. No proof of the required zero bound, full S2, (PG), (L), or Problem H. No new numerical computation.

## 1. Stronger obstruction to the literal published PCC

Source: Murty–Murty–Wong, The Chebotarev density theorem and the pair correlation conjecture, JRMS 33 (2018), 399–426, pp. 407–409, https://www-math.nsysu.edu.tw/~pjwong/stuff/PCC-JRMS.pdf . Checked Conjecture 3.2 and the kernel definition against page images. The printed range includes zero frequency; our observation concerns that literal range, not the conventional Montgomery conjecture away from the origin.

Write P_T(y)=sum_{|gamma|,|gamma'|<=T}4/(4+(gamma-gamma')^2) exp(2 pi i y(gamma-gamma')), and N(T) for the number of ordinates with multiplicity. Under GRH they are real. For T>=1 partition [-T,T] into at most 2T+2 bins of length at most one. At y=0 all pairs have nonnegative weight, and pairs in the same bin have weight at least 4/5. By Cauchy,
P_T(0)>=(4/5) sum_j N_j^2 >=(4/5) N(T)^2/(2T+2).
For each fixed nontrivial Artin L-function satisfying holomorphy and GRH, the zero count is asymptotic to T log A_chi(T)/pi as T tends to infinity. Therefore P_T(0) >> T(log A_chi(T))^2. This strengthens the earlier diagonal-only bound: any exponent r<2 in the literal all-frequency bound is impossible even for a single fixed character with a character-dependent constant. Conjecture 3.2 itself permits r=2, c=1, so this does not refute its existential formulation; it rules out the proposed saving specializations at the stated frequencies.

There is a stronger leakage result at nonzero frequency. With S_T(u)=sum_{|gamma|<=T} exp(2 pi i u gamma), Fourier inversion of the Lorentzian gives exactly
P_T(y)=integral_R 2 pi exp(-4 pi |v|)|S_T(y+v)|^2 dv.
This identity is for the full signed ordinates in the definition of P_T. For |u|<=1/(8T), real part S_T(u)>=N(T)/sqrt(2), since all phases are within pi/4 of zero. Integrate over |v+y|<=1/(8T) to obtain
P_T(y)>= (pi/(4T)) exp(-4 pi |y|-pi/(2T)) N(T)^2
>> exp(-4 pi |y|) N(T)^2/T.
In particular for fixed y, P_T(y)>>_y T(log A_chi(T))^2 as T tends to infinity. Merely deleting y=0 or imposing a fixed positive lower frequency does not repair r<2. A necessary growing-frequency condition for an upper bound c_chi T L^r in a regime with N(T)>>T L, L=log A_chi(T), is exp(-4 pi |y|) L^(2-r) << c_chi. This is a lower bound on the uncentered positive kernel statistic, not on the sign of the oscillatory sum sought for the sieve.

## 2. Leakage at the actual critical frequency

For the projective augmentation character chi of degree n=q^2-1, use intrinsic conductor A=|d_F|^n N f_chi and the archived upper bound log A=O_F(q^2 log q). There is also a uniform lower bound. For q sufficiently large, q is unramified in fixed F. At a place above q the mod-q cyclotomic character on inertia is surjective (local base unramified); the Weil pairing identifies it with determinant. Choose an inertia element with determinant not equal to one. Its affine action on the q^2 division points has at most q fixed points, since the linear part is not identity. Each other orbit under that element has length >=2, hence the number of orbits is <=(q^2+q)/2. In the augmentation representation the dimension of invariants under this cyclic element is the number of orbits minus one; the full inertia invariants are contained in these. The tame term of the Artin conductor is consequently at least (q^2-q)/2 at that place. Thus log A >= (q^2-q)log q/2. This applies to every nonzero projective direction; no wild contribution is needed.

The torsor field D has zeta_D/zeta_F=L(s,chi) entire, with [D:F]=q^2. The conductor-discriminant identity gives |d_D|/|d_F|=A. The uniform Dedekind zero count in Hasanalizade, Shen and Wong, Counting zeros of Dedekind zeta functions, Math. Comp., DOI 10.1090/mcom/3665, arXiv:2102.04663, states for T>=1:
|N_D(T) - (T/pi) log(|d_D|(T/(2 pi e))^[D:Q])| <= 0.228(log |d_D|+[D:Q]log T)+23.108[D:Q]+4.520.
Subtract the fixed F formula (zeros counted with multiplicity, quotient entire). At any fixed sufficiently large T, e.g. T=100, the leading log A term dominates the two error terms of size O_F(q^2) and the 0.228 log A error as q grows. Under GRH this yields N_chi(T)>>_F q^2 log q uniformly in direction. In the preceding lower bound take y=log X/(2 pi), so exp(-4 pi y)=X^(-2). For fixed T=100,
P_T(y)>>_F q^4(log q)^2/X^2.
If q asymptotic in size to sqrt X, this is >> (log q)^2. The strong PCC specialization c_chi=1/n,r=1 with intrinsic conductor would require O(log q) at this same fixed T and frequency, which is impossible uniformly. More generally the contradiction holds if q>=sqrt X/log^b X with fixed b<1/4 and q comparable on a polynomial scale. This is a barrier to using that particular uncentered Lorentzian statistic even after simply restricting to the actual critical frequency. It does not refute a centered or compact-frequency-window statistic or the desired signed zero bound. No claim for the strong PCC with a different, larger conductor parameter is made here; such a parameter must separately be audited.

## 3. Signed logarithmic average suffices

Choose fixed w smooth nonnegative, supported in (1/3,3), at least one on [1/2,2]. This slightly enlarges the support used in the one-sided smooth note; its left-line proof is unchanged (take x>3). Write M for its Mellin transform and A_Y(x) for the aggregate nonnegative prime-power sum of the majorants F_q for primes q in (Y,2Y], with weight w(Np^k/x) and log Np. At ramified places use inertia averaging as before. For p in (X,2X] and x in [X,2X] the ratio p/x lies in [1/2,2]. Thus the target weighted prime count is <= (log 2)^(-1) integral_X^{2X} A_Y(x) dx/x.

In the zero sum use the common cutoff |gamma|>pi/(2 log(6X)) for all x in [X,2X]; the discarded paired zeros are nonnegative by the same cosine proof in the preceding note. Call the remaining sum Z_Y^*(x). This common cutoff is important when interchanging the integral and the zero sum. The sufficient averaged hypothesis is
integral_X^{2X} Z_Y^*(x) dx/sqrt(x) >= -C sqrt(X) Y^alpha log^C X.
The exact integration kernel per ordinate is
sqrt(X) X^(i gamma) (2^(1/2+i gamma)-1)/(1/2+i gamma).
It is O(sqrt(X)/(1+|gamma|)), so averaging yields an extra high-ordinate decay, but no power saving by itself for bounded ordinates. Interchange is justified by absolute convergence for each finite family. The archived conductor bound and uniform unit-interval zero count give the crude absolute integrated bound O(sqrt(X)Y^2), up to logarithms; no improvement is proved here.

The averaged hypothesis gives count <= O((X/Y^2 + sqrt(X)Y^alpha polylog X + sqrt(X)polylog X + X^(-1/2)Y^2)/log X) by the preceding one-sided formula. A sufficient mixed-pair criterion uses a genuinely compact logarithmic averaging window: on t in [log X,log(2X)] use fixed common zero cutoff and coefficients a_gamma=q^(-2)M(1/2+i gamma) for all labeled zeros. With nonnegative h supported on a fixed neighborhood of [0,log 2] and h>=1 there, the exact mixed second moment integral h(v)|sum a_gamma exp(i gamma(log X+v))|^2 dv equals sum a_gamma conjugate(a_gamma') X^(i(gamma-gamma')) integral h(v)exp(i v(gamma-gamma'))dv. A bound O(Y^(2alpha)polylog X) suffices by Cauchy for the signed integral. This compact window avoids the forced sampling of zero frequency in the Lorentzian identity. No such bound is established; formal diagonal terms do not control the mixed sum.

## 4. Separate the rough cases

Retain the archived near-critical band sqrt(X)/log^A X<=d<=sqrt(X)log^A X, with R=N/d=cq or cqr, c<=log^B X, rough primes >X^(1/4-epsilon), epsilon<1/12. For cq, Hasse gives q between constant multiples of sqrt(X)/log^(A+B) X and sqrt(X)log^A X. The averaged hypothesis above with alpha<1 suffices for summability in this band, since sqrt(X)Y^alpha /X has a power saving.

For cqr, order q<=r; then q<=sqrt(R)<=O(X^(1/4)log^(A/2) X). The prime-level original GRH estimate is O(X/(q^3 log X)+q sqrt(X)log^C X), as follows from the exact projective normalization with q+1 direction fields of degree q^2 (no q^epsilon loss is needed at prime level). Sum q between X^(1/4-epsilon) and V=X^(1/4)/log^D X. After multiplication by log^(2A) X/X, the main term is power-saving and the error is O(log^(2A+C-2D) X), summable on dyadic X if 2D>2A+C+1. Thus outside a summable subclass, q>V and r>=q; from qr<=O(sqrt(X)log^A X) we obtain r<=O(X^(1/4)log^(A+D) X), and c<=O(log^(A+2D) X). This includes q=r. Both rough factors in the unresolved cqr subclass therefore lie in a polylogarithmic neighborhood of X^(1/4). Any fixed alpha<2 in the new averaged hypothesis suffices for cqr, since sqrt(X)Y^alpha /X gives X^(-(2-alpha)/4) times logs. The cq case still needs alpha<1 (or sufficiently strong endpoint logarithmic savings). This is a narrowing of the analytic requirement, not its fulfillment.

## Status

Decisive negative result: the literal r<2 all-frequency PCC is impossible even for fixed chi; for the projective torsor family its strongest degree-normalized version with intrinsic conductor is impossible at the actual q~sqrt X frequency and fixed height, because the Lorentzian window leaks the coherent zero-frequency mass. The positive result is a signed averaged sufficient condition and separate log-band reduction for cqr. Neither the zero bound nor the rough-index summability as a whole is proved. This is an analytic proof certificate, no numerical script or computation claimed. No PR83 modification. Human review pending.
