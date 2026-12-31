# Primitive-order harmonic obstruction to split/ordinary compensation

2026-12-17. Proof given, AI-derived; independent review pending. Continues split_cubic_ordinary_clock_primary_separation.md and relative_selmer_division_clock_zeta.md on PR93. The numerical input is the archived cutoff Y=999983, not a new scan. No full-tail or Problem H claim.

Let A=163 mod510, B=463 mod510, U=A union B. Write d_N(E)=#(E intersect U intersect [2,N])/N (global normalization). S is the full split-cubic multiplicity sign and S_Y its fixed archived cutoff. Q is the full ordinary division sign. Let Q_R be the exact ordinary product keeping every prime p>=5 with r_p<=R, including its actual valuation dependence. This is a finite collection because each such p divides some nonzero EDS w_r with r<=R. The primary exclusion kills all r divisible by 17 on U.

Use the exact-order bits beta(r), epsilon(r), gamma(r) of relative_selmer_division_clock_zeta.md, interpreted as integers 0 or 1. Define
 H_R(N)=sum_{R<r<=2(N+1),17 not dividing r} (3 beta(r)+2 epsilon(r)+2 gamma(r))/r,
 tau_R=2 sum_{p>=5,p=3 mod4,r_p>R} 1/(p r_p).
The archived all-prime height/order estimate implies tau_R -> 0: the series is convergent and each fixed prime eventually leaves the tail.

Claim (finite-index compensation inequality):
 d_N(Q != Q_R) <= (1+1/N)(H_R(N)+tau_R).
Indeed the exact-order beta bit can affect n-1,n,n+1, each with at most floor((N+1)/r) hits; epsilon can affect n-1,n+1; gamma occurs only for odd multiples of r/2, bounded by floor(2N/r). On U no order divisible by 17 can contribute. The remaining index valuation digit requires p*r_p dividing n-1 or n+1 (coprimality from the archived order law), with at most 2 floor((N+1)/(p*r_p)) hits. All counts use global [2,N] as a superset of U and use a union bound, not independence. The integer-index cutoff 2(N+1) suffices for the primitive terms. No prime truncation is imposed on the upper bound.

The finite-model separation in the preceding note gives
 liminf_N d_N(S_Y != Q_R) >= c,
 c=(1-0.011821168676443004...-1/547)/510 > 0.00193402,
 for every fixed R. The same holds for Q_R times any fixed 17-free periodic sign L, by the same CRT argument. Use L=1 for direct comparison. Pointwise mismatch triangle inequality gives
 c <= liminf_N [d_N(S != LQ)+d_N(S != S_Y)+(1+1/N)(H_R(N)+tau_R)].
This is a necessary compensation bound in terms of primitive bits, not raw prime-order incidence.

Dichotomy: if S=LQ eventually on U and limsup_N d_N(S != S_Y)<c, then
 sum_{r>=1,17 not dividing r} (3 beta(r)+2 epsilon(r)+2 gamma(r))/r = infinity.
Otherwise convergence and tau_R -> 0 give a contradiction by first taking N -> infinity and then R -> infinity. More generally under convergence,
 liminf_N d_N(S != LQ) >= c-limsup_N d_N(S != S_Y).
Thus summability of even just the parity-reduced primitive spectrum (not all individual prime duties) suffices for ordinary order-cutoff approximation on U. If the harmonic sum diverges, at least one of the three nonnegative bit sums diverges; this alone does not prove compensation or its impossibility. A fixed finite set of exceptional formal-depth primes cannot cause divergence. Under eventual equality and split-error upper bound delta<c, the displayed finite-index inequality also forces liminf_N H_R(N) >= c-delta-tau_R for each fixed R.

Numerical check: c approximately 0.00193402093678; the corresponding mean conditional mismatch is 0.493175338879. The factor 510 comes from using global normalization, not 255. No new exact factorization or CI run. No claim that the parity harmonic sum converges, diverges, or that the full split tail error is small. The actual unresolved tasks are to control these q-free primitive-order bits and the omitted split sign jointly or separately. Main and PR83 untouched.
