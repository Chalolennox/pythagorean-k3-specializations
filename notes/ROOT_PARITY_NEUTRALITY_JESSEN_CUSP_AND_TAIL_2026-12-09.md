# Neutrality Jessen function: exact cusp, quantitative convergence, conditional sieve moments

AI-authored; independent review pending. Continues 5397d0d. Actual local Python/mpmath/NumPy/Fraction calculations in this turn, using /tmp/neutral_active_100k.json (642 active primes generated in prior turn from the archived prime root data and BSGS). The finite-field generation was not rerun in this turn. No new neutral index, no proof of infinitude or value of the limiting survivor density. Main and PR83 unchanged.

## 1. Jessen function and atom at zero

Write Z=Z_J, a_n=Z(n), alpha_B the finite-prime survivor density, alpha=lim_B alpha_B=Haar measure of A=0 on profinite integers as in 5397d0d. Z is a nonzero holomorphic almost periodic function on every strip. Classical Jessen-Tornehave theorem (Mean motions and zeros of almost periodic functions, Acta Math. 77 (1945), DOI 10.1007/BF02392225; search excerpts consulted this turn; also DOI 10.1112/jlms.12771) supplies existence and convexity of J(y)=lim_X X^-1 integral_0^X log|Z(x+iy)| dx and the zero-frequency formula at differentiability heights a,b:
nu((a,b))=(J'(b)-J'(a))/(2*pi).
Equivalently J''=2*pi*nu as positive measures. Z has real coefficients, so J even. Its exponential type bound implies J(y)<=const+2*pi*|y|, thus 0<=J'_+(y)<=2*pi for y>=0 by convexity.

For sufficiently small delta>0, all zeros in |Im z|<delta occur in pairs about integer centers as classified in 5397d0d (a double real root counts twice). The density of pair centers, in the iterated limit delta down to0 after X to infinity, is alpha, by the profinite distribution sandwich a_n<=c*delta² sufficient, a_n<=C*delta² necessary, uniform constants. Choose delta tending to0 through differentiability heights of J, so Jessen formula gives nu((-delta,delta))=J'(delta)/pi. Boundary center errors O(1) by disjoint local disks. Taking limit, nu({0})=2*alpha. Hence
 J'_+(0)=2*pi*alpha, J'_+(0)-J'_-(0)=4*pi*alpha,
 J(y)=J(0)+2*pi*alpha*|y|+o(|y|).
The axis atom is an atom of the limiting zero measure, not necessarily the asymptotic density of actual axis zeros: even the countermodel in 5397d0d with positive profinite survival mass but only one actual real zero has positive Jessen cusp. The theorem identifies the exact obstacle to interchanging the limits; does not establish alpha>0, exact neutral density, or infinitude.

## 2. Quantitative convergence of J_B(0)

At real x, sum of all d kernels K_{d,r}(x)=1 (finite Fourier expansion). Hence 0<=Z_B<=Z and the omitted sum is nonnegative. Once B>=83, the first prime p83 contributes four terms with d=39, giving Z_B(x)>=c sin²(pi x), c=4/(83²*39²)>0, since denominators sin²<=1. Valid also by continuity at integers. For w in (-1/2,1/2) nonzero, mean of omitted sum on x=n+w over integers n is rho_tail=sum_{p>B}|R_p|/(p² d_p), independent of w (all nonconstant frequencies nonintegral). Jensen concavity in n and the lower bound give
 0<=J(0)-J_B(0)<=integral_{-1/2}^{1/2} log(1+rho_tail/(c sin²(pi w)))dw
 =2 asinh(sqrt(rho_tail/c)).
Justification for integrating the mean: uniform majorant log(1+sum_{p>B}p^-2/(c sin² pi w)) integrable, using absolute uniform periodic approximation for each w!=0. Last identity follows from standard integral log(A-B cos theta) or differentiation in rho_tail/c, then value zero at 0.

Unconditional improvement using reduction order: x(dP)=U_d/V_d primitive; each good prime of order d divides V_d. Standard canonical-height comparison gives log V_d=O(d²). For p>B, d_p<=R, their number at fixed d is <=log V_d/log B. With |R_p|<=12, sum weighted exposure <=12/(B² log B) sum_{d<=R} log V_d/d = O(R²/(B² log B)). For d>R, <=12/R sum_{p>B}p^-2 = O(1/(RB log B)) by Chebyshev. R=floor(B^(1/3)) yields rho_tail=O(B^-4/3/log B), hence
 J(0)-J_B(0)=O(B^-2/3/sqrt(log B)).
This is a weighted logarithmic mean estimate, not a bound on unweighted survival tail or a uniform strip count at tiny heights.
Explicit arithmetic evaluation at B=100000: actual numpy sieve primes B<p<=30m, sum ceil(10^24/p²)/10^24, add integer tail 1/30m rounded upward, gives upper 8.3374764948475e-7 for sum p>B p^-2. Exact Fraction orbit recurrence for d<=80, count bound floor(log_B V_d) via repeated integer division (computed count may be larger than actual count, never smaller for primes strictly >B). At R=60 obtain low-order contribution upper 7.975069272051623e-8 using min(12/d,1)/B² times count. Thus rho_tail<2.437667e-7 and J(0)-J_100000(0)<1.464 (rounded conservatively). No factoring large sextics. Asymptotic estimate is more important than this loose explicit bound.

