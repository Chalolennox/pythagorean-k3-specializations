# Literature matches and continuation of the geometric circle zeta transform

12 December 2026. Companion to elliptic_circle_zeta_transform.md. Derived with ChatGPT (GPT-6.2); independent human review pending.

## 1. Direct analytic match

O. Knill and J. Lesieutre, "Analytic continuation of Dirichlet series with almost periodic coefficients", https://abel.math.harvard.edu/~knill/kam/papers/denjoy/index.html (preprint dated 9 Nov 2008), Proposition 2 and Theorem 9. Their almost periodic Taylor and Dirichlet series have exactly the geometric form in the companion note. Their Theorem 9 gives entire continuation for real analytic periodic zero-mean observables at Diophantine rotation numbers. Apply separately to real and imaginary parts for complex observables. Our explicit Fourier nonvanishing and the elementary Abel limit prove the Taylor natural boundary without requiring a Diophantine estimate.

## 2. Unconditional continuation of the geometric Dirichlet series (Proved using published theorems)

Let omega be the primitive real period, u_P a real logarithm of P, alpha=u_P/omega, and T=(0,0) as in the companion note. The logarithm omega/2 corresponds to T. The fixed-point special case of the David–Hirata-Kohno lower bound on nonzero linear forms in elliptic logarithms gives constants C,A>0 such that

    |k u_P - 2m(omega/2)| >= C (1+|k|+|m|)^(-A)

for integers k,m with k nonzero. Both logarithms are fixed and correspond to rational algebraic points (including the nonzero torsion point T); the heights of the two logarithms and the field degree are fixed, so the bound is linear in the logarithmic height of the coefficients. See S. David and N. Hirata-Kohno, Linear forms in elliptic logarithms, J. Reine Angew. Math. 628 (2009), 37–89, https://doi.org/10.1515/CRELLE.2009.018; also the explicit statement quoted as Theorem 4.3 in Jit Wu Yap, Uniform Bounds on S-Integral Preperiodic Points for Power and Lattes Maps (preprint, 2023). Nonvanishing follows from P of infinite order. Taking m nearest k alpha proves ||k alpha|| >= C' |k|^(-A), i.e. the Diophantine hypothesis needed by Knill–Lesieutre. This is not a GRH assumption.

For beta=0,1/2, let F_beta(w)=F(w+beta) and c_0=int_0^1 F(w)dw. Both observables are analytic periodic with the same mean. Theorem 9 applied to F_beta-c_0 therefore gives

    Z_beta(s) = c_0 zeta(s) + E_beta(s),

where E_beta is entire. In particular Z_beta extends meromorphically to all C with at most a simple pole at s=1 and residue c_0 (no claim here that c_0 is nonzero). The same bound on ||k alpha|| and exponential Fourier decay show directly that the partial sums of F_beta(n alpha)-c_0 are uniformly bounded: sum each geometric progression and use sum_{k!=0}|c_k|/|1-exp(2 pi i k alpha)|<infinity. Thus the centered Dirichlet series converges already for Re(s)>0 by summation by parts. The ordinary generating function still has its natural boundary; the two statements are compatible.

## 3. Matches for the arithmetic weights and their limitations

