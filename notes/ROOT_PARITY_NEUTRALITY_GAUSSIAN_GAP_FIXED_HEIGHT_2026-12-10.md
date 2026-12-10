# Gaussian frequency gap and fixed-height reduction of the reflection norm

AI-derived; independent review pending. Continues b5aab64, 935a845, 7ad3b22 and d701d94. New GRH theorem: the weighted Abel boundary criterion is equivalent to a modified signed spectral statistic using ONLY ordinates |gamma|<=4, or any fixed T>sqrt(47)/2. Broad Gaussian scales and the remaining high ordinates have absolutely summable weighted contributions. This is NOT a bound on the raw high-ordinate contribution to the original kernel; the Gaussian split changes the kernel at low heights. Also proves exact growing low-frequency gap and fixed-level rigidity of finite signed-divisor matching. The retained fixed-height statistic remains unproved. No boundary finiteness, negative inert/full tail, exact-neutral infinitude/finitude. Main and PR83 unchanged. Actual mpmath checks of five Frullani and four Gaussian Fourier identities at 35 digits; no numerical L-function zeros or reduction-prime scan.

## 1. Normalized signed measure and arithmetic frequency gap

Keep G_l=G_(l,r_l), C_l=D_l*2^r_l and genuine meromorphic Q_l=G_l^C_l as in b5aab64. All signed gamma/conductor terms cancel exactly, no poles at 0,1 and no trivial divisors. Under the prior Dedekind GRH, set
 dmu_l(t)=(1/(l C_l)) sum_gamma ord_(1/2+i gamma) Q_l * delta_gamma(dt).
Include positive, negative and zero ordinates with signed multiplicities; central even order already proved. Write
 -(1/(l C_l)) Q_l'/Q_l(s)=sum_(n>=2) a_l(n) n^-s
on Re s>1. Coefficients are supported on rational prime powers n=p^j. At each place use the normalized projected class function Xi_l(1-P_l)/l; its absolute value <=2 on the finite group, or use Fourier coefficient mass <2, and inertia averages preserve the uniform bound. For each rational p the sum of residue degrees of places of L over p is <=24. Thus |a_l(p^j)|<<log p, uniformly in l,j, even at ramified primes. Outside fixed bad rational p and p=l, the affine part g_l is unramified, including primes ramifying in new quadratic twists. A nonzero inertia-averaged coefficient at p^j requires g_l(A^k,u_k)!=0 at some degree-f place, j=fk, hence l|#J(F_(p^j)). Hasse implies l<=4p^j. For p=l the same lower bound n>=l holds trivially. Therefore outside a fixed finite set S of bad rational primes (containing 2,3,23),
 a_l(n)=0 for n<l/4.
At fixed p in S, d701d94's potential-good-reduction argument gives a fixed m_p>=1 such that any nonzero coefficient at n=p^j requires l|#J_good(F_(p^(m_p*j))), so l<=4 n^m_p. (Use finite Galois local extension with good reduction, power by a multiple of the Galois group order; choose common exponent for finitely many places.) Thus the whole normalized prime-power spectrum has a gap log n>=c log l-O(1) for some fixed c>0. Moreover for every fixed beta>=0 with w_l=(loglog(3l))^beta the stronger summability
 sum_l w_l sum_(p in S,j>=1) |a_l(p^j)|/(p^j log(p^j)) < infinity
is exactly the absolute local-log-coefficient estimate of d701d94, section4, unchanged by Fourier mass <2. It follows directly by interchanging the sums using the above fixed integer group orders, which have O(j) distinct prime factors and loglog weights O((log(j+2))^beta). Do not replace this by merely an absolute bound on the sum of signed local factors.

## 2. Exact gap for signed zero tests

Use Fourier transform hat h(v)=integral_R h(t) exp(-ivt)dt. The Guinand-Weil explicit formula for the finite product/quotient Q_l (can use only completed Dedekind zetas from four-field/base change identities) gives
 integral h(t) dmu_l(t) = -(1/(2pi)) sum_(n>=2) a_l(n)/sqrt(n) * [hat h(log n)+hat h(-log n)].
