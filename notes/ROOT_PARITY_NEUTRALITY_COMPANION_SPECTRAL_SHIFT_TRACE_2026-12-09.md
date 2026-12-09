# Companion spectra: rank-one model, exact gap trace, Cauchy law

AI-authored; independent review pending. Continues 24db156. Strong neutrality, original p^-2 weights; no new exact neutral index or proof of infinitude. Actual Python/NumPy and Fraction computations on previously generated 642-prime table /tmp/neutral_active_100k.json, not regenerated this turn. Reran denominator/prime tail script /tmp/jessen_tail.py (exact rational orbit recurrence through d=80 and prime sieve through30m). Main and PR83 unchanged.

## 1. Finite rank-one model

D_N=diag(-N,...,N), v_n=sqrt(a_n), A_N^±=D_N±vv^T. Matrix determinant lemma gives det(A_N^±-zI)=det(D_N-zI)(1±H_N(z)), H_N=sum_{|n|<=N} a_n/(n-z). Odd regularization constants cancel by a_-n=a_n. H_N converges locally normally off Z to H_J, and after multiplying by sin(pi z) convergence extends across poles. Thus normalized secular functions approach the two companions (up to overall sign). Finite matrices share precisely those eigenvalues n with a_n=0: at such n both retain the coordinate vector; at a_n>0 the removable determinant value is nonzero, and at a noninteger simultaneous secular equations impossible. Finite trace difference exactly 2 sum a_n over |n|<=N. Do not identify that finite trace with the sum of gaps of the full infinite companions over the same window; boundary influence differs. Reference for general rank-one spectral perturbation context: https://doi.org/10.1007/s00020-021-02630-z (search result Springer Direct and Inverse Spectral Problems for Rank-One Perturbations of Self-adjoint Operators).

## 2. Exact spectral-shift representation

