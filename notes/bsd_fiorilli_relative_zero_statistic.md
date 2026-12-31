# Fiorilli-style relative noncentral-zero statistic for the fixed opposition orbit

2026-12-20. Literature comparison and exact transform of the target in bsd_zero_integral_kernel.md. No new proof of cancellation or rank infinitude.

## Literature precedent

Daniel Fiorilli, A conditional determination of the average rank of elliptic curves, JLMS 94 (2016), 767--792, DOI 10.1112/jlms/jdw058, https://arxiv.org/abs/1403.7108, is particularly relevant. Hypothesis M in the available arXiv text assumes, for a fixed underlying elliptic curve and squarefree twists d localized by a Schwartz weight w(d/D), cancellation of

    sum_d w(d/D) sum_{rho nonreal} x^rho/[rho(rho+1)] = o(D sqrt(x))

at x about D^(2-delta), with rho centered at Re=1/2 under elliptic-curve RH. GRH alone gives O(D sqrt(x) log(D N_E)), so the desired cancellation does not follow. His average-rank theorem is conditional on this stronger hypothesis. Appendix A considers an almost-periodic noncentral-zero sum as a function of y=log x. Under GRH and bounded multiplicity of shared nonreal ordinates (Hypothesis BM), Parseval gives variance of order D log D in the limiting y-distribution for each D. This motivates an rms of order sqrt(log D/D) for the normalized statistic, not a uniform estimate at every specified y, and not an estimate on our thin moving-curve orbit.

David et al., One-level density of families of elliptic curves and the Ratios Conjecture, https://mypage.concordia.ca/mathstat/cdavid/PAPERS/RNT.pdf, compare families with forced central zeros and odd quadratic twists; the predicted repulsion of noncentral zeros differs. Miller, Investigations of Zeros Near the Central Point of Elliptic Curve L-Functions, https://arxiv.org/abs/math/0508150, studies rank-conditioned repulsion numerically. These are reasons not to assume the two noncentral-zero distributions coincide merely because the curves are quadratic twists. Ordinary normalized one-level density includes the central rank, and its fixed conductor-normalized test does not immediately apply to the fixed unscaled kernel below. Pair correlation of zeros is not strictly necessary for a bound on the MEAN of a difference of linear statistics, although useful for fluctuation estimates.

## Exact relative Fourier statistic sufficient for the orbit target

Use a=3/4, L=log(1000), and the even compact tent G from bsd_zero_integral_kernel.md, with integral G=1, G(0)=0, and H(gamma)=integral G(u)e^(i u gamma) du. Under GRH define the finite-prefix conditional orbit mean Q_N(u) on S={n=2 mod4,d_n>0} by averaging

    sum_{gamma_E!=0} cos(u gamma_E)/(1+gamma_E^2)
    - sum_{gamma_V!=0} cos(u gamma_V)/(1+gamma_V^2)
    - (1/2) log(N_E/N_V) exp(-|u|).

The noncentral sums are absolutely convergent for each fixed n by ordinary zero counting. The last term is the Fourier transform of the relative conductor contribution with the same damping. Write the finite signed measure mu=G(u)du-G'' (second derivative in distributions). Then exact integration against Q_N gives mean_S,N Z_n^circ:

    integral Q_N dmu = mean_S,N Z_n^circ.

Proof: on every real ordinate gamma, integral cos(u gamma)dmu=(1+gamma^2)H(gamma). Also integral exp(-|u|)dmu=2G(0)=0, since (1-d^2/du^2)exp(-|u|)=2 delta_0. All manipulations are legitimate for fixed finite orbit prefix, since mu has compact support and finite total variation, and the damped spectral sums converge uniformly in real u for each fixed curve.

For clarity the measure G'' has atoms:
    2/(a L^2) at u=0;
    -1/(a(1-a)L^2) at u=+/-aL;
    1/((1-a)L^2) at u=+/-L.
Thus

    ||mu||_TV=1+4/[a(1-a)L^2] = approximately 1.4470795781016035.

A stronger-than-necessary but precise sufficient Fourier bound is

    liminf_{N->infty} sup_{|u|<=L} |Q_N(u)| < .7721.

Since .7721*(1+4/[a(1-a)L^2]) < 1.1173, this would give the required liminf mean_S Z_n^circ<1.1173. The one-sided signed integral bound itself is weaker and is the actual target. Uniform cancellation of Q_N to zero is not assumed or proved. The absolute Fourier hypothesis is a reformulation/sufficient criterion, not an independent theorem.

## What Fiorilli's method does NOT yet supply here

A bounded multiplicity argument for noncentral zeros (even if established for our paired family) gives mean-square information in a separately averaged, growing Fourier variable, not uniform information on the fixed compact interval [-log 1000,log 1000]. Our family is also not indexed by squarefree twist discriminants of one fixed curve. Along nP canonical-height growth is quadratic in n, so the standard logarithmic-conductor estimates in families indexed by polynomial-sized parameters cannot simply be substituted with log N where N counts orbit indices. Centering removes the conductor main term of our particular test exactly, but does not automatically bound fluctuations uniformly.

Thus the closest standard mechanism is conditional Montgomery/Fiorilli-type oscillatory zero cancellation; to use it here would require a new relative estimate for our orbit. The weighted signed statistic is the natural orbit-specific adaptation; no proof of the remaining bound or original rank jumps is claimed. No changes to main or PR83.