All other terms (gamma, conductor, poles) cancel. Standard Weil explicit formula reference https://mathworld.wolfram.com/WeilsExplicitFormula.html and https://openmaths.org/courses/NT-EXPF/NT-EXPF-01.html (web text searched). Under GRH ordinates real; compact smooth Fourier support or Gaussian h is admissible; for non-even tests use even part since measure symmetric. In particular for any smooth compact Fourier support inside the growing gap, the signed test integral vanishes EXACTLY, including arbitrary translates of h. This is not a claim individual zeros coincide. It shows a fixed nonzero companion with surviving low-frequency Euler data cannot reproduce the growing frequency gap exactly. Gaussian tests of any fixed width are also superpolynomially small uniformly in translation, by the global gap and coefficient bound (sum over n>=exp(c log l-O(1)) of log n n^-1/2 exp(-const*(log n)^2)). The new stronger application below permits width shrinking as log(l)^-1/2.

## 3. Heat decomposition of the reflection-norm kernel

In b5aab64 the logarithm special-value difference can be written equivalently as
 (log Q_l(1)-log Q_l(2))/(l C_l) = -(1/2) integral_R K(t) dmu_l(t),
 K(t)=log[(t²+9/4)/(t²+1/4)].
The factor 1/2 counts each positive ordinate pair once and central multiplicity half. This follows from the paired Hadamard product and is exact. Absolute multiplicities per unit-height interval after normalizing by l C_l are
 |mu_l|([t,t+1]) << l log(2l(|t|+2)).
Indeed sum absolute constituent zero counts from their degree/conductor Riemann-von Mangoldt estimates on a unit interval, normalized absolute degree O(l) and root log conductor O(log l) as in b5aab64; the same bound for intervals crossing zero from the count up to height2. Thus integral K d|mu_l| finite for each l.

Frullani's identity gives
 K(t)=integral_0^infinity v(u) exp(-ut²) du,
 v(u)=(exp(-u/4)-exp(-9u/4))/u>=0,
 integral v=log9.
Exchange against the signed spectral measure by absolute convergence with K. Let u_l=lambda log l for fixed lambda in (0,1/6), and define the modified positive kernel
 K_l(t)=integral_(u_l)^infinity v(u) exp(-ut²)du.
Split K into u<=u_l (broad Gaussian scales) and K_l (narrow scales). This is a different kernel, not sharp height truncation of K.

## 4. Broad Gaussian scales are collectively summable

For 0<u<=u_l, h(t)=exp(-ut²) has hat h(y)=sqrt(pi/u) exp(-y²/(4u)). Use the exact explicit formula of section2. For good n>=l/4 (including p=l), with L=log l and y=log n, u^(-1/2) exp(-y²/(4u)) increases in u up to u_l for large l since y²>2u_l. Hence the good-prime contribution to |integral h dmu_l| is uniformly bounded by
 O(L^-1/2 * sum_(n>=l/4) (log n)n^-1/2 exp(-(log n)^2/(4lambda L)))
 << sqrt(L) * l^(1/2-1/(4lambda)).
For the last bound use integral comparison (or group n in e^j intervals); integral in y starts at L-O(1) and exponent f(y)=y/2-y²/(4lambda L) has derivative bounded strictly negative there, so integral << L exp((1/2-1/(4lambda))L). Extending sum to all integers harmless. Since lambda<1/6, exponent is strictly less than -1. Multiplying by integral v<=log9 gives an absolutely summable broad-scale good contribution over l with loglog weights.

At bad primes use the integrated Gaussian Fourier transform, not the crude global gap:
 integral_0^infinity v(u) sqrt(pi/u) exp(-y²/(4u))du
 = 2pi (exp(-|y|/2)-exp(-3|y|/2))/|y|, y!=0.
This is Fourier transform of K, derived by differentiating Fourier transform of log(t²+a²) with respect to a, or Laplace/Gaussian integral. All integrands nonnegative. Consequently the absolute bad-prime broad contribution is at most
 2 sum_(p in S,j>=1) |a_l(p^j)|/log(p^j) * (p^-j-p^-2j).
