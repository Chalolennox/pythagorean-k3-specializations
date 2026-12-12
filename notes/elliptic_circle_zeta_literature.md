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
