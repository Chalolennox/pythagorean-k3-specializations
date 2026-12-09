# Integer harmonic spectral shifts: exact Poisson count and rigidity obstruction in the actual hull

AI-authored; independent review pending. Continues 639a828 and 24db156. Original p^-2 weights, strong neutrality. No new exact neutral index or proof of infinitude. Actual Python/NumPy local companion root and Fourier calculations this turn from /tmp/neutral_active_100k.json (previous 642-prime table, not regenerated). Main and PR83 unchanged.

## 1. Finite-window integer Fourier coefficients and positive inversion

Let the two companion zeros in cell n be n-l_n and n+r_n, l_n,r_n>=0. From 24db156, l_n=r_n=0 exactly when a_n=0; otherwise local equation with |g_n(w)|<.2 gives a_n/1.2 <= l_n,r_n <= a_n/.8 <1/4. Write F_N(k)=sum_{n=1}^N integral_{-l_n}^{r_n} exp(-2*pi*i*k*u) du, k integer. These are exactly the integer-frequency Fourier coefficients (unnormalized) of the spectral-shift indicator on [1/2,N+1/2], since exp(-2*pi*i*k*n)=1. F_N(0) is gap trace. For k!=0,
 F_N(k)=sum (l_n+r_n)*sinc(k*(l_n+r_n))*exp(-pi*i*k*(r_n-l_n)),
 with sinc(x)=sin(pi*x)/(pi*x). In particular |F_N(k)|<=N/(pi*|k|).

For eta>0 period-one Poisson kernel P_eta(u)=sum_{k in Z} exp(-2*pi*eta*|k|) exp(2*pi*i*k*u) = sinh(2*pi*eta)/(cosh(2*pi*eta)-cos(2*pi*u)). It is positive, has integral1 per period, and its series absolutely converges. Define
 T_N(eta)=N-F_N(0)-2 Re sum_{k>=1} exp(-2*pi*eta*k) F_N(k).
Then exact identity T_N=sum D_eta(n), where D_eta=1-integral_{-l_n}^{r_n} P_eta(u) du. For a neutral index D_eta=1. In general explicit formula
 D_eta(n)=(1/pi)[arctan(tanh(pi*eta)/tan(pi*l_n))+arctan(tanh(pi*eta)/tan(pi*r_n))]
 with arctan positive infinity=pi/2 for zero endpoints. This follows from primitive integral from0 to u: (1/pi) arctan(coth(pi*eta)*tan(pi*u)) for 0<=u<1/2.
Hence T_N decreases monotonically to S(N) as eta decreases to0. For a_n>0, arctan(x)<=x, tan(pi*l)>=pi*l and tanh(pi*eta)<=pi*eta give D_eta<= (2.4/pi) eta/a_n < eta/a_n, and trivially D_eta<=1. Also D_eta is comparable to min(1,eta/a_n) with absolute constants for eta<=1/4 (use l,r<=1.25a, tan on fixed small interval comparable to argument, tanh similarly). Thus
 0<=T_N(eta)-S(N)<=eta sum_{1<=n<=N,a_n>0} 1/a_n.
Using primitive sextic F_n nonzero, a_n>=1/|F_n|² at nonneutral n. Let M_N=max |F_n| for 1..N. Choosing eta=1/(8 N M_N²) gives error <=1/8. Truncating sum at K frequencies gives additional error <=(2N/pi)*exp(-2*pi*eta*(K+1))/((K+1)*(1-exp(-2*pi*eta))). Choose K large enough for this <1/8; rounding then gives exact S(N), provided individual Fourier coefficients evaluated with total error <1/4. Arithmetic height implies eta can be exponentially small in N²; large bandwidth not a new efficient algorithm or a lower bound for S(N). This is the finite-window Fourier counterpart of earlier exact phase and shrinking-strip formulas, with positivity and explicit monotone error.

At n7, full a_7=8.774698148757036e-42 from archived complete factorization. Thus the Fourier smoothing must resolve a gap of order 1.75e-41 to distinguish this from a neutral level; ordinary fixed frequency averages cannot do so. No new factorization this turn.

## 2. Actual numerical verification on finite truncations