Weighted sum over l finite by section1. No loss from potentially small global gap c. Thus
 sum_l w_l |integral_R (K-K_l) dmu_l| < infinity.
This includes cancellations among all signed ordinates via the explicit formula, NOT a bound on the absolute zero contribution of broad Gaussians.

## 5. Narrow kernel localizes to a fixed height

For all t,
 0<=K_l(t)<= exp(-u_l(t²+1/4))/(u_l(t²+1/4)).
For fixed T>0, partition |t|>T into unit intervals and use the absolute multiplicity count in section3. For sufficiently large l,
 integral_(|t|>T) K_l(t) d|mu_l|(t)
 <<_T l^(1-lambda(T²+1/4)).
Indeed leading interval [T,T+1] bound O(l log l /u_l)*l^(-lambda(T²+1/4)), subsequent intervals geometrically smaller, same for negative. The log l from degree/conductor counts cancels u_l; fixed T constants harmless. If lambda(T²+1/4)>2 this is summable over l even with loglog weights. Such lambda<1/6 exists iff T>sqrt(47)/2=3.4278... . Explicit choice lambda=1/7, T=4 gives bounds O(sqrt(log l) l^-5/4) in section4 good part and O(l^-37/28) here. All other errors absolutely summable. This is a fixed-height localization of a MODIFIED kernel, not a claim the original integral of N_l(t) W(t) above4 converges by itself.

Combine sections3-5 and normal convergence at s=2 (7ad3b22):
 log G_l(1)/l = log G_l(2)/l -(1/2) integral_(|t|<=4) K_l(t)dmu_l(t)+e_l,
 sum_l w_l |e_l|<infinity.
Therefore by 935a845, for any fixed beta>=0, under preceding GRH,
 lim_(sigma down1) log mathscr G_beta(sigma) finite
 iff sum_l w_l/(l C_l) sum_(|gamma|<=4) m_l(gamma) K_l(gamma)
 converges to finite real number.
Here K_l(t)=integral_(log l/7)^infinity (exp(-u/4)-exp(-9u/4))*exp(-u t²)du/u. Any divergence of retained signed series must be to -infinity by earlier positive-series theorem, since omitted terms absolutely summable and factor -1/2. The low-height kernel is bounded by O(l^(-(t²+1/4)/7)/log l) uniformly on |t|<=4, but the normalized total absolute multiplicity bound O(l log l) remains far too large at small t. Thus no closure of convergence. In particular if the signed divisor vanishes throughout this fixed window for all sufficiently large l, the boundary would be finite (not established and not expected without further input). More generally a sufficiently strong signed low-window discrepancy estimate suffices. The theorem concerns growing division levels, not one fixed function.

## 6. Finite-discrepancy rigidity of a companion

Suppose a proposed independent companion R(s) is also a quotient of finite-order completed functions of order at most one with canceled gamma/conductor, pure reflection R(s)=R(1-s), normalized R(s)=1+O(exp(-c Re s)) on real s->+infty. If its divisor differs from Q_l's by finitely many points including multiplicities, Hadamard factorization gives Q_l/R=e^(a+bs) times a rational function (no unrecorded poles; assume meromorphic globally as Q_l). Reflection forces b=0. A nonconstant rational function approaching 1 cannot do so with exponentially small error; thus Q_l/R=1 identically. Exact matching up to finitely many signed discrepancies is only possible for a companion with identical Euler coefficients. This does not prohibit useful approximate matching on the fixed-height window, nor a companion whose construction already encodes the same arithmetic. The target is weighted approximation, not equality of entire signed divisors.

## 7. Checks and limitations

Actual local mpmath 35-digit quadrature of Frullani integral at t=0,.5,1,4,8 and Fourier integral at log(2), log(83), log(491), log(1619), all within 1e-30 of the analytical formulas. These are numerical identity checks only; proofs above are analytic. No actual zero ordinates, class numbers, new prime scan. Independent review pending. Main and PR83 unchanged.