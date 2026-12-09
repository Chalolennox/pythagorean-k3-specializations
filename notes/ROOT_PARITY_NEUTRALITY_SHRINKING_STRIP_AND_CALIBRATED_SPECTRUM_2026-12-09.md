# Shrinking strips, calibrated prime weights, and exact finite-window Jessen counting

AI-authored; independent review pending. Continues 9185e13 and 5397d0d. Strong neutrality (empty eligible support) throughout; all-one interpretation uses prior convention that the three norm factors cover this support. No new globally neutral index and no proof of their infinitude. Original function retains weights p^-2 except in explicitly distinguished calibrated variant. Actual Python/NumPy/SciPy calculations this turn with /tmp/neutral_active_100k.json, the prior 642-prime active residue table (not regenerated this turn). Replay code commit 1ad2ff5519a6f1460cd5e4e5e53e7752bd23ec37. Main and PR83 unchanged.

## 1. Unconditional shrinking-strip lower bound for original function

Z(z)=sum_p p^-2 sum_{r in R_p} K_{d_p,r}(z). Use previous uniform local theorem: if a_n=Z(n) small enough, disk |z-n|<1/8 contains exactly two zeros, counted with multiplicity, with |Im z|<=2 sqrt(a_n/b_*), b_*=1/(83²*39²), including neutral double root at a_n=0.

M_B=lcm(d_p for active p<=B). At n divisible by M_B, all such nP reduce to O at these primes, so a_n<=sum_{p>B}p^-2=O(1/(B log B)), using standard prime counting bound. Hasse implies M_B divides lcm(1,...,ceil(B+1+2sqrt(B))). Log of this latter lcm equals Chebyshev psi, hence by PNT log M_B <=(1+o(1))B. For fixed 0<epsilon<1 choose B=(epsilon/2)log X and X sufficiently large. Then M_B<=X^epsilon, and there are >=floor(X/M_B) multiples in 1..floor(X), each supplying two zeros in disjoint disks. Thus for some C_epsilon,
 N(X,C_epsilon/sqrt(log X log log X)) >>_epsilon X^(1-epsilon)
for integer X sufficiently large, with horizontal interval [1/2,X+1/2]. Strict strip inequality by enlarging C_epsilon. Could choose B=(log X)^beta, 0<beta<1, obtaining X^(1-o(1)) lower bound at height O((log X)^(-beta/2)(log log X)^(-1/2)). These are genuine shrinking-strip theorems but not the exp(-C X²) scale required to exclude nonreal roots. No assumption of positive profinite survival mass.

Exact arithmetic illustration using previous active table: log10 M_B at B=83,149,197,307,1000,10000,100000 respectively 1.591064607,3.038222638,4.399950474,6.612138079,12.757178708,124.801336658,1089.263951800. Thus recurrence does not provide manageable periods at much larger cutoffs.

## 2. Calibrated alternative function with exact finite sieve at selected strip heights

List active primes p_1<p_2<..., with p_1=83, d_1=39, active residue12. If finite active set, original neutral infinitude already follows from multiples of total period; formulas below for each available index. Set q=10^-12 and
 Z_q(z)=sum_{j>=1} q^(j-1) sum_{r in R_{p_j}} K_{d_{p_j},r}(z).
Positive summable weights preserve entire, limit-periodic, Herglotz representation and exactly same real double zeros as Z. This is a deliberately reweighted function, not a claim that original weights give the same nonreal zeros. For a_n^q=Z_q(n), 0<=a_n^q<=1/(1-q). Local background h_n(w)=sum_{m!=n}a_m^q/(n+w-m)^2 satisfies
 1/39²<=b_n=h_n(0)<=pi²/(3(1-q))<4,
 |h_n(w)/b_n-1|<=3|w| for |w|<=1/8.
The lower bound uses a distinct active index m congruent12 mod39 within distance39. Local identity Z_q(n+w)=sinc(pi w)^2(a_n^q+w²h_n(w)) holds as before.

Define S_j(X)=# {1<=n<=X: no hit at first j active primes}, alpha_j=periodic density S_j(X)/X in limit. Define delta_j=200 q^(j/2)=2*10^(2-6j).
If n survives j, a_n^q<=q^j/(1-q), so epsilon_n=sqrt(a_n^q/b_n)<40 q^(j/2). For positive mass Rouche on |w|=2epsilon_n gives exactly two roots there, and Rouche on |w|=1/8 gives exactly two total in that disk. For zero mass they coincide at neutral integer. In both cases their imaginary heights <80 q^(j/2)<delta_j/2.
Conversely, nonreal zero with |y|<=2delta_j<=0.0004 has nearest integer n with |Re z-n|<|y| by previous positive partial fraction argument. Then |w|<sqrt(2)|y| and a_n^q=|w² h_n(w)|<=2 y²*4/(1-sqrt(2)|y|)^2<9y². If n hit by first j primes, a_n^q>=q^(j-1), contradicting 9y²<=9*(400)^2 q^j=1.44e6 q^j<q^(j-1). Hence all such zeros centered at survivors, already counted. All real zeros neutral, hence survivors. Therefore:
 N_q(X,delta_j)=2 S_j(X)
exactly for every positive integer X and each j. Moreover horizontal bands delta_j/2<=|y|<=2delta_j contain no zeros anywhere. This is an exact calibrated shrinking-strip theorem for the arithmetic sieve, at any X, not asymptotic.