## 3. First-prime Jessen curve, numerical calculation

For cutoff83 only, d=39, R=[12,16,23,27]. Put q=exp(2*pi*i*z/d), q_r=exp(2*pi*i*r/d). After separating 35 real double zeros, the nonreal zeros are the roots of the degree-six polynomial P(q)=sum_r q_r prod_{s!=r}(q-q_s)^2. This comes from csc² expansion as rational function q. No roots at poles. Leading Laurent coefficient magnitude c_top=|sum q_r|/(p² d²). Numerically computed all six polynomial roots with mpmath 70-digit precision, residuals <4e-69 (not rigorous root isolation); corresponding z modulo39:
19.5 +/-4.9812321973130041 i;
13.9207774939393498 +/-2.23334839453205736 i;
25.0792225060606502 +/-2.23334839453205736 i.
J_83(0) approximately -13.767376164595230518, from log(c_top)+(2*pi/39)*sum upper heights. For y>=0 exact shape in terms of upper heights h_j:
 J_83(y)=J_83(0)+(2*pi/39)*(35*y+sum_j max(y-h_j,0)).
Thus right slope begins 5.6387560449, jumps twice at the near-equal heights (exact equality follows symmetry z->39-conj(z), the two roots are paired by it if numerical root association certified; here report numerical equality), finally reaches 6.1220779916. For any finite B Laurent polynomial, analogous formula with all nonreal upper root heights counted with multiplicity and survivor count. Full J not claimed piecewise linear.

Numerical real-axis J_B(0): integral over cells n+[-1/2,1/2], use sin²(pi w) factor with exact log integral -2log2. Remaining sum p^-2 d^-2 csc²(pi(n+w-r)/d), subtract singular -2log|w| in hit cells and add exact integral 2+2log2. Gauss-Legendre order16/32 on each half cell. Complete-period numerical means for 83,149,197 respectively -13.7673761646,-13.5410645638,-13.4010445085, order16 and32 agree within numerical rounding. For B307,1000,10000,100000 use 8192 independent uniform residues modulo exact lcm of d, Python Random seed20261209, numerical means -13.3323,-13.2328,-13.1802,-13.1254, MC standard errors .0218,.0214,.0211,.0213. These are estimates, not rigorous quadrature enclosures or confidence intervals. Do not infer a monotonic MC sample sequence in general; exact J_B(0) nondecreasing from positivity. Corresponding sampled survival at100000=.6134033 (not exact). 

## 4. Rigorous finite sieve bounds without independence

For p<=100000 active list (642), let X=sum indicators. For individual pair p,q, probability both hit equals # compatible residue pairs (r mod d_p,s mod d_q) with r=s mod gcd(d_p,d_q), divided by lcm(d_p,d_q). Thus exact CRT moments can be calculated without materializing massive total period. Numerical exposure .4700374182793723, E X² .6829451435611988. Independent-product estimate .6202519656312431 is only heuristic. Stronger rigorous bound conditions on S=survival of first four active primes, whose M=4093908, |S|=3418182. Let Y count hits from remaining638. For any residue z mod l, Haar measure of S intersect this residue is count of surviving base residues congruent z mod gcd(l,M), divided by lcm(l,M). This computes E[1_S Y], E[1_S Y²] by CRT on each single and pair. Actual NumPy alive array and exact integer CRT; per term rounded down/up at scale10^20, accumulation encloses both moments. Results rounded:
 .247889963552939 < E[1_S Y] < .247889963552942,
 .326053153595867 < E[1_S Y²] < .326053153595871.
Union bound and Cauchy-Schwarz:
 mu(S)-E[1_S Y] <= alpha_100000 <= mu(S)-E[1_S Y]^2/E[1_S Y²].
Thus .58705<alpha_100000<.64648. Conditional on completeness of the previously regenerated/verified active list through100000, exact finite-period bounds. Since alpha<=alpha_100000, gives J'_+(0)<2*pi*.64648 (approx4.06196) but no lower bound for alpha. Lower bound for finite cutoff only. The sampled .6134 lies in interval.

## 5. Exact shrinking strip criterion from arithmetic height

For a nonreal zero z with |Im z|<=1/200, previous local classification locates nearest nonneutral integer n with a_n<=3(Im z)^2. If n>=1 and eligible prime exists, a_n>=1/p_min(n)^2>=1/|F_n|², F_n primitive sextic (nonzero). Therefore |Im z|>=1/(sqrt(3)|F_n|). In particular for M_N=max_{1<=n<=N}|F_n| and delta_N=min(1/400,1/(2M_N)), zeros with 1/2<=Re z<=N+1/2 and |Im z|<delta_N are EXACTLY the real neutral double zeros. No numerical ambiguity at this arithmetic-dependent scale. Canonical height gives log M_N=O(N²), so a uniform choice exp(-C N²) for sufficiently large C works. This scale shrinks much faster than fixed-strip asymptotic Jessen formula permits; a uniform lower count of zeros at this scale would prove infinitude, but is not obtained. The Jessen cusp and convergence of J_B(0) do not imply such a count. No new neutral index or conclusion about root-number sign.