Reused prior exact finite residue list; computed l,r by vectorized eight-step local fixed-point iteration as in 639a828. Fourier coefficients via sinc formula and score via arctan2(tanh(pi*eta),tan(pi*l)) to avoid cancellation. Numerical checks, not rigorous enclosures. For complete periods B=83,149,197, S(N)=35,956,21498 respectively; B=100000,N=10000 finite-table survivor count6223. Selected normalized Re F_N(k)/N:
B,N,k=0,k=1000,k=10000,k=1000000
83,39,2.977619465505e-5,2.581629418683e-5,9.777940076742e-7,2.743480431788e-8
149,1092,3.192110017765e-5,2.785119440158e-5,1.141051353646e-6,2.936691786207e-8
197,25116,3.304141404186e-5,2.891490642252e-5,1.671419703598e-6,2.227947436164e-8
100000,10000,3.397348372563e-5,2.980666718362e-5,2.310346462988e-6,2.932367144379e-8.
Poisson scores (B=100000,N=10000): eta=1e-4:9247.9333378; 1e-6:7874.94564869; 1e-8:6991.28651105; 1e-10:6308.67221979; 1e-12:6223.93404656; 1e-14:6223.00934057. Rounds to finite-cutoff count at last scale. Full count unknown; truncation cannot distinguish 7 from neutrality. For B197 complete period eta=1e-8 gives21498.3112066; eta=1e-10 gives21498.0031121. Score calculated directly from endpoints, not by summing enormous Fourier series; numerical test verifies monotone scale behavior, not numerical Fourier inversion itself.

## 3. All integer-frequency means are identical on the actual profinite hull

Let A(h)=sum_p p^-2 1_{h mod d_p in R_p} on profinite integers Zhat, uniformly convergent continuous nonnegative function. Let C={h:A(h)=0}, closed, alpha=Haar(C). For each h in Zhat define translated sequence a_h(n)=A(h+n). Define H_h via cotangent sum with residues R_p shifted by -(h mod d_p) (no oddness assumption for h; use canonical cot representation rather than choosing a different additive regularization constant). All bounds of 24db156 are unchanged, because residue cardinalities and first active period remain fixed; H_h maps upper half-plane to upper half-plane and has limit i*pi*rho at imaginary infinity. Its companions have unique simple roots per integer cell and common roots exactly where h+n in C. Define l(h),r(h) as left/right displacements in cell0. These are continuous functions of h: regular part of cot sum after pole subtraction converges uniformly on |w|<=1/4, each prime term locally constant in h; local root uniqueness and uniform size bound give continuity, including at A(h)=0 where both displacements vanish. Then l_{h,n}=l(h+n), r_{h,n}=r(h+n). For each integer k the continuous function
 f_k(h)=integral_{-l(h)}^{r(h)} exp(-2*pi*i*k*u)du
 has averages along h+n converging uniformly in h to Haar integral c_k. Proof: approximate continuous f_k uniformly by a function constant modulo some finite integer m; average over full periods exactly Haar mean and remainder bounded by O(m/N). Therefore every profinite translate, including the actual orbit h=0, has the identical limiting integer harmonic spectrum:
 lim_{N->infinity} F_{h,N}(k)/N=c_k, independently of h.
For any eta>0, Poisson smoothing is a continuous function of h and its mean equals t(eta)=1-c_0-2 Re sum_{k>=1} exp(-2*pi*eta*k)c_k. Dominated convergence at eta down to0 gives t(eta)->alpha. Thus the entire integer-frequency mean spectrum determines Haar neutrality mass alpha exactly, but the limiting process does not necessarily give the actual integer density at h=0.

## 4. Stronger obstruction, using the actual arithmetic hull rather than an artificial residue system

Dichotomy for closed C:
(a) If C has nonempty interior, it contains a complete congruence class modulo some m, so original orbit has infinitely many positive neutral indices, with positive lower density (at least1/m).
(b) Otherwise C is nowhere dense. For each n in Z, C-n is closed nowhere dense. By Baire category, complement of union_{n in Z}(C-n) is residual and dense in Zhat. Every h in this set has NO common companion zeros at integer levels, yet has exactly the same limiting integer harmonic spectrum, gap trace and smoothed means as the actual orbit.
If alpha>0, by ergodicity of rotation h->h+1 on Zhat (characters or density of integer subgroup) and Birkhoff ergodic theorem applied to 1_C, Haar-almost every h has positive integer neutrality density alpha, hence infinitely many common zeros. In the case alpha>0 and C nowhere dense, both behaviors occur within the very same arithmetic hull with identical limiting integer-frequency coefficients. If alpha=0, countable union of C-n is Haar null, so a.e. h has no neutral level. The special origin h=0 is known to have some exact zeros but its infinitude remains unresolved.
No assertion that C has empty interior or alpha>0 for the actual curve. The first alternative would itself solve infinitude. These translates need not be actual rational elliptic orbits; they are limits of shifts of the exact residue system. The theorem shows precisely why even the complete collection of limiting mean integer Fourier coefficients cannot force common zeros of a specified hull element without additional arithmetic control of the orbit. A proof using quantitative finite-window discrepancies or additional arithmetic information is not ruled out.

## 5. Limitation

No new exact neutral index. No proof of alpha>0 or interior nonemptiness. Fourier inversion preserves the finite count but inherits the exponential arithmetic resolution scale. The hull theorem identifies the topological obstruction and provides a sharper test than the previous abstract countermodel. The next distinct target is whether the actual elliptic residue conditions force a congruence class entirely inside C (would imply strong positive density), or whether C is nowhere dense and h=0 requires a genuinely exceptional-orbit argument. Do not claim either has been established.