Jessen J_q(y) for Z_q is even convex as before. Zero-free bands imply differentiability and affine behavior there (Jessen-Tornehave). At delta_j the fixed-strip count above and symmetry give
 J_q'(delta_j)=2*pi*alpha_j.
For j>=2 limiting upper-half-plane zero measure between delta_j and delta_(j-1) equals alpha_(j-1)-alpha_j, exactly the finite periodic density of indices whose first eligible prime is p_j. The limiting slopes tend to 2*pi*alpha, not necessarily the density of actual integer zeros. Thus the Jessen curve has explicit rational multiples of 2*pi as slopes on calibrated bands. If finite active list, below final band exact neutrality has positive periodic density. Reweighting does not make the limiting tail easier: very large eligible primes carry correspondingly much smaller weights, and arithmetic exact-zero separation shrinks accordingly.

Exact first four alpha_j via NumPy boolean sieve with integer counts:
j,p,period,survivors,alpha_j,delta_j,slope (numerical)
1,83,39,35,35/39,2e-4,5.638756044904757
2,149,1092,956,239/273,2e-10,5.500664060131579
3,197,25116,21498,3583/4186,2e-16,5.378082406981476
4,307,4093908,3418182,569697/682318,2e-22,5.246104924601562.
These are exact slope identities for full calibrated function given the verified first active residues, not numerical root computations.

## 3. Exact finite-window Jessen derivative rounding with uniform boundary error

Applies to original Z or any above positive summable reweighting (and finite nonzero truncations). Let u(x,y)=log|Z(x+iy)| and
 U_X(y)=integral_(1/2)^(X+1/2) u(x,y) dx
for positive integer X. This is finite, even, continuous in y; log singularities integrable. On vertical sides x half-integer, |y|<=1/4, there are no zeros: dist(x,Z)=1/2>|y|, and at y=0 noninteger real value positive. Put H'(z)=sum_m a_m/(z-m)^2. At these sides write D=sum_m a_m/(x-m)^2>0. Since |x-m|>=1/2 and |y|/|x-m|<=1/2,
 Re H'(z)>= (12/25)D,
 |H''(z)|<=2 sum_m a_m/|x-m|^3<=4D.
Also Re cot(pi z)=0 at half-integer x. Thus |u_x|=|Re(2*pi*cot(pi z)+H''/H')|<=25/3. For side difference E_X(y)=u_x(X+1/2,y)-u_x(1/2,y), |E_X|<=50/3 uniformly in X and weights.

Distributional identity Delta log|Z|=2*pi sum_z m_z delta_z, integrated over horizontal interval, gives
 U_X''(y)=2*pi sum_{1/2<Re z<X+1/2} m_z delta_(Im z) - E_X(y)
on |y|<1/4. Let S(X) count exact neutral indices in 1..X. Real roots each double, so evenness implies U_X'(0+)=2*pi S(X). Integrating for 0<y<=1/8 not at a zero height gives
 U_X'(y)/(2*pi)=S(X)+sum_{0<Im z<y,1/2<Re z<X+1/2}m_z + error,
 |error|<=25*y/(3*pi)<1/2.
By conjugation the integer on RHS is half the full symmetric strip zero count. Hence exact rounding:
 N(X,y)/2 = nearest integer to U_X'(y)/(2*pi).
Can use one-sided derivative at zero heights with matching open/closed convention; avoid boundary heights here. The error is uniform in X, rather than the O(X) or unquantified error one might get from applying mean Jessen theorem directly. Integrated version, valid also at a zero height:
 [U_X(y)-U_X(0)]/(2*pi*y)=S(X)+sum_{0<h<y}(1-h/y)m_z+error,
 |error|<=25*y/(6*pi).
At y below arithmetic separation 1/(2 max_{n<=X}|F_n|) and <=1/400, no nonreal zeros, giving an exact rounding formula for S(X) using either expression. This is an extraction formula, not an estimate of its size or efficient numerical algorithm at exponentially tiny y.

Actual numerical derivative tests for first prime approximation Z_83: quadrature each cell n+[-1/2,1/2] using analytic log derivative, SciPy quad epsabs=epsrel=1e-10. No nonreal roots at y<=1/8: if centered on hit, a_n=1/83² and necessary a_n<=2 y²*pi²/(3*83²)/(1-sqrt(2)*y)^2<1/83²; if nonhit, h_n has positive real part in |w|<sqrt(2)/8, so no nonzero local root. For N=10,20,39,100 and y=.05 normalized derivative values respectively 9.990421889943,17.996677406916,35.000000000000,89.969059600483; exact counts 10,18,35,90. At y=.125 values 9.976107554426,17.991702328533,35.000000000000,89.923986428135. Every value rounds correctly; quadrature errors are numerical estimates only. Full period39 has exactly cancelling side derivative by periodicity. The rounding theorem itself is rigorous and independent of these numerical tests.

## 4. Remaining obstruction

New exact and shrinking-strip theorems do not imply lower count at exp(-C X²). For calibrated weights they turn every finite-prime survivor count into a zero count, with no information proving the number of global survivors grows. For original weights, logarithmically shrinking-strip lower bound allows pairs caused by moving large eligible primes. The finite-window formula removes boundary error and identifies precisely which derivative would need a lower estimate at the arithmetic scale; it does not control that derivative. No new neutral index, positive limiting survival mass, or root-number sign conclusion.
