# Logarithmically averaged diagonal tests: standard Chowla-type target

Continues horizontal_periodic_diagonal_tradeoff.md. The aim is to formulate
a conventional cancellation estimate rather than prove a small positive
alternating bias. No actual cancellation on the elliptic orbit is claimed.

## 1. Log averages suffice

Use starting index n, joint domain U, q_U=48779231059/61851727350,
Q(n)=S1(n)S2(n), A_n=J1(n)J2(n)=K(n)T(n alpha), and
Q(n)=W_(n+1) W_(n+2) A_n. The known finite K is a periodic sign on U
(extend arbitrarily but periodically outside U). The real T negative
arc has length delta=alpha-2 beta. All these were certified previously.

For bounded periodic test H(n) in [-1,1], define the per-index
logarithmic correlation

    C_H(X) = (1/log X) sum_(n<=X, n in U) Q(n)H(n)/n.

The analogous correlation with A has limit b_H, the same as the
ordinary average, by partial summation of the already established
finite-period/rotation equidistribution. In particular

    H(n)=(-1)^n: b_H=(2921/1374482830)(1-2 delta)
                     = 1.73493e-6 approximately;
    H(n)=K(n):   b_H=q_U(1-2 delta)
                     = 0.643832 approximately.

The former gives the conditional-on-U alternating agreement baseline
50.000109994...% (not 50%). Therefore either ordinary or logarithmic
C_H(X)->0 suffices for a contradiction to eventual absolute negativity,
which would force Q=A on the tail. For H=K the conditional correlation
baseline is 1-2 delta about 0.816375, a much larger separation.
One does not even need cancellation to zero: for H=K, any strict
subsequential deficit from that baseline suffices.

More quantitatively put

    d_W^log(X) = min(sum_(m<=X,W_m=+)1/m, sum_(m<=X,W_m=-)1/m) / log X.

A discrepancy between Q and A occurs only at an absolute sign change.
Each vertex of the minority sign can be incident to at most two such
transitions (one on either side); the corresponding starting-index
weights sum to 1/(m-1)+1/(m-2)=2/m+O(1/m^2) away from finitely
many small m. Each sign discrepancy contributes <=2/n. Hence

    |C_H(X)-b_H| <= 4 d_W^log(X)+o(1).

In particular a limit C_H->0 implies both actual root signs have lower
logarithmic density at least |b_H|/4. With the refined exact delta
enclosure of horizontal_periodic_diagonal_tradeoff.md, the bounds are

    H=(-1)^n: b_H>0.00000173492426,
              |b_H|/4>0.0000004337310;
    H=K:      b_H>0.6438302826,
              |b_H|/4>0.1609575706.

The latter is >16.095757% LOWER LOGARITHMIC DENSITY, conditional on
the cancellation estimate. It is not a lower ordinary density claim.
An arbitrarily small fixed nonzero discrepancy is sufficient for
infinitude even when it is only subsequential. The alternating
criterion requires no quantitative power saving. It is enough to
obtain o(log X).

## 2. Precise remaining parity expression

Use the already established horizontal_split_cubic_exact_reduction.md:
strip S={2,3,23} from |F_m| to obtain N_m. Let N_m^split consist
of the full prime-power factors of N_m with (69/p)=+1. Let b_m
count positive even valuations of N_m with (-6u_mv_m/p)=+1. Define

    Z_m=lambda(N_m^split)(-1)^b_m.

The ordinary root product is Jacobi(-414u_mv_m,N_m) Z_m.
Restoring the local signs at infinity,2,3,23 gives W_m=C_m Z_m,
where C_m is the known local and Jacobi character factor (notation
C_m here is a sign).
Consequently the desired logarithmic cancellation is

    sum_(n<=X,n in U) [H(n) A_n C_(n+1) C_(n+2)]
                         Z_(n+1) Z_(n+2)/n = o(log X).

This is a weighted two-point parity correlation with moving
elliptic-orbit inputs and a full even-valuation correction, not
the usual two-point correlation of lambda on affine integer forms.
A proof must handle the indicated arguments and weights, or
otherwise avoid this residual parity. Nothing here shows that
Z_m is multiplicative in the index m.

## 3. Literature applicability audit

- T. Tao, *The logarithmically averaged Chowla and Elliott conjectures
  for two-point correlations*, Forum of Mathematics Pi 4 (2016), e8,
  DOI https://doi.org/10.1017/fmp.2016.6 ,
  https://arxiv.org/abs/1509.05422 .
  This supplies cancellation for the two-point Liouville correlation
  of fixed nonproportional affine forms of the integer index,
  and a multiplicative-function generalization. Its logarithmic
  averaging is the relevant methodological model. It does not
  cover the nonlinear, rapidly growing N_m^split above. Even the
  September 2026 preprint claiming ordinary affine two-point
  Chowla/Elliott (https://github.com/openai/math/tree/main/preprints/Ordinary-two-point-correlations-of-multiplicative-functions-September-24-2026)
  is not sufficient for this substitution, regardless of its
  proof status; we do not rely on it.
- H. Helfgott, *Root numbers and the parity problem*,
  https://arxiv.org/abs/math/0305435 , especially section 2.5.3
  (averages and correlations) and the parity and square-free-sieve
  reductions. The theorem treats averages over ordinary integer
  or rational parameter sets and establishes a cubic homogeneous
  parity case. The sparse orbit t_m with (u_m,v_m) obtained by
  elliptic multiplication is not a two-dimensional lattice box or
  an affine integer parameter set; substituting it in a proved
  cubic parity average is not justified.
- S. Bhakta, D. Loughran, S. L. Rydin Myerson, M. Nakahara,
  *The elliptic sieve and Brauer groups*, Proc. LMS 126 (2023),
  1884–1922, DOI https://doi.org/10.1112/plms.12520 ,
  https://arxiv.org/abs/2109.03746 . This is closer to the actual
  elliptic sampling domain and uses EDS and an elliptic Selberg
  sieve to obtain norm/local obstruction information. The
  existence of one bad prime or rarity of norm-soluble orbits
  does not count the parity of all the eligible primes; the
  specific weighted parity correlation is not a consequence cited
  from that paper.

Thus the logarithmic average is a mathematically weaker sufficient
target appropriate to analytic methods, and the H=K choice avoids
requiring a small positive alternating bias. No standard theorem
identified establishes it on this orbit. Squarefree-value and
Frobenius distribution tools alone do not remove the parity barrier.

The rational baseline inequalities above were evaluated directly
from the exact rational constants previously certified. The argument
is analytic partial summation and an elementary weighted incidence
inequality. Independent review pending; no new prime factorization.

## 4. Subsequent exact simplification

The corrected original-root sample and the canonical period-six identity
permit the character to be removed on selected 23-free progressions:
see horizontal_split_cubic_unweighted_progressions.md. In particular
on m=5 mod10 the adjacent original transition is precisely
-Z_m Z_(m+1), with an actual finite sign-flipping witness at m=5.
The remaining unweighted two-point target is recurrence of
Z_m Z_(m+1)=+1 on that progression, not a proved recurrence.