Let x_n^- and x_n^+ be the simple companion roots in cell (n-1/2,n+1/2) as in 24db156, gap Delta_n=x_n^+-x_n^- >=0. Define Omega=union_n (x_n^-,x_n^+). H=H_J is meromorphic Herglotz, real on R outside poles. H strictly increases on each pole-free interval. By local root locations, |H(x)|>1 holds precisely in Omega, apart from poles/endpoints, and H on half-integers is small. Define L(z)=log((1+H(z))/(1-H(z))) in upper half-plane with arg in (0,pi), since the Möbius ratio maps upper half-plane into upper half-plane. Boundary Im L=pi*1_Omega a.e. At poles L has a removable boundary singularity (ratio tends to -1); at companion endpoints logarithmic singularities integrable. This is a spectral-shift function of the Krein-Lifshits type (general context https://arxiv.org/abs/math/9601206), with no reliance on a singular infinite-rank-one operator construction.

Cot representation from 24db156 gives H(x+iy)->i*pi*rho uniformly in x as y->infinity, rho=sum_p |R_p|/(p² d_p), by normal summability and uniform limit of each cot term. Thus L_inf=2i arctan(pi*rho).

## 3. Exact finite-window trace and uniform discrepancy

At half-integers x, distance to any residue lattice >=1/2, so |H(x+iy)|<=pi*C for all y>=0, C=sum_p |R_p|/p²<=12/82. This follows from |cot(u+iv)|<=max(1,|cot u|), and (pi/d)|cot(pi*(x-r)/d)|<=2 (choose closest representative). Also |H_inf|=pi*rho<=pi*C<1/2 using pi*12/82<.46. Thus L analytic as function of H in disk |H|<=pi*C; derivative bounded by D=2/(1-(pi*C)^2). On y in [0,1], |H-H_inf|<=2*pi*C. On y>=1 expand cot in positive exponentials; termwise integration of absolute majorant gives
 integral_1^infty |H(x+iy)-H_inf|dy <= sum_p |R_p|/p² * [-log(1-exp(-2*pi/d_p))] <= W0=sum_p |R_p|/p² log(1+d_p/(2*pi)).
W0 finite since d_p<=2p for p>=83. Hence vertical integral of |L-L_inf| <=D(2*pi*C+W0), uniformly on all half-integer sides.

For positive integer N and half-integer endpoints a=m+1/2, b=a+N, integrate L-L_inf around rectangle with upper height T, initially lower height eta>0. Send eta down to0 (bounded imaginary part, or local log integrability), T up to infinity (uniform convergence), yielding exact identity:
 sum_{n=m+1}^{m+N} Delta_n = N*(2/pi)*arctan(pi*rho)
 + (1/pi) Re integral_0^infty [L(a+iy)-L(b+iy)]dy.
In particular
 |sum Delta_n - N*(2/pi)*arctan(pi*rho)| <= (2D/pi)*(2*pi*C+W0).
Uniform in m,N. Applies to finite truncations too; for complete period sides cancel exactly, giving exact trace. Full gap mean (2/pi) arctan(pi*rho). This measures total length, NOT number of nonempty gaps. No implication for common-zero infinitude.

Numerical certified constants conditional on prior complete 100k list: exact Fraction C_B=.0008067505500243445 (rounded), rho_B=1.697998817827001e-5, sum |R_p|*bit_length(d_p)/p²=.005202676175370801. For full C use C<C_B+12/100000<.000927; for W0 use log(1+d/(2pi))<=bit_length(d) on table, and for p>100000 use log(2p) and integral test sum_{n>B} log(2n)/n² <=(log(2B)+1)/B. Gives W0<.006788, D<2.001; uniform discrepancy <.017 (conservative .02). Reran exact denominator/prime tail computation from 9185e13: all prime p>B weight <=8.3374764948475e-7 (prime sieve B<p<=30m with scaled ceiling terms, plus integer tail1/30m), split by reduction order d<=60 using log_B denominator divisor count, giving rho-rho_B<2.437667e-7. Thus full mean gap rigorously between .0000339599 and .0000344476 (outward rounding), assuming complete previous table. Without table, finite constants still hold unconditionally by generic sum bound.

## 4. Exact continuous Cauchy distribution

For real t>=0, f_t(z)=exp(i*t*H(z)) analytic bounded by1 on upper half-plane. Boundary values a.e. at real x, |f_t(x)|=1. Rectangle contour, bottom approached from above by bounded convergence, shows
 |(1/X)integral_0^X f_t(x)dx - (1/X)integral_0^X f_t(x+iy)dx|<=2y/X.
For fixed y, let X->infinity in upper/lower error estimates, then y->infinity: uniform H(x+iy)->i*pi*rho proves characteristic function limit exp(-pi*rho*t). For t<0 use conjugation. By Levy continuity theorem the empirical distributions of real H_J(x) under continuous uniform x in [0,X] converge weakly to centered Cauchy with scale pi*rho. Explicitly limiting P(H<=u)=1/2+arctan(u/(pi*rho))/pi. For finite periodic truncation this is the EXACT distribution over one period, since its empirical distribution equals its period law. For any c>0, fraction of real line with |H|>c tends to (2/pi)arctan(pi*rho/c). At c=1 gives same gap mean as section3. No arithmetic sampling on integers in this theorem. Continuous statistics cannot identify which individual integer poles are missing.

## 5. Actual numerical checks

NumPy local root fixed-point iteration on prior table (no direct subtraction of large n coordinates). For each n compute j=(n-r) reduced into [-d/2,d/2], hit j=0, a=sum_hit 1/p². Regular g(w) via cot terms at nonhits and at hits use series (pi/d)^2*w/3+(pi/d)^4*w^3/45 for 1/w-(pi/d)cot(pi*w/d). Iterate w_+=a/(1+g(w_+)), w_-=a/(g(w_-)-1) eight times, initialized ±a; sum gaps w_+-w_-. Numerical only, not rigorous enclosures; exact identities proven above. Results cutoff, N, nonempty gaps, sum gaps, N*mean, difference:
83,39,4,.00116127159154685,.00116127159154685,-2.17e-19
149,1092,136,.0348578413939884,.0348578413939884,0
197,25116,3618,.829868155075392,.829868155075391,4.44e-16
100000,10,5,.0000280710558509421,.000339599763243278,-.000311528707
100000,100,47,.00336437760772894,.00339599763243278,-.0000316200247
100000,1000,381,.0341250047834063,.0339599763243278,.000165028459
100000,10000,3777,.339734837256346,.339599763243278,.000135074013.
First three are entire periods. These nonempty-gap counts are truncated, not full neutral counts.

Continuous Cauchy numerical check: one million uniformly spaced grid points offset .371 of a grid step over full periods of first three cutoffs. Tail frequencies at |H|/(pi*rho_B)>1,2,10 respectively:
83: .500000,.295167,.063451
149: .499996,.295169,.063449
197: .499999,.295175,.063470
exact predicted: .5,.2951672353008665,.06345103486110715.
Actual direct cotangent evaluations, not generated from Cauchy law. Numerical grid estimates only.

## 6. Rigidity obstruction and research limit

Even all these properties plus known real zeros at 0,±9 and positive profinite zero mass do not force infinitely many common zeros for general periodic-kernel sums. Keep the first four actual active prime residue sets (survival density 569697/682318). For each positive integer n!=9 not hit by those sets, choose a distinct integer period d_n>max(2n+18,2^(n+10)), residues ±n mod d_n, and a distinct new prime label p_n>d_n, increasing and >307. Assign original weight p_n^-2. None of 0,±9 is hit; every other integer hit by first four or its own new residue pair. All new periods obey Hasse-sized inequality d_n<=p_n+1+2sqrt(p_n); sum new incidence densities <1/512. Therefore positive profinite zero mass persists, but exactly three common zeros. Summability and d_n<=2p_n ensure cot representation, sine-type companions, Cauchy law and bounded trace discrepancy all apply. This is an abstract countermodel, not an elliptic reduction-order realization. It shows the actual orbit-specific arithmetic, rather than general spectral regularity or continuous gap statistics, must be used to prove infinite common eigenvalues. No new neutrality result.