* G. R. Grant and E. Manduchi, Root numbers and algebraic points on elliptic surfaces with elliptic base, Duke Math. J. 93 (1998), 479–486 (pagination as listed on both authors' sites https://greggrant.org/research.html and https://manduchi.org/mathPapers.html). Direct geometric match: base change our family by t=1-x on J. Only bibliographic details verified in this search; full theorem not available, so applicability to our curve is open, not asserted.
* H. Helfgott, Root numbers and the parity problem, https://arxiv.org/abs/math/0305435. Conditional average-root-number results over rational parameter pairs and unconditional cases for low-degree forms. Our thin orbit does not inherit those averages. An average on the ambient rational parameter line cannot be transferred to this orbit without a separate estimate.
* J. H. Silverman and N. Stephens, The sign of an elliptic divisibility sequence, https://arxiv.org/abs/math/0402415. The signs of EDS are given by an irrational-rotation floor formula (with convention-dependent periodic factors), closely related to our alpha. This is not the sign of the fiber L-function.
* S. Bhakta, D. Loughran, S. L. Rydin Myerson and M. Nakahara, The elliptic sieve and Brauer groups, Proc. London Math. Soc. 126 (2023), 1884–1922, https://doi.org/10.1112/plms.12520, especially Lemma 3.16 and Theorem 1.2. They combine elliptic orbit sign laws, exponential sums over prime indices in progressions, and a Selberg sieve; the latter counts rationally soluble fibers of conic bundles with specified non-split fibers. This is especially pertinent to our norm and prime-index investigations. The theorem does not by itself control global root-number parity or transfer to the selected sextic without checking its hypotheses. See also https://arxiv.org/abs/2109.03746.
* I. E. Shparlinski and K. E. Stange, Character sums with division polynomials, Canad. Math. Bull. 55 (2012), 850–857, https://doi.org/10.4153/CMB-2011-126-x. Finite-field quadratic character sums give cancellation for suitable large-order points; do not directly bound a product of local signs across all primes.
* Davenport's uniform Möbius exponential sum bound and Sarnak disjointness for rotations provide structural analogues: sum_{n<=N} mu(n) exp(2 pi i n theta)=o(N), uniformly in theta. Our W_n is not known to be a multiplicative function of n and cannot be substituted for mu(n); Liouville of orbit values is not Liouville of n.

## 4. A weaker arithmetic spectral target (Proved implication; existence Open)

Write e(x)=exp(2 pi i x), S_k(N)=sum_{1<=n<=N} W_n e(kn alpha) and A_+(N)=#{n<=N:W_n=+1}. For k!=0,

    S_k(N) = 2 sum_{n<=N,W_n=+1} e(kn alpha) - sum_{n<=N} e(kn alpha).

Hence |S_k(N)| <= 2 A_+(N)+2/|1-e(k alpha)|. Replacing W by -W gives the same inequality with A_-(N). Thus any positive limsup of |S_k(N)|/N at a single fixed k!=0 proves both signs have positive upper density, and any unbounded |S_k(N)| suffices for infinitely many of both signs. No cancellation theorem at k=0 is required for this implication. In Abel form, H_k(r)+r e(k alpha)/(1-r e(k alpha))=2 sum_{W_n=+1} r^n e(kn alpha); absolute value is bounded by 2 sum_{W_n=+1} r^n. Consequently a positive limsup of (1-r)|H_k(r)| implies positive upper density of both signs, by the bound on Cesaro averages and Abel summation. Note that a natural boundary of a joint geometric transform is not this assertion. H_k(z)=H_0(e(k alpha)z) is only a rotated copy of the original arithmetic series, not an independent L-function.

The actionable spectral question is whether a nonzero fixed mode is unbounded (or has a nonzero normalized limsup). If W_n is eventually constant all nonzero fixed modes are bounded, so exhibiting one such mode would solve Problem H. This is a sufficient test, not necessary: pseudorandom or other nonperiodic signs can have vanishing normalized Fourier–Bohr coefficients. None of the cited works establishes the needed arithmetic spectral statement for this orbit.

No new numerical computations or CI checks are claimed in this literature follow-up. Paper revision remains unchanged.


## 5. Sign-change spectrum: exact energy and the fixed-frequency obstruction (Proved)

For a real angle theta put S_N(theta)=sum_{n=1}^N W_n exp(2 pi i n theta) and D_N(theta)=(1-exp(2 pi i theta))S_N(theta). Telescoping gives

    D_N(theta)=W_1 e(theta) - W_N e((N+1)theta)
               + sum_{n=2}^N (W_n-W_{n-1}) e(n theta).

Let C_N=count{2<=n<=N: W_n!=W_{n-1}}. The polynomial coefficients have distinct exponents, so Parseval gives the exact identity

    integral_0^1 |D_N(theta)|^2 dtheta = 2+4 C_N.

Because alpha is irrational, Weyl equidistribution for the sequence k alpha gives for each fixed N

    lim_{K->infty} (1/K) sum_{k=1}^K |(1-lambda_k)S_k(N)|^2 = 2+4 C_N.

In fact the supremum over k>=1 equals the maximum over all theta by density and continuity. Therefore

    sup_{N>=1,k>=1}|(1-lambda_k)S_k(N)| = infinity
        iff W_n changes sign infinitely often.

Proof of the forward direction: if C_N is bounded, the triangle inequality in the telescoping identity bounds the supremum by 2+2 sup_N C_N. For the reverse direction the mean-square identity bounds the supremum from below by sqrt(2+4 C_N). This is equivalent to infinitely many occurrences of each sign, not a proof of that arithmetic statement.

Crucial limitation: the order of limits cannot be switched. As an explicit counterexample to inferring an unbounded fixed irrational mode from growing spectral energy, take W_n=(-1)^n. Then C_N=N-1, the energy is 4N-2, but for every fixed nonzero k

    |S_k(N)| <= 2/|1+lambda_k| < infinity,

since irrationality excludes lambda_k=-1. The growing peaks are near theta=1/2 and require varying k. The same phenomenon holds for every periodic W by finite Fourier decomposition, since k alpha is not rational for k!=0.

Accordingly the fixed-mode criterion in section 4 is sufficient but stronger than merely infinitely many positive signs, even for sequences having both signs with density 1/2. It is not a necessary target for Problem H. A useful enlargement is the family of frequencies k alpha+j/m, including k=0 and j/m nonintegral. These detect periodic biases; the same geometric-series argument establishes infinitely many of both signs if a single such nonintegral frequency gives an unbounded sum. No arithmetic bias at a specified frequency is proved by this observation.

The remaining obstacle is to find an independent arithmetic lower bound on one mode, or on the uniform normalized spectrum above. The energy identity alone simply measures the unknown sign changes and cannot create them. No new computational or CI checks are claimed for this elementary argument. No human independent review.


## 6. Period-six extremal harmonic and its exact Dirichlet defect (Proved identities; arithmetic bound Open)

F.24 and F.40 of the canonical paper give W_n=epsilon_n a_n, a_n=delta_n kappa_n, for n>=2 on the nP branch. The corrected bit a_n includes even-valuation contributions; dropping kappa_n is not permitted. For n mod 6=0,1,...,5, epsilon=(+,+,-,-,-,+). Put c(n)=cos(pi n/3). An exact six-class calculation gives

    epsilon_n = (4/3)c(n) - (1/3)(-1)^n = sign(c(n)),
    |c(n)| = (1+1_{3|n})/2.

The discrete Fourier coefficients of epsilon at j=0,...,5, with the normalization 1/6 and negative exponent, are (0,2/3,0,-1/3,0,2/3). There is no zero of c(n) on integral n. Consequently the first real harmonic alone tests the entire eventual sign obstruction:

    D(N) := sum_{2<=n<=N} [a_n c(n)+|c(n)|]
          = sum_{2<=n<=N,W_n=+1}(1+1_{3|n}).

If A_+(N)=#{2<=n<=N:W_n=+1}, then A_+(N)<=D(N)<=2A_+(N). Problem H is exactly D(N)->infinity. In particular, it suffices to establish an unbounded one-sided deficit from the minimum allowed Fourier value, not absolute cancellation:

    sum_{2<=n<=N} a_n c(n) >= -sum_{2<=n<=N}|c(n)| + L(N)

on an unbounded subsequence, for any L(N)->infinity. The deterministic baseline is (N-1+floor(N/3))/2 = (2/3)N+O(1). If H fails then the harmonic sum equals -(2/3)N+O(1); any limsup of its normalized value strictly above -2/3 gives positive upper density of positive signs. No lower bound on the defect is supplied by the period-six law alone. The sequence a_n=-epsilon_n is consistent with that law and saturates the minimum.

Analytic formulation: define the single cosine-twisted corrected arithmetic Dirichlet series C(s)=sum_{n>=2} a_n c(n)n^(-s), initially Re(s)>1. Then

    D(s) = C(s) + (1/2)(1+3^(-s)) zeta(s) - 1/2
         = sum_{n>=2,W_n=+1}(1+1_{3|n}) n^(-s).

This is a nonnegative-coefficient Dirichlet series. If H fails, D(s) is a Dirichlet polynomial and C(s) has meromorphic continuation with its only pole a simple pole at s=1 of residue -2/3. Therefore either a different residue, or any other nonremovable singularity of C(s) reached by continuation, is sufficient to prove H. In particular analytic continuation of C(s) holomorphically through s=1 would prove H (indeed along real s>1, (s-1)D(s)->2/3). Conversely if H holds, the abscissa of ordinary and absolute convergence of D(s) is real sigma_c in [0,1], because infinitely many coefficients are at least 1, and at most 2. By Landau's nonnegative Dirichlet-series theorem, D(s) is singular at sigma_c. Thus H is equivalent to existence of a nonremovable real singularity of the *defect* at some point of [0,1] (in the continuation from its initial domain along the real axis). For clarity, the elementary proof of Landau's assertion: if the series were holomorphic in a disk about sigma_c, choose a real b>sigma_c sufficiently close that the Taylor series about b converges at b-h<sigma_c with h>0. Its Taylor expansion evaluated to the left has nonnegative terms sum_{j>=0} h^j/j! sum_n d_n (log n)^j n^(-b); monotone interchange yields sum_n d_n n^(-(b-h)) finite, a contradiction. This uses the union of the right half-plane and a disk at the real boundary point to obtain the required Taylor radius.

An analogous ordinary generating identity for |z|<1 is

    sum_{n>=2} a_n c(n) z^n + (z+z^2+2z^3)/(2(1-z^3)) - z/2
      = sum_{n>=2,W_n=+1}(1+1_{3|n}) z^n.

If H holds the right-hand series has radius 1 and is unbounded as z increases to 1 by monotone convergence; if H fails it is polynomial. This makes the necessary subtraction of the deterministic harmonic explicit.

Exact finite consistency test on the already completely factored nP rows n=2..9 in F.31: W=(-,-,-,-,+,+,-,+), positive indices 6,7,9. The harmonic sum is -1/2, baseline 11/2 and defect 5 = 2+1+2. Recomputed with integer doubled cosines, no new factorizations. This is not asymptotic evidence of a spectral gap.

Relation to earlier work: F.40 already reduces H to unbounded counts by residue class, and F.51(d) considers cancellation of the corrected bit at all rational modes. This section extracts a single extremal cosine mode and an exact nonnegative analytic defect. It is a reformulation, not an independent arithmetic estimate. The known geometric continuation theorem does not apply to C(s). No new full CI or independent human review.


## 7. Standard continuation techniques, a moving cutoff and an Abel transfer bound (Proved; tail Open)

12 December 2026. The finite-prime correlations note on main (notes/problem_h_finite_prime_correlations.md) gives CRT means and signed flip identities. The following is the corresponding uniform Dirichlet-series transfer, specific to the nP branch.

Write b(n)=|cos(pi n/3)|=(1+1_{3|n})/2 and W_B(n)=product_{5<=p<=B}(1-2 X_p(n)), using the exact qualifying indicator from F.56 and F.28; include repeated sextic roots, since the sign uses distinct primes, not squarefreeness. For n>=2, W_n=lim_B W_B(n), pointwise, with eventual equality at each fixed n. Define C_B(s)=sum_{n>=2} b(n) W_B(n) n^(-s). The target C(s) of section 6 is exactly sum b(n) W_n n^(-s), because a_n cos(pi n/3)=W_n b(n).

### 7.1 Finite cutoffs (Hurwitz zeta)

Let L_B=lcm(3, ord(P mod p): 5<=p<=B with X_p not identically zero). All primes p>=5 are good for J. The sequence v_B(n)=b(n)W_B(n) is periodic of period L_B, with |v_B|<=1. Its mean m_B=(1/L_B)sum_{r=1}^{L_B} v_B(r) is a rational CRT quantity. For Re(s)>1,

    C_B(s)= L_B^(-s) sum_{r=1}^{L_B} v_B(r) zeta(s,r/L_B) - v_B(1).

The classical Hurwitz zeta continuation (NIST DLMF section 25.11, https://dlmf.nist.gov/25.11) gives meromorphic continuation with at most a simple pole at 1, residue m_B. This handles each cutoff exactly. It does not justify interchange of cutoff limit and continuation.

### 7.2 Uniform real-axis approximation for moving cutoffs

For 0<h<=1 and a period-L sequence v of modulus <=1 with mean m, put R(x)=sum_{n<=x}(v(n)-m). Complete periods cancel, so |R(x)|<=2L. Then

    |sum_{n>=1}(v(n)-m)n^(-1-h)| <= 2 sum_{n<=L} 1/n + 2L*(L^(-1-h)) <= 4+2 log L.

Indeed the first period is bounded absolutely and the tail is bounded by summation by parts, since R(L)=0. Omitting n=1 contributes at most 1 to C_B(s)-m_B zeta(s). Thus uniformly in B,

    h C_B(1+h) = m_B + O(h log(2 L_B)).

Here h zeta(1+h)=1+O(h), and |m_B|<=1. By Hasse, ord(P mod p)<=#J(F_p)<=p+1+2 sqrt(p). For p<=B all these orders are at most M=floor(B+1+2 sqrt(B)). Hence L_B divides lcm(1,...,max(3,M)), whose logarithm is Chebyshev's psi(max(3,M))=O(B) by the classical Chebyshev estimate. In particular

    h C_B(1+h) = m_B + O(h B)

with an absolute implied constant for B>=5. Taking B(h)=h^(-gamma), 0<gamma<1, yields an o(1) error without needing a uniform complex analytic continuation of C_B.

### 7.3 Signed tail criterion

Define F_B(n)=1 when the number of qualifying primes p>B is odd, zero otherwise (a finite number at each fixed n). Then W_n=W_B(n)(1-2F_B(n)). Set

    T_B(h)=h sum_{n>=2} (1+1_{3|n}) W_B(n) F_B(n) n^(-1-h).

Absolute convergence for h>0 gives the exact transfer

    h C(1+h) = m_B - T_B(h) + O(h B).

This is also valid with a moving cutoff. Consequently, it suffices to find a sequence h_j down to zero with h_j B_j->0 and liminf_j (m_{B_j}-T_{B_j}(h_j)) > -2/3. If H fails then h C(1+h)->-2/3, by section 6. No holomorphic continuation, RH or GRH is needed for this sufficient criterion. A uniform bound for the *signed* tail below m_B+2/3 by a fixed positive margin suffices; absolute tail vanishing is stronger than necessary. The criterion gives positive upper density of positive signs: use h times the Dirichlet defect and summation by parts to compare with limsup D(N)/N. It remains an open arithmetic inequality, not an assertion that tails are negligible. A union bound by all individual prime events is not justified over unbounded cutoffs without uniform estimates.

### 7.4 Exact small-cutoff baseline (Certified finite calculation)

Using a direct finite-field walk from O adding P at every step for every prime 5<=p<=100 (including 23), evaluate f(t)=t^6-30t^4-24t^2-1 and g(t)=2t(1-t^2) at all nonidentity points of the orbit; test nonzero quadratic residuosity by enumerating squares. The only active prime is 83, with period 39 and qualifying residues 12,16,23,27 mod 39. The point at O is nonqualifying. This agrees with the period and count reported in the finite-prime correlations note. The sum of W_100 over one period is 31. Of the four qualifying indices, two are divisible by 3, so the weighted sum of v_100 is 26-2*(1+1/2+1/2+1)=20. Thus

    L_100=39, m_100=20/39,
    m_100+2/3=46/39.

If H fails, necessarily T_100(h)->46/39. To refute this it would be enough to bound liminf T_100(h)<46/39; e.g. an unweighted logarithmic tail-odd density with liminf less than 23/39 suffices, using |(1+1_{3|n})W_100|<=2. An alternative unweighted root-number comparison improves the sufficient tail-odd density threshold to 35/39: the positive truncated indices have density 35/39, and every true positive survives unless flipped. Thus if liminf_{h->0} h sum_{n>=2} F_100(n)/n^(1+h)<35/39 then H holds, by periodic logarithmic density of W_100=+1 and the pointwise indicator inequality. Neither threshold is presently established. The positive truncated density must not be confused with the full sign density.

The modular computation was carried out independently in JavaScript with integer operations on p<=100; no factorization or large-prime tail calculation. Reproducibility algorithm: start Q=O,n=0; repeatedly add P by affine chord/tangent law with modular inverse (handle Q=O and Q=-P separately), increment n, test f and g for Q!=O, stop at the next O. Compute period means directly over 1..39. No full CI or independent human review.

### 7.5 Other standard methods and limits

Partial summation: if sum_{n<=x} b(n)W_n=O(x^(1-delta)) for delta>0 then C(s) is holomorphic for Re(s)>1-delta. Even a signed bound O(x/log^(1+eta)x) makes the real-axis series at 1 converge (not necessarily holomorphic across 1), which already suffices. An o(x) estimate gives h C(1+h)->0, also sufficient. These require arithmetic estimates not currently proved. Mellin transforms of the exponential generating sum are equivalent to the same estimates. Selberg–Delange and classical Euler-product continuation cannot be used without a multiplicative structure in the index n; W_n is a product over primes dividing an elliptic-orbit value, not over primes dividing n. Helfgott's ambient parameter averages (https://arxiv.org/abs/math/0305435) do not transfer automatically to this thin orbit.

The new moving-cutoff estimate removes the analytic approximation issue on the real axis; the signed tail bound in 7.3 remains the precise unclosed step.


## 8. The Landau analogy and an explicit first-apparition obstruction (12 December 2026)

Status: elementary identities and countermodel Proved; actual elliptic arithmetic estimate Open. Derived with ChatGPT, no human review.

### Literature

* K. Kedlaya, Dirichlet characters and L-functions, https://kskedlaya.org/ant/chap-lfunc.html: classical use of nonnegative Dirichlet coefficients in nonvanishing at 1. For a real character chi, zeta(s)L(s,chi) has coefficients (1*chi)(n)>=0, and (1*chi)(m^2)>=1, giving an independent divergent population at s=1/2. Our defect has nonnegative coefficients but no known infinite population of positive coefficients. The proof structure matches, but the independent lower bound is missing.
* Davenport and Erdos, On sequences of positive integers (1936), https://users.renyi.hu/~p_erdos/1936-04.pdf, and Hall and Tenenbaum, On the densities of sets of multiples (1992/1993), https://tenenb.perso.math.cnrs.fr/PPP/dens-som.pdf: logarithmic density of sets of multiples and the distinction between finite approximations and infinite unions. The latter paper's introductory statement was retrieved; no detailed theorem from its PDF is invoked. The zero-class (multiples) result does not extend by fiat to arbitrary nonzero apparition classes.
* Erdos Problems #25 and #486, https://www.erdosproblems.com/25 and https://www.erdosproblems.com/486, concern logarithmic density of sets avoiding one or several arbitrary residue classes per modulus. These are close structural analogues but concern a union/complement, not parity, and no general solution is assumed here.
* J. Desjardins, On the variation of the root number in families of elliptic curves, https://doi.org/10.1112/jlms.12168, studies variation conditional on analytic conjectures and unconditional in particular families. Abstract verified, no result transferring ambient variation to nP claimed.
* Bhakta et al., The elliptic sieve and Brauer groups, https://doi.org/10.1112/plms.12520, remains the closest arithmetic method, but no parity conclusion established. Grant–Manduchi's elliptic-base paper is still not available in full in this search; no claim of direct applicability.

### 8.1 Abstract countermodel (Proved)

Even all of the following taken together do not justify transferring a positive finite-prime residue to the infinite parity:
- symmetric qualifying residues, with at most two residues per modulus;
- absence of gaps 1, 2, 3 within any individual event, and for every fixed L only finitely many event sets have a gap <=L (as in the geometric gap results on main);
- mutually coprime periods, so every finite set of events is exactly independent by CRT;
- arbitrarily small total sum of the event densities;
- only finitely many events at each positive integer.

Here is an explicit construction. Fix any eta>0 and choose an integer K>=3 with 2^(1-K)<eta. At stage j=2,3,... choose a distinct prime m_j in (2^(j+K),2^(j+K+1)) (Bertrand's postulate); these periods exceed 4j, are coprime to 3, and have disjoint intervals. If the parity from the earlier events is +1 at j, activate the event R_j={j,-j} mod m_j, otherwise omit it. Every later event has both least positive representatives larger than j, so cannot change the parity at j. By induction the pointwise full product is exactly -1 at all j>=2. The construction is locally finite on the positive integers. For every fixed gap L, only finitely many event sets can have an intra-event gap <=L: the smallest positive gap between two distinct occurrences in R_j is 2j (m_j>4j). Each event has density 2/m_j, and sum over active j of 2/m_j < eta.

Yet all finite products have ordinary mean product_j(1-4/m_j) >= 1-4 sum_j 1/m_j > 1-2 eta. This uses exact CRT independence and the elementary product inequality for factors in [0,1]. Since 3 is coprime to every modulus, the weighted mean with b(n)=(1+1_{3|n})/2 is (2/3) times that product. By the Hurwitz-zeta identity of section 7, every finite approximation has residue arbitrarily close to +2/3 (choose eta small), whereas the pointwise infinite product has residue -2/3 and the defect is identically zero for n>=2. Convergence on Re(s)>1 follows by dominated convergence in n. Thus even locally uniform convergence on that open half-plane does not justify passage of residues at its boundary.

The countermodel can be modified to preserve any prescribed finite prefix of signs, or to have a prescribed target sign at every j>=2 (activate iff the old sign differs from the target). One can also start from the actual fixed finite-prime product and choose the new periods coprime to its period. The construction is abstract, not a counterexample to Problem H: the m_j and R_j are artificial, not claimed to arise from reduction of J. It shows that symmetry, bounded cardinality, gap exclusions, exact finite independence, and even summability of local densities do not by themselves close the analytic argument. The obstruction is the concentration of first occurrences at small j relative to m_j.

Even a crude height constraint on the artificial labels p_j=m_j would not exclude this example: at index n a stage j<n can contribute only if m_j-j<=n (hence m_j<=2n), so j=O(log n). With log m_j=O(j+K), the log of the product of labels at n is O_K(n+(log n)^2), compatible with the upper bound O(n^2) for the log of an actual elliptic orbit sextic. This is a comparison of size constraints only, not an elliptic realization.

### 8.2 Exact first-occurrence / repeat decomposition (Proved)

Use the actual qualifying sets R_p, with representatives 1<=r<=m_p (the identity class 0 is nonqualifying), and define q_p=|R_p|/m_p. For h>0 the Abel mass of one residue progression is

    h sum_{j>=0}(r+j m_p)^(-1-h)
      = h r^(-1-h) + h sum_{j>=1}(r+j m_p)^(-1-h).

The latter is <= h zeta(1+h) m_p^(-1-h), by comparison term by term. Thus for any prime set S, Tonelli (allow infinity) gives

    h sum_{n>=2} n^(-1-h) sum_{p in S} X_p(n)
       <= h sum_{p in S} sum_{r in R_p} r^(-1-h)
          + h zeta(1+h) sum_{p in S} q_p m_p^(-h).

Here dropping n=1 on the left only weakens the bound. First occurrences are separated from periodic repeats, with the latter controlled by local density rather than an assumed exchange of limits. In particular, if a tail has summable q_p, its repeated mass is at most (1+O(h)) sum_{p>B}q_p; no such conclusion about its first-occurrence mass follows. The countermodel proves this failure even with independent periods.

For the actual orbit, if m_p>2N, any qualifying n<=N is the smaller representative of its symmetric pair and is a first occurrence; a second occurrence for that same residue is impossible, and its negative representative is >N. (A prime may still have other symmetric pairs.) Consequently all sufficiently large-order contributions at a given index enter the first-occurrence term. The known fixed-gap theorem of F.57 does not bound this mass across distinct primes.

Using the unweighted cutoff B=100 from section 7.4, the following is a rigorous sufficient condition for H:

    liminf_{h->0} [h sum_{p>100} sum_{r in R_p} r^(-1-h)
                  + h zeta(1+h) sum_{p>100} q_p m_p^(-h)] < 35/39.

Indeed the odd tail indicator is bounded by the number of tail events, so its normalized Abel mass is bounded by the expression; the positive truncated density is 35/39. This unsigned bound is stronger than the signed-tail criterion of section 7.3 and may be infinite or fail even if H holds. It is provided as a concrete test of a possible proof by density estimates, not a conjecture of its truth. In particular the second sum is not assumed finite for h near zero.

### 8.3 Signed prime-increment expansion and domain (Proved)

A more appropriate target retains sign cancellations. For each qualifying prime p set W_{<p}(n)=product_{5<=q<p}(1-2 X_q(n)). The exact finite telescoping at each n gives

    C(s) = C_B(s) - 2 sum_{p>B} sum_{n>=2} b(n) W_{<p}(n) X_p(n) n^(-s).

As a double series this is absolutely and locally uniformly convergent for Re(s)>3: by the canonical height of nP, log |F_n|=O(n^2), so the number of its distinct prime divisors is O(n^2), and the sum of absolute values is majorized by O(sum n^(2-Re(s))). The identity for Re(s)>1 is still valid if the sum is taken as a limit of finite prime blocks after forming each Dirichlet series, by dominated convergence in n. Absolute convergence of the double sum down to 1 is not claimed.

Split each inner series at n=r and n=r+j m_p, j>=1, as above, but retain W_{<p}. This gives a precise decomposition of the continuation problem into signed first-apparition and signed repeat contributions. Each finite prime increment is periodic and Hurwitz-zeta continuable; what is missing is uniform control of the total signed first-apparition series (and the repeat series when the local masses are nonsummable). Height bounds give an initial domain but cannot exclude the abstract first-apparition obstruction. A new arithmetic bound linking the first residues r to p, m_p, and the old signs is necessary. No such bound is proved here, no independent human review or CI run.


## 9. Order-sorted first appearances: exact coefficient cancellation (12 December 2026)

Status: identities and convergence on Re(s)>1 Proved; boundary control Open. Derived with ChatGPT; no human independent review.

### 9.1 Sort by order, not prime size

Use the exact qualifying indicators X_p(n) on the nP branch. Order primes by the pair (m_p,p) lexicographically, where m_p=ord(P mod p). For every fixed bound M there are only finitely many primes with m_p<=M: they divide the product of the nonzero denominator integers of x(jP) for 1<=j<=M (omit j=1 denominator 1). Thus this ordering defines finite initial blocks. Let W_prec(p)(n) denote the product of qualifying signs strictly preceding p in this ordering. At each fixed n only finitely many qualifying primes occur, independently of order.

Define V_M(n)=product_{m_p<=M}(1-2X_p(n)). For n>=2 put V(n)=V_n(n). The first occurrence of a qualifying residue r in 1,...,m_p-1 is at n=r precisely when X_p(n)=1 and m_p>n. These primes form a terminal block among the active primes at n in the new ordering. For any finite order cutoff M, telescoping in that terminal block gives

    sum_{n<m_p<=M} W_prec(p)(n) X_p(n)
      = (V_min(n,M)(n)-V_M(n))/2.

As M tends to infinity this is exactly (V(n)-W_n)/2, of absolute value at most 1. This cancellation is independent of the number of first occurrences at n and holds without assumptions on prime densities.

Consequently the order-regrouped first-appearance series

    A_ord(s)=lim_{M->infty} sum_{m_p<=M} sum_{r in R_p,r>=2}
                b(r) W_prec(p)(r) r^(-s)

exists locally uniformly for Re(s)>1, with

    A_ord(s)=sum_{n>=2} b(n)(V(n)-W_n)/(2 n^s).

The convergence follows from the uniform bound on each grouped coefficient and dominated convergence. This improves the elementary Re(s)>3 domain for absolute convergence of the *individual* prime contributions. It does not assert absolute convergence of the prime-residue double sum for Re(s)>1, nor equality with the previous prime-size-ordered first series: the signed allocation between first and repeated appearances depends on the ordering. The total C(s) is invariant under that allocation.

The complementary repeat contribution telescopes to b(n)(1-V(n))/2. Thus if B_0(s)=sum_{n>=2} b(n)n^(-s)=(1+3^(-s))zeta(s)/2-1/2, then

    C(s)=B_0(s)-2 A_ord(s)-2 R_ord(s),
    R_ord(s)=sum_{n>=2} b(n)(1-V(n))/(2 n^s).

Both regrouped series converge absolutely as index series for Re(s)>1; R_ord has nonnegative coefficients. If H fails, A_ord also has eventually nonnegative coefficients, but Landau's theorem alone gives no contradiction because R_ord can provide the complementary mass.

### 9.2 Reflection-primitive variant

Symmetry R_p=-R_p and the exclusion of y=0 at a qualifying point imply that neither r=0 nor r=m_p/2 is qualifying. For the latter exclusion, the possible x coordinates of 2-torsion are 0,1+i,1-i, so t=1,±i; f(1)=-54, f(±i)=-8, nonzero at p>=5. Define V*(n)=V_{2n}(n). Ordering by m_p gives the stronger reflected-first-occurrence decomposition

    A_*(s)=sum_{n>=2} b(n)(V*(n)-W_n)/(2 n^s)
          =lim_{M->infty} sum_{m_p<=M} sum_{r in R_p,2<=r<m_p/2}
                  b(r)W_prec(p)(r)r^(-s).

Again all grouped coefficients have absolute value <=1 and the limit is locally uniform for Re(s)>1. A prime contributes to V*(n) iff it qualifies at n and the same reduced x-coordinate occurs at some earlier positive j<n (not merely some earlier qualifying point). Proof: x(nP)=x(jP) mod p iff n=±j mod m_p for finite reduced points. If m_p>2n no such j exists; if m_p<2n, the least positive representative of ±n modulo m_p lies in [1,m_p/2) and is <n unless n itself is that least representative, which would imply m_p>2n. The equality case m_p=2n is excluded by 2-torsion. Thus the reflection-primitive signs are precisely the events whose parameter is genuinely new modulo p along the positive orbit, even if a different qualifying root occurred at an earlier index.

An exact arithmetic encoding follows. Let D_j be the positive denominator of x(jP) in lowest terms and L_n=product_{j=1}^{2n-1} D_j. A good prime p divides D_j iff jP reduces to O, equivalently m_p divides j. Hence p divides L_n iff m_p<=2n-1. For qualifying primes m_p=2n is impossible. Thus V*(n) is the qualifying-prime parity of gcd(|F_n|,L_n); multiplicities are irrelevant and no claim of easy factorization is made. The remaining signs are those of qualifying primes not dividing L_n. This relates the analytic split to an exact denominator gcd, without estimating a first occurrence by its local density.

### 9.3 A sharp sufficient inequality and limits

Let V*=V*(n). If H fails then W_n=-1 eventually, hence the coefficients of A_* eventually equal b(n)1_{V*=+1}. In general the pointwise identity

    b(n)1_{W_n=+1} = b(n)1_{V*=+1} - b(n)(V*-W_n)/2

gives the sufficient condition

    limsup_{h->0+} h sum_{n>=2} b(n)1_{V*(n)=+1} n^(-1-h)
                       - h A_*(1+h) > 0,

where the limsup applies to the whole difference. It is stronger than H and proves positive upper density. For example, a strict lower bound on the first mass together with an upper bound on the second smaller than that lower bound would suffice. An unnormalized unbounded positive difference also proves H. The coefficient bound alone supplies neither strict inequality. Under eventual negativity A_* is not forced to vanish, and regularity at 1 is not proved. No unjustified interchange of order limit and s->1 is made.

For a fixed order cutoff M, V_M is periodic with period dividing lcm(1,...,M), so the Abel approximation from section 7 works with O(h M), irrespective of the sizes of primes in this cutoff. This does not approximate V*(n)=V_{2n}(n) uniformly near s=1. It permits the finite-prime cutoff to be replaced by a finite-order cutoff when estimating the low-order baseline.

### 9.4 Finite exact regression

Direct JavaScript finite-field walks at all primes 5<=p<=2000 on J, with the qualifying tests of F.56 (including 23), found 17 active primes. For every n=2,...,500 the two order-sorted telescoping identities were checked against the full sign truncated at p<=2000, sorting the available primes by (m_p,p). Both coefficient sums before multiplication by b(n) had absolute value <=1, and both identities passed. The doubled weighted sums over these indices were 38 for the first-residue series and 21 for the reflection-primitive variant. For this sample the prime-size-ordered first-residue coefficients happened to coincide with the order-sorted ones; no general identity is asserted. The truncated computation is not a proof of an arithmetic boundary bound. No full CI or independent human review.


## 10. The denominator gcd, reduced orders and exact exclusion through order six (12 December 2026)

Status: algebraic reduction Proved; finite modular classification Certified subject to exact computations below; global tail Open. Derived with ChatGPT, no independent human review.

For a qualifying p at index n put m=ord(P mod p) and ell=ord(nP mod p)=m/gcd(m,n). The repeat sign V*(n) of section 9 only uses m<2n. The reduced order ell provides an independent second filter: it is the order of one of the points of the degree-12 discriminant divisor D, not necessarily the order of P. No qualifying point has order 1 or 2 (section 9).

### 10.1 Non-torsion and independence certificate

Write h(x)=f(1-x), with f(t)=t^6-30t^4-24t^2-1. The irreducibility of the 12-point divisor, including the quadratic extension for y, is established in F.57 and the gap-three review. Here is a short independent certificate of non-torsion, used in F.11/F.27. At p=7 the point (5,1) lies on D and on J mod p, f'(1-5)=6 mod 7, and #J(F_7)=12. At p=163 the point (116,68) lies on D and J mod p, f'(1-116)=99 mod 163, and #J(F_163)=166. Both roots are simple and y nonzero, so Hensel gives embeddings of the degree-12 point field K into Q_7 and Q_163. Torsion injects into the good reductions over these unramified p-adic fields (p>=5). Its order would divide gcd(12,166)=2, impossible because D has no 2-torsion. All points Q of D are thus non-torsion by conjugacy. The quadratic conjugation over Q(x(Q)) fixes P and sends Q to -Q; subtracting the conjugate of any relation aP+bQ=O shows b=0, then a=0. The same proof excludes a nontrivial relation modulo torsion.

Let D_j(P) be the positive denominator of x(jP); let den_j(Q) denote the integral denominator ideal of x(jQ) in K. For p away from the finite bad primes of J and the discriminant of the point field, a qualifying reduction nP is the reduction of a Q in D at a suitable prime ideal over p (choose its x and y lifts via Hensel). Therefore that ideal divides both D_m(P) and den_ell(Q), and also den_m(Q), as ell|m. Conversely common divisibility alone does not imply qualification or nP=Q; the congruence and split test must remain. This makes the repeat gcd a subpopulation of common prime divisors of two independent elliptic divisibility sequences over K. The number-field context is Silverman, Generalized Greatest Common Divisors, Divisibility Sequences, and Vojta's Conjecture for Blowups, https://arxiv.org/abs/math/0407415. The function-field gcd results cannot be transferred to our fixed number field. Even an o(m^2) bound on the logarithm of the diagonal gcd would not directly control its parity or its sum over m<=2n. No conditional or purported newly announced Vojta theorem is used.

### 10.2 Exact finite classification for ell<=6

Let x be a variable, f_J=x^3-2x^2+2x and h=f(1-x). Standard division polynomials on this integral Weierstrass model give

    psi2=2y,
    psi3=3x^4-8x^3+12x^2-4,
    q4=psi4/psi2=2x^6-8x^5+20x^4-40x^2+32x-16,
    psi5=16 f_J^2 q4-psi3^3,
    psi6=psi3 psi2 (psi5-q4^2).

For exact orders 3,4,5,6 use respectively psi3,q4,psi5,psi5-q4^2 (the excluded lower orders are already treated). These vanish at the relevant reduced points by the multiplication law, including at primes dividing the index if a point of that order exists. Exact integer resultants with h give absolute values

    ell=3: 2^6 * 19 * 797 * 7351
    ell=4: 2^15 * 7 * 103 * 257 * 96001
    ell=5: 2^18 * 23 * 1303 * 109386611 * 129482728939
    ell=6: 2^18 * 3^6 * 4073 * 5273 * 4573216980961.

All listed factors checked prime by SymPy isprime (all below 2^64). For each p>=5 factor gcd(h, polynomial) modulo p, take all linear roots x, test that f_J(x) and g(1-x)=2(1-x)(1-(1-x)^2) are nonzero squares. Exact output (ell, p, x, character of f_J, character of g):

    3 19 18 - +
    3 797 219 - -
    3 7351 4295 - -
    4 7 4 - -
    4 103 38 - -
    4 257 112 + +
    4 96001 56138 + -
    5 23 6 + -
    5 1303 1145 - +
    5 109386611 3016047 + +
    5 129482728939 118739708957 - -
    6 4073 344 - -
    6 5273 4145 - +
    6 4573216980961 2330679909894 + +

Thus only three candidate pairs survive the split test. To test accessibility in <P>, use a baby-step giant-step search for a multiple M of the order in the integer Hasse interval [p+1-floor(2 sqrt(p)),p+1+floor(2 sqrt(p))]. Verify [M]P=O and remove each prime factor q of M whenever [M/q]P=O. Verify exact order of Q by the corresponding divisor tests and check membership by enumerating the multiples of [m/ell]P when ell|m. Computed output:

    p=257: M=240, m=30=2*3*5; Q=(112,105) order 4; not accessible.
    p=109386611: M=109402750, m=54701375=5^3*43*10177;
      Q=(3016047,39605448) order 5; accessible residues n=10940275,43761100 mod m.
    p=4573216980961: M=4573218518052, m=1143304629513=3*1483*256980137;
      Q=(2330679909894,1709055264717) order 6; not accessible.

For the last case m is odd, and in the first case 4 does not divide m. At the middle case the two listed indices give Q or -Q. The same prime 109386611 occurs in the existing PR #92 diagonal investigation; no claim that this prime is newly discovered is made. The classification here concerns *all* qualifying reduced points of exact order <=6 on the nP branch, not every qualifying point at that exceptional prime.

Therefore, outside that explicitly periodic order-five population, every qualifying prime has ell>=7. In particular every reflected repeat outside it satisfies

    gcd(m_p,n) <= m_p/7 < 2n/7.

The exceptional contribution can be peeled off as a periodic sign with period 54701375, restricting only to the two specified residues (other qualifying roots of this prime are not removed by this assertion). This is exact, not a density approximation. Its ordinary density is 2/54701375.

### 10.3 General small-reduced-order exclusion and remaining limit

For any fixed L the primes for which a point of D reduces to order <=L are finite: outside the finite bad set they divide the norms of denominator ideals of x(jQ) for 1<=j<=L, with Q running through the finite divisor. None of the characteristic-zero multiples is O by 10.1. The height bound h(x(jQ))=O(j^2) bounds the logarithm of the product of these norms by O(L^3), and for an individual p with reduced order ell, log p=O(ell^2). Thus for all sufficiently large qualifying p,

    ell >= c sqrt(log p),
    gcd(m_p,n) <= C m_p/sqrt(log p).

These estimates are unconditional; the finite excluded primes can be absorbed in a constant if needed. They remove a large-gcd regime but leave reduced orders tending to infinity, including gcd(m_p,n)=1, and do not bound the signed first-appearance contribution. Neither the above gcd inequalities nor the order-six classification proves the residue gap at 1. A uniform signed estimate in the remaining regime is still required. Finite computations above were run locally using exact Python integer operations and SymPy resultant, modular polynomial gcd, factorint and isprime; Hasse-interval search and scalar multiplications implemented directly. No full CI run or human review.


## 11. Coprime-order relation lattices and a quantitative repeat bound (12 December 2026)

Status: elementary height/lattice estimates Proved; numerical regression Observed; boundary cancellation Open. Derived with ChatGPT; no human review. The canonical paper's F.27 already notes independence of the algebraic divisor points from P; section 10 gives a certificate. PR #92's geometric Sidon and multiplication-square results were consulted: the restriction below concerns short linear relations with P, not pair sums in the divisor. The underlying lower bound on the order via two independent marked points is not claimed as a new general theorem.

### 11.1 Local relation lattice and rational resonance exclusion

Discard a fixed finite set of primes at which the divisor has bad reduction or its point field ramifies. For each qualifying occurrence choose a point Q of the discriminant divisor D and a prime of its number field above p where Q reduces to nP. Let m=ord(P mod p). The lattice

    Lambda_(m,n) = {(a,b) in Z^2 : a+bn=0 mod m}

has basis (m,0),(-n,1), determinant m. Every nonzero (a,b) in this lattice yields aP+bQ reducing to O. By the characteristic-zero independence proved in 10.1 this point is not O (nor torsion). The denominator ideal of its x-coordinate is divisible by the chosen prime above p. The canonical-height quadratic form on the fixed rank-two subgroup, together with h(x(R))=2 hat h(R)+O(1), gives uniformly over the finite set D

    log p <= C (a^2+b^2)

for nonzero relation vectors, absorbing the fixed additive height constant. Here C is a fixed positive curve/divisor constant; no effective numerical value is asserted. In particular the Euclidean shortest squared length lambda_1^2 is >= c log p. The elementary two-dimensional Hermite bound lambda_1^2 <= (2/sqrt(3))m (or the weaker Minkowski bound) yields m >= c' log p. Unlike the separate one-point height bounds in 10.3, this bound is linear in log p.

For any integers k,j with k>=1, choose a=jm-kn and b=k. Then

    (kn-jm)^2+k^2 >= c log p.

For fixed k this excludes qualifying residues near the rational fraction j/k of the period:

    |n/m-j/k| >= sqrt(max(0,c log p-k^2))/(k m).

This is a simultaneous restriction for every denominator k, including growing k below sqrt(c log p). It is not a fixed-width forbidden arc as m grows; the width can shrink to zero. It concerns residues modulo m (take 0<n<m for representatives).

If gcd(m,n)=1, both marked reductions generate the same cyclic group. The lattice after exchanging a and b is Lambda_(m,n^{-1}), so the shortest relation length is unchanged by inversion of the residue. For a primitive integer relation (a,b), gcd(a,m)=gcd(b,m)=1: a prime dividing m and either coefficient divides both, contradicting primitivity. For a nonprimitive shortest vector (a,b)=g(a0,b0) with gcd(a0,b0)=1, the order of a0P+b0Q modulo p is exactly g, since a smaller positive order would give a shorter lattice vector. Thus g divides m. The distinction matters: one cannot assume a shortest vector is primitive in Z^2. None of these restrictions by itself implies a parity bias.

### 11.2 Counting small-order accessible primes via short relations

For each qualifying prime with M<=m<2M, choose a shortest nonzero relation. Both coordinates have absolute value O(sqrt(M)); there are O(M) possible integer vectors. For each vector and each of the fixed twelve Q, the denominator of aP+bQ has logarithmic norm O(M). Taking the product of the corresponding nonzero denominator ideals, or their positive absolute norms, gives total logarithm O(M^2). Every prime in the dyadic order stratum divides one of these norms; counting each rational prime once gives

    sum_{p qualifying somewhere, M<=m_p<2M} log p << M^2.

This bound is valid even without gcd(m,n)=1; it uses existence of one accessible point. Finite exceptional primes can be absorbed in constants. It is a rank-two improvement over the O(M^3) logarithmic product bound using only the denominators of jP for j<=2M. It is not a new estimate of the unrestricted number of qualifying primes by size. In particular for X>=3,

    #{p>=X qualifying somewhere: M<=m_p<2M} << M^2/log X.

The stratum is empty when log X exceeds C' M, by 11.1.

For the reflected-repeat population at n<=N one has m_p<2n<=2N, and there are at most 12 qualifying residues per m_p. The number of occurrences of one prime at indices 2<=n<=N is at most 12(N/m_p+1)<=36 N/m_p when m_p<=2N. Dyadically summing the preceding count yields, for any 1<=U<=2N,

    sum_{2<=n<=N} sum_{p>=X, m_p<=U, m_p<2n} X_p(n)
       << N U/log X.

There are no such occurrences when log X>C'' U. In particular, for all repeat events U=2N,

    total repeated events from p>=X << N^2/log X.

Any signed repeat increment restricted to these primes is bounded in absolute value by this estimate (b(n)<=1). This is a partial, unsigned tail bound, not a bound on the full parity sum. For X=exp(N^beta) with beta<1 it is weaker than a linear saving; at beta=1 it reaches O(N), with no small explicit constant; beta>1 gives emptiness from the separate height restriction for large N. Equivalently all sufficiently large qualifying primes p>exp(C''' n) must be genuinely new reflected appearances at index n. This narrows the repeat population but does not control the dominant first-appearance primes, which can have order much larger than n.

For the smaller order region U=o(log X), emptiness already follows from 11.1; the counting bound alone cannot produce a nontrivial asymptotic saving across the whole transition U comparable with log X. To improve the O(M^2) logarithmic product bound one would need information about how the denominator prime factors are allocated among distinct short vectors, not just upper bounds on their heights. Counting the same relations again with their inverses is not an independent restriction.

### 11.3 Exact finite-field regression

Direct JavaScript integer modular arithmetic over all primes 5<=p<=10000, walking the orbit of P and evaluating f(t), g(t), found 74 active primes and 85 qualifying reflection representatives 0<2n<m. Of these, 52 satisfied gcd(m,n)=1. For each of the 52, the shortest lattice vector was computed exactly by scanning positive b with b^2<=the current best squared length (initial best m^2), choosing the centered residue a=-bn mod m, and including (m,0). All passed the Hermite bound. The minimum of lambda_1^2/log p in this finite sample was approximately 0.598619 (p=4241, m=1029, n=2, vector (-2,1), squared length 5). The largest lambda_1^2/m was approximately 1.011084 (p=9749, m=1624, n=83, vector (11,39), squared length 1642). No asymptotic constant inferred. The two Hensel points in section 10.1 were also checked directly: both curve equations and sextic vanish modulo their primes, with derivatives 6 and 99 respectively. No full CI or human review.

### 11.4 Remaining barrier

The lattice gives a concrete arithmetic restriction on the coprime and noncoprime repeat regions. It does not exclude eventual negativity: the first-appearance mass for m_p>2n is still uncontrolled. A strict residue gap in section 6 would need an independent signed estimate, or a bound on the first-appearance mass relative to the positive low-order product. The linear borderline in 11.2 makes explicit why the height argument alone cannot supply that estimate. No analytic continuation at s=1 is claimed.


## 12. Higher-rank savings and a conditional closure of the exponential-prime repeat tail (12 December 2026)

Status: Galois independence, multiple-accessible-root bound and finite regression Proved/Certified; exponential-prime tail exclusion Conditional on the stated Vojta inequality; full little-o estimate Open. Derived with ChatGPT; no independent human review.

### 12.1 Exact rank-seven certificate

The paper's discussion of the 12 points describes the full sign-change kernel as observed. Here is a short exact certificate sufficient for the rank argument, without needing the full Galois group calculation. Take Q_i=(1-t_i,sqrt((1-t_i)(1+t_i^2))) for the six roots t_i of f(t)=t^6-30t^4-24t^2-1, choosing one sign for each. All Q_i are non-torsion by section 10.1, and f is irreducible by F.57.

At p=307 the six distinct roots of f, the corresponding y^2 values modulo p, and their quadratic characters are

    t       147  160  132  175   39  268
    y^2     286  261  177  289  187   94
    symbol    +    -    +    +    +    +

Exact modular tests verified all these entries. The polynomial splits with six distinct roots, and every y^2 is nonzero. The splitting field of the coordinates of D is therefore unramified at this prime: locally all t roots lie in Q_307 by Hensel, and the square roots of the six units lie in an unramified quadratic extension. Its Frobenius acts on the twelve points by negating exactly one Q_i and fixing the others. Since the action on the six roots is transitive, conjugating this automorphism supplies the six individual sign flips. In particular the sign-change kernel contains all 2^6 independent sign changes (and cannot be larger than that over the sextic splitting field).

Suppose a_0 P + sum_i a_i Q_i is torsion. Apply the automorphism negating Q_j alone and subtract the original relation. This gives 2a_j Q_j torsion, hence a_j=0. Then a_0=0 since P is nontorsion. Thus P,Q_1,...,Q_6 are independent even modulo torsion, in the fixed finite splitting field K of the divisor. This is an exact certificate, not a statistical inference from observed Frobenius frequencies. It independently proves the sign-change part of the group prediction in the canonical paper. The distinctness of the six roots and nonvanishing of y^2 also ensure all reductions lift at a common prime of K, outside the finite bad set.

### 12.2 Unconditional little-o estimate for multiple accessible x-coordinates

For good p let k_p be the number of distinct x-coordinates of D accessible in <Pbar> modulo p, whether split-qualifying or nonsplit. Restrict to p having at least one qualifying occurrence. This definition intentionally uses even the nonsplit accessible roots, as their reductions still lie in the same cyclic group. If k_p>=k choose k distinct accessible x-coordinates and the corresponding Q_i in K at a single prime above p. Their reductions are multiples (up to sign) of Pbar. Rank r=k+1 of the characteristic-zero group generated by P and these Q_i follows from 12.1. The map from Z^r sending the basis to the reduced points has image exactly <Pbar>, so its kernel has determinant m_p. For M<=m_p<2M a box of side O(M^(1/r)) contains more than 2M lattice-grid points; two have the same image. Their difference is a nonzero relation vector of squared norm O(M^(2/r)). Its characteristic-zero point is not O by independence, and a prime above p divides its x-denominator. Therefore

    log p << M^(2/r).

There are O(M) possible short vectors and finitely many choices of the k marked Q_i, independent of M. For each vector, the logarithm of the norm of its x-denominator ideal is O(M^(2/r)), by the canonical height bound over K. Count rational prime divisors once across the product of all these ideals. This proves

    sum_{p qualifying somewhere, M<=m_p<2M, k_p>=k} log p
       << M^(1+2/(k+1)).

The implied constants depend only on the fixed curve and divisor (and k). Finite bad primes do not affect asymptotics. In particular k>=2 gives O(M^(5/3))=o(M^2), and individual primes of this population satisfy log p << m_p^(2/3). The result is valid for both the coprime and noncoprime residue populations; accessibility in <Pbar> is the key, not merely existence of rational points on D mod p. For k=1 the original O(M^2) remains.

As an unconditional corollary, no such multiple-accessible-root prime p>=exp(c N) with m_p<=2N exists for sufficiently large N, for any fixed c>0. Thus these primes contribute zero to the exponential-prime reflected repeat tail for large N. The same proof gives absence for p>=exp(N^beta) whenever beta>2/3.

Finite regression: Python exact modular orbit walk, all primes 5<=p<=10000, using modular inverses, the sextic and Euler's criterion (including p=23). 74 active primes. Counts by number of qualifying x-coordinates: 63 with one, 11 with two. Counts by number of all accessible x-coordinates (including nonsplit): 39 with one, 33 with two, 2 with four. Thus 35 of 74 active primes fall in the improved population when nonsplit accessible points are included. Examples p=83, m=39, qualifying t={33,51}; p=307, m=163, qualifying t={132,268}, all accessible t={39,132,175,268}; p=631, m=338, qualifying t={142}, all accessible t={142,489}. This is an observed finite population split, not an asymptotic proportion. The order bound in 12.2 uses all accessible coordinates; no assertion of rank greater than two is made for the remaining 39 primes in this sample.

### 12.3 Conditional two-short-relation exclusion for every exponential prime

Assume the following special case of Vojta's conjecture on the blowup of J x J at (O,O) over the fixed field K: for every epsilon>0, outside a proper Zariski closed set Z_epsilon in J x J, the nonarchimedean generalized gcd height g(R,S) at (O,O) is at most epsilon (hat h(R)+hat h(S))+C_epsilon. Normalization constants in this formulation can be absorbed into epsilon. Here the gcd height counts min of the local intersection multiplicities at (O,O) with log norm weights, divided by [K:Q]. In particular, at a good prime above p where R,S both reduce to O and neither is O, it is at least log p/[K:Q]. This is the usual Silverman blowup consequence of Vojta; see https://arxiv.org/abs/math/0407415. We use the inequality for varying pairs, not just the diagonal EDS gcd at equal multiples of two fixed points.

Fix delta>0. Suppose a qualifying p has log p>=delta m_p. In the rank-two lattice of section 11, the lower bound lambda_1^2 >> log p and the upper bound lambda_1 lambda_2 << m_p from Minkowski's second theorem imply lambda_2^2 <<_delta m_p. Thus there exist two independent relation vectors (a,b),(c,d) of squared lengths O_delta(m_p). The points R=aP+bQ_i and S=cP+dQ_i are independent and both reduce to O at the same prime above p. Their total canonical height is O_delta(m_p). Outside Z_epsilon, the assumed gcd inequality gives

    log p/[K:Q] <= epsilon C_delta m_p+C_epsilon.

Choose epsilon sufficiently small compared to delta/([K:Q] C_delta); for all large m_p this contradicts log p>=delta m_p.

The exceptional set can be removed here. First J has no CM: at p=7 and 163 the point counts are 12 and 166, respectively, verified by direct counting; both reductions are ordinary (traces -4,-2). Their ordinary endomorphism algebras are Q(sqrt(-3)) and Q(sqrt(-2)), respectively, from the Frobenius discriminants -12 and -648. A characteristic-zero CM field would embed in both, impossible. Apply Mordell-Lang to Z_epsilon intersected with the finitely generated subgroup Gamma_i x Gamma_i of J x J, where Gamma_i=<P,Q_i>. The intersection is contained in finitely many translates of proper abelian subvarieties (including isolated points). Since J is non-CM, each one-dimensional translate satisfies u R+v S=T for fixed integers u,v not both zero and fixed algebraic T; this follows from End(J_bar)=Z and the classification of elliptic subgroups of J^2. Isolated points can be handled by the same type of equation, taking R fixed. If T is torsion, such a pair of independent R,S from the torsion-free group Gamma_i cannot satisfy the relation. If T is nontorsion, simultaneous reduction of R,S to O implies T reduces to O, possible at only finitely many primes (enlarge K if necessary; alternatively choose a point of the coset in Gamma_i^2, so T is in K). Thus the exceptional translates can account for only finitely many rational primes. This argument works for the finite list of Q_i.

Consequently, conditionally on the stated blowup inequality,

    log p = o(m_p)

uniformly as qualifying p tends to infinity, and for every fixed c>0 the entire reflected-repeat population with n<=N, m_p<2n, p>=exp(c N) is empty for all sufficiently large N. To see the latter, take delta<c/2 and absorb the finite exceptional primes. This closes the particular exponential tail in section 11.2 conditionally, even for the single-accessible-root population. It does NOT prove the stronger full weighted bound sum_{M<=m_p<2M} log p=o(M^2): after excluding log p comparable to M, many primes of subexponential size could still carry quadratic total weight. Nor does it bound the signed first-appearance population or prove Problem H.

Literature status as of 12 December 2026: the standard small-reduction counting proof is Akbary, Ghioca and Murty, Reductions of points on elliptic curves, Proposition 5.4 (https://studylib.net/doc/11108823/reductions-of-points-on-elliptic-curves), giving O(z^(1+2/r)/log z) primes for a rank-r subgroup over Q; our log-weight argument is the same height/pigeonhole method over the fixed point field with a curve-specific rank certificate. Silverman's conditional gcd method is cited above. The December 2026 preprint "The elliptic Bugeaud–Corvaja–Zannier bound holds effectively" (https://hexagonmath.org/2612.01095v1) explicitly depends on a newly announced explicit Vojta inequality whose statement but not proof was released; see the announcement status at https://thsis.org/ledger/2026-12-08-alpoge-abc-vojta-announced. It is not treated as an established unconditional input. The conditional proof here only assumes the stated fixed-field blowup inequality and uses the classical Mordell-Lang theorem for exceptional sets.

No full CI or independent human review. The remaining unconditional obstruction to the full little-o estimate is the single-accessible-root stratum. Small primes p<=M^(2-eta) for any fixed eta>0 already contribute O(M^(2-eta)) by Chebyshev; the larger primes in that stratum still require an independent arithmetic saving.


## 13. Single-accessible-root refinement: quotient orders and thin relation strata (12 December 2026)

Status: unconditional estimates Proved, finite regression Observed; balanced rank-two core Open. Derived with ChatGPT; no independent human review. Work on the fixed field K and rank-seven subgroup certified in section 12.1. The estimates below are further restrictions, not a proof of the full little-o bound.

### 13.1 Virtual accessibility: an extra point of small quotient order

For a qualifying prime outside the fixed finite bad set, choose a place of K above p and an accessible Q_i. Write H=<Pbar>, |H|=m_p, and choose another Q_j, j!=i (it need not be rational modulo p). Let d_j be the order of Q_jbar+H in J(k_v)/H. The subgroup generated by the reductions of P,Q_i,Q_j has exactly m_p d_j elements, whether or not Q_jbar is in J(F_p). This gives a rank-three relation lattice of determinant m_p d_j. Since the three characteristic-zero points are independent, the pigeonhole/height proof of section 12 gives

    log p << (m_p d_j)^(2/3).

For primes with M<=m_p<2M and some j!=i with d_j<=D, all such short vectors lie in a fixed box with O(MD) integer vectors, each having height O((MD)^(2/3)). There are only finitely many pairs (i,j), so the log-weight argument gives the uniform bound

    sum_{p qualifying, M<=m_p<2M, min d_j<=D} log p
        << (MD)^(5/3).

The minimum can be taken over all choices of the accessible root and the place of K, since the norm product counts every rational prime having such a witness. Thus for fixed 0<eta<1/5, D=M^(1/5-eta) gives O(M^(2-5 eta/3))=o(M^2). For the exponential-prime tail, the pointwise bound is stronger: d_j=o(sqrt(m_p)) implies log p=o(m_p), so this population is excluded at log p>=c m_p. This does not require Vojta.

The same argument permits a fixed finite pool of auxiliary points independent of P,Q_i, such as nonzero signed sums of the other Q_j. In particular, if Frobenius permutes a signed cycle of other divisor points with positive product of signs, the sum of the points around the cycle with their transported signs has rational reduction and is independent of P,Q_i in characteristic zero. This expands possible witnesses even when no second individual root lifts to an F_p-point. Negative sign cycles have zero full trace and do not supply this witness. No upper bound on the quotient order of such a trace is claimed. With k independent additional points and successive quotient orders d_1,...,d_k, the identical proof bounds the weighted stratum by O((M prod d_j)^(1+2/(k+2))) for bounded product cutoff; the image size is m_p prod d_j. All points must be drawn from a fixed finite pool, otherwise uniform height constants and vector counting require additional justification.

### 13.2 Short-relation strata

Write lambda=lambda_1(Lambda_(m,n)) for the shortest Euclidean length, with the choice of Q_i and place as in section 11. For any 1<=L<=M, the subset with lambda^2<=M/L is covered by O(M/L) nonzero integer vectors, each having logarithmic denominator norm O(M/L). Therefore

    sum_{M<=m_p<2M, lambda^2<=M/L} log p << M^2/L^2.

The sums in this section are always over qualifying primes, counted once. If a prime has several qualifying residues, existence of a witness satisfying the stated restriction suffices. Finite bad primes are absorbed. Taking L=log M gives a logarithmic saving without any distribution theorem. Taking L a sufficiently large fixed constant makes the limsup normalized weight of the very short-vector population arbitrarily small. The pointwise inequality log p<<lambda^2 already excludes the exponential-prime tail when lambda^2=o(M).

For a shortest vector v=(a,b), the Hermite bound gives ||v||<=C sqrt(M). Let g=gcd(|a|,|b|). For G>=1, the number of possible vectors with g>=G is bounded by

    sum_{G<=g<=C sqrt(M)} O(M/g^2) << M/G,

with the upper endpoint ensuring that the lattice-point estimate applies. Every such vector has logarithmic denominator norm O(M). Thus

    sum_{M<=m_p<2M, a shortest vector has content >=G} log p << M^2/G.

In particular the high-content population has a logarithmic saving for G=log M. A shortest vector need not be primitive in Z^2, so it is essential not to drop this case without proof. Ties are harmless because we use existence.

Similarly, for a shortest vector with min(|a|,|b|)<=sqrt(M)/L, 1<=L<=sqrt(M), the number of candidates is O(M/L+sqrt(M)); their heights are O(M). Hence their weighted sum is O(M^2/L+M^(3/2)). More generally a fixed finite union of angular strips of shrinking width has a corresponding vanishing normalized count of vectors. These statements are upper bounds, not evidence that generic lattices concentrate in the excluded strips.

### 13.3 Large gcd of residue and period

For a qualifying occurrence, ell=m_p/gcd(m_p,n) is the exact order of Q_i at the chosen place. If ell<=U then the prime divides the norm of the denominator ideal of x([ell]Q_i). Each of the finitely many Q_i is non-torsion and has height O(ell^2) at its ell-th multiple. Therefore, uniformly in M,

    sum_{M<=m_p<2M, ell<=U} log p << sum_{j<=U} j^2 << U^3.

This is the section 10.3 bound used as an aggregate weight estimate rather than just a pointwise lower bound. In particular for fixed 0<eta<2/3, U=M^(2/3-eta) gives O(M^(2-3 eta)). Equivalently any qualifying occurrence with gcd(m_p,n)>=2 M^(1/3+eta) belongs to the negligible population. A large gcd bound cannot treat the coprime population.

### 13.4 Exact finite regression on the singleton stratum

An independent direct JavaScript modular walk was run at every prime 5<=p<=10000 (all group and field operations integral, products below exact JS integer limits). For each prime store all points in <Pbar>; evaluate the sextic at t=1-x and the qualifying Legendre symbol; count all accessible x-coordinates including nonsplit. For every prime with exactly one accessible x-coordinate and at least one qualifying occurrence, scan every other root t in F_p, test for a nonzero square y^2, and for a corresponding Q walk its positive multiples until first hitting <Pbar>. This computes its quotient order exactly; choosing the other sign gives the same order.

Results: 74 active primes; 39 singleton active primes; 9 of these have at least one additional rational discriminant point outside <Pbar>; 30 have no additional rational individual point. Among the 9, the minima of the available quotient orders have multiplicities d=2 (2 primes), d=3 (3), d=4 (2), d=5 (1), d=11 (1). The full finite table (p,m,least qualifying n,other t giving the minimum,d) is

    547    51    10   263    5
    2293  388   129   550    3
    2549  416   202  1114    3
    4639  566    81  2022    4
    6247 1018   447  3259    3
    6271 1556   178  4391    2
    9283  417    83    56   11
    9391  385    75  4752    4
    9767 4958  2369  1452    2

Five of the 39 singleton primes have such a rational auxiliary point with d<=m^(1/5). This is a finite test at the boundary exponent, not an asymptotic saving for D=M^(1/5-eta). The remaining 30 may still have useful auxiliary points over extension residue fields or rational Frobenius trace points; those were not computed. In the same 39-prime sample, for the least positive qualifying residue, compute a shortest relation by scanning positive b with b^2<=current best squared length and choosing the centered representative of -bn modulo m, including (m,0). With ties resolved by retaining the first minimizing vector, 12 shortest vectors had content >1 and 10 had squared length <=m/4. These categories can overlap. All figures are finite observations, not extrapolations.

### 13.5 Exact remaining target and literature audit

The full o(M^2) estimate can now be reduced to a balanced singleton stratum. For example, fix L=log M and eta>0 small. The preceding estimates remove, with total o(M^2) weight, primes having any of the following witnesses:
- a second distinct accessible x-coordinate (section 12);
- a second independent point from the fixed pool with quotient order <= M^(1/5-eta);
- a shortest relation of squared length <=M/L, content >=L, or minimum coordinate <=sqrt(M)/L;
- a qualifying reduced order <=M^(2/3-eta);
- a prime size <=M^(2-eta), by Chebyshev.

The residual has a genuinely rank-two lattice with both coordinates of a shortest relation large, reduced order large, and no small quotient witness. The height/product method still gives only O(M^2) there. More abstractly, for the purpose of proving the full little-o estimate it suffices to handle lattices with lambda^2>=c M for each fixed c>0, then send c down to zero using the O(c^2 M^2) bound above. Likewise one may bound shortest-vector content by a fixed large G and then let G increase. On the fixed-c stratum Minkowski's second theorem supplies a basis of two independent short relations of squared length O_c(M). To gain over O(M^2) one needs an aggregate saving on primes dividing denominators of two such independent combinations, not merely the height bound for each vector. The conditional argument of section 12.3 only excludes log p>=delta M; it does not bound the total weight of primes with log p=o(M).

Literature checked: Akbary–Ghioca–Murty, Reductions of points on elliptic curves, Proposition 5.4, https://studylib.net/doc/11108823/reductions-of-points-on-elliptic-curves (rank-r height/pigeonhole estimate, unconditionally; their much stronger almost-all-prime theorems require additional hypotheses and do not apply directly to the rank-two number-field stratum). Also Barroero–Capuano–Turchet, Greatest common divisor results on semiabelian varieties and a conjecture of Silverman, https://doi.org/10.1007/s40993-023-00494-2, and Ghioca–Hsia–Tucker, A variant of a theorem by Ailon–Rudnick for elliptic curves, https://msp.org/pjm/2018/295-1/pjm-v295-n1-p01-p.pdf (function-field results, not number-field estimates). The December 2026 elliptic BCZ preprint https://hexagonmath.org/2612.01095v1 still relies on the announced explicit Vojta input; even the diagonal gcd inequality alone would not establish the aggregate saving. No published unconditional estimate found that supplies this residual bound. No full CI or independent human review. The full weighted estimate and the first-appearance parity remain open.


## 14. Signed Frobenius cycles and simultaneous quotient compression (12 December 2026)

Status: algebraic construction and counting bounds Proved; finite field experiment Observed; full singleton estimate Open. Derived with ChatGPT; no independent human review. Work over the fixed splitting field K and the rank-seven subgroup certified in section 12.1.

### 14.1 Frobenius invariant vectors

Away from the finite bad set choose a place of K above p. On the free Z-module generated by Q_1,...,Q_6, Frobenius acts as a signed permutation. A cycle of length e on the six x-coordinates has signs sigma_1,...,sigma_e, with product sigma. Choose the lift Q of one of its points and write

    R=Q+Frob(Q)+...+Frob^(e-1)(Q).

Here Frob denotes the actual element of Gal(K/Q) determined by the place, acting on the algebraic points before reduction. If sigma=+1, this nonzero signed sum of distinct basis vectors is fixed by Frob. Its reduction lies in J(F_p), and its lift is independent of P and the lifts from any disjoint cycles. If sigma=-1, the cycle has no nonzero invariant vector over Q: its signed cyclic permutation has characteristic polynomial X^e+1. Its full 2e-term trace is zero. Thus the dimension of the invariant subspace is exactly the number of positive cycles. If one positive length-one cycle is the qualifying point Q_i, discard it. Every remaining positive cycle gives an independent auxiliary point. All such lifts and their sums with coefficients in {-1,0,1} lie in a fixed finite pool of algebraic points. This justifies uniform height constants in the counting argument.

In computational terms let h(t) be a monic irreducible factor of f(t)=t^6-30t^4-24t^2-1 over F_p, of degree e, and t a root in F_{p^e}=F_p[t]/h. The sign product of the corresponding cycle is positive exactly when y^2=(1-t)(1+t^2) is a nonzero square in that field. In that case choose a square root, form Q=(1-t,y) and sum its e conjugates by the elliptic group law. The result reduces to an F_p-point (possibly O). Changing the chosen square root negates this trace, and changing the initial root cyclically permutes its terms. For a negative cycle, no nonzero invariant signed sum supported on that cycle exists. This statement is about invariant algebraic vectors; non-invariant vectors can accidentally have rational reduction (for example via torsion), which is not excluded.

### 14.2 Simultaneous quotient subgroup bound

Let H=<Pbar>, |H|=m, and suppose there are j independent auxiliary cycle traces R_1,...,R_j. One may choose a subset of them, or independent combinations from the fixed finite pool. Let D_p be the size of the subgroup generated by their images in J(F_p)/H. It is the joint quotient size, not necessarily the product of their individual orders. The group generated by Pbar,Q_ibar,R_1bar,...,R_jbar has size exactly m D_p. Its characteristic-zero rank is r=j+2. Consequently the same pigeonhole and height argument as sections 12-13 gives

    log p << (m D_p)^(2/r),
    sum_{p qualifying, M<=m_p<2M, D_p<=D, j independent witnesses} log p
        << (MD)^(1+2/r).

The constants are uniform because the pool of points and all choices of independent subsets are fixed and finite. In particular for fixed eta>0 and D<=M^((r-2)/(r+2)-eta) (when this exponent is nonnegative), the weighted stratum is O(M^(2-(1+2/r)eta))=o(M^2). For the exponential-prime tail, D_p=o(m^(r/2-1)) suffices to force log p=o(m). Since D_p divides I_p=#J(F_p)/m, the same conditions on I_p suffice, but are stronger than necessary. If two traces have identical nonzero images modulo H, their difference gives an auxiliary witness with D=1 even though neither trace is directly accessible. If their images are negatives, their sum does so. The resulting rank-three count is O(M^(5/3)). This distinction is important: requiring each trace to be individually in H loses witnesses.

These are stratum bounds. No estimate on D_p uniformly in p is obtained from Frobenius alone. In particular in a stratum with just one positive cycle (the qualifying root), no auxiliary invariant vector exists in the span of the other five basis points.

### 14.3 Exact finite field computation

A fresh Python experiment at every prime 5<=p<=10000 independently reconstructed the P-orbits and qualifying indicators. For each of the 39 active singleton primes (only one accessible x-coordinate, counting nonsplit accessible roots), factor f modulo p with SymPy, discard the qualifying linear factor, and implement the field F_p[t]/h for each remaining irreducible factor. Compute the Euler quadratic character of y^2 in that field and a square root by Tonelli-Shanks for positive cycles. Sum the conjugates using the elliptic addition law. Verify Frobenius^e(Q)=Q and that every coordinate of a nonidentity trace is constant in the polynomial basis. Then compute quotient orders by repeatedly adding the trace until hitting the precomputed subgroup H. For all nonzero coefficient vectors in {-1,0,1}^j do the same for the corresponding combination of traces. The minimum is independent of arbitrary square-root sign choices because the pool includes all such sign choices. A combination reducing to O or belonging to H has quotient order 1, and its characteristic-zero lift is still independent of P,Q_i by disjoint supports.

Observed exact counts:
- 39 singleton active primes, as previously reported.
- 9 with another individually rational discriminant point (section 13).
- 34 with at least one additional positive Frobenius cycle; 28 with at least one positive cycle of length greater than one; 25 have positive cycles of length greater than one but no additional positive length-one cycle.
- Additional independent positive cycles: j=0 at 5 primes, j=1 at 21, j=2 at 11, j=3 at 2.
- 12 primes have an individual trace in H, 30 have an individual trace of quotient order <=m^(1/5).
- After allowing signed sums, 15 have a quotient-order-one auxiliary point, 32 have one of quotient order <=m^(1/5), and all 34 with a witness have quotient order <sqrt(m).
- Minimum quotient-order histogram over the 39: d=1 (15), d=2 (14), d=3 (3), d=5 (1), d=11 (1), no positive cycle (5). The extra d=1 cases from signed combinations, not individual traces, are p=4639,9391,9767.
- Combined with section 12's 35 multi-accessible-root primes, 50/74 active primes have a rank-three witness with joint quotient size 1. This is a finite sample, not an asymptotic proportion.

Example p=149, m=84, qualifying n=16. The remaining factor degrees/signs are (1,-),(2,-),(2,+). A trace of the positive quadratic factor is (125,5) mod 149, which belongs to H. This is a genuine rank-three witness even though there is only one accessible discriminant x-coordinate. At p=2293, m=388, two additional positive linear cycles have traces of quotient order 6 and 3; one signed combination has order 2. At p=4639, m=566, the three individual trace orders are 8,4,8 but a signed combination has order 1.

Full table of minimum quotient orders (p,m,d; dash means no extra positive cycle):

    149 84 1; 197 92 2; 547 51 5; 1187 611 1;
    1223 606 1; 1319 654 1; 1511 750 -; 1619 847 2;
    2293 388 2; 2393 595 -; 2549 416 3; 3347 1679 2;
    3407 878 -; 3851 1869 1; 4133 2076 2; 4241 1029 1;
    4463 547 1; 4517 2228 2; 4639 566 1; 4871 2462 1;
    5573 2800 1; 5639 2886 -; 6247 1018 3; 6271 1556 2;
    6653 3348 2; 6659 3355 2; 6701 3412 2; 6803 3459 2;
    6863 1710 -; 7013 3540 1; 7349 3616 2; 7907 3967 2;
    8543 2112 1; 9041 2277 1; 9203 4595 2; 9283 417 11;
    9391 385 1; 9749 1624 3; 9767 4958 1.

### 14.4 Obstruction and remaining target

The five no-witness primes are 1511,2393,3407,5639,6863. Each has sextic factor degrees 1,1,2,2, with the other linear cycle and both quadratic cycles negative. Thus on the span of the six Q_i the Frobenius-fixed subspace has rank one, precisely the qualifying Q_i. On the seven-point group including P it has rank two. Any invariant combination lies in this rank-two span and cannot furnish an independent third point. This is not a proof that no other point, or no accidentally rational reduction of a noninvariant combination, supplies a witness. It excludes the invariant-cycle-sum construction alone.

Such a signed Frobenius pattern is not ruled out by the Galois group: it is realized at these five primes. In the finite splitting field enlarged by the square roots of the local split-character expressions, the Frobenius conjugacy class of any one of these good primes has positive Chebotarev density, preserving the signed-cycle pattern and existence of a rational split-eligible divisor point. This does not ensure that the eligible point belongs to <Pbar> at other primes in that class, nor bound the order m_p; accessibility remains an additional arithmetic condition. Hence one cannot discard the pattern just by invoking Chebotarev.

For the full o(M^2) weighted estimate it remains necessary to bound the aggregate contributions of primes with no independent small-quotient witness (including this fixed-space rank-two pattern), and also primes where invariant trace quotient orders are too large. The finite computation does not give a uniform bound on quotient order or a density theorem. The first-appearance parity and Problem H remain open. No full CI or independent human review.
