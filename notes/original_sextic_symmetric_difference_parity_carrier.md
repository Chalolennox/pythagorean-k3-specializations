# Original-branch symmetric difference and parity-adjusted sextic carrier

On Q_n=nP (not nP+T), put \(t=u/v=1-z(nP)\),
\(F=u^6-30u^4v^2-24u^2v^4-v^6\), \(g_F=\operatorname{sgn}F\).
Define A and I as in sextic_empty_symmetric_difference_archive.md,
and \(C=(-1)^{|A\triangle I|}\).
The canonical original local law is \(W=(-1)^{|A|}\)
(w_infinity=-1, w2=-1, w3=+1, hypotenuse primes neutral).

By original_orbit_nodal_transfer_density.md, odd n have t in 8Z_2
and even n have 1/t in 4Z_2. Thus F is odd and F≡-1 mod4 for odd n,
+1 mod4 for even n. At 3, P has order 3 and t reduces to 0 or infinity:
F is prime to 3. Consequently
\[
(-1)^{|I|}=\operatorname{sgn}(F)\,\chi_4(F)=(-1)^n g_F.
\]
The exact original-branch counterpart of the translated formula is
\[
\boxed{W_n=(-1)^n g_F(n)C_n.}
\]
The appropriate raw sign carrier is \(\widetilde g_F=(-1)^n g_F\),
not g_F alone. Thus under eventual W=-1, \(C_n=-\widetilde g_F(n)\).

When A=I, C=+1. Positivity then follows on odd n with F<0 or
even n with F>0. The same holds for any even-cardinality symmetric
difference, not just empty. The odd negative-sextic real arc has
conditional measure 2c≈.796132687, the even positive-sextic arc
1-2c≈.203867313. Each has positive measure by irrational rotation.
No assertion that C=+1 (or A=I) recurs on either required arc.

The new adjusted real carrier is balanced (each sign has density 1/2)
on the entire original branch since even and odd arithmetic
subprogressions have the same real Haar measure and opposite sign
adjustments. Its marginal entropy is exactly one bit, but the known
parity information already contributes to it. Conditional on parity
and any finite collection of local prime factors at finitely many
fixed lags, its remaining conditional entropy is
\(h_2(1-2c)\simeq.7295956\) bits, by the same real/profinite
independence argument. No infinite-tail entropy limit claimed.

The archive audit in sextic_empty_symmetric_difference_archive.md
found no empty difference among the nine completely factored
nontrivial nP entries (n=2,...,9,12). The trivial n=1 point,
t=0,F=-1, has A=I=empty and W=+1. No claim of nontrivial
emptiness or recurrence on this branch follows from the finite
sample. The identity and parity regimes are exact.
Independent review pending.
