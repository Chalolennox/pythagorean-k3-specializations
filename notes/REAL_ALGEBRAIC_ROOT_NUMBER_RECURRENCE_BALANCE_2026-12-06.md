# Recurrence, balance and finite-data limitations for real algebraic root-number controls

2026-12-06. AI-authored elementary deductions, independent review pending. Continues EXACT_ORBIT_ROOT_NUMBER_CONTROLS.md; no proof of Problem H or of a representation of the original residual. No new factorization or Magma execution.

Let J: v^2=z^3-2z^2+2z, P=(1,1) nontorsion, z_n=z(nP), t_n=1-z_n, W_n=W(E_(t_n)), and epsilon_n=(+,+,-,-,-,+) modulo 6 (canonical paper Appendix B). Put Z_n=W_n epsilon_n, including all even-valuation corrections; do not identify it with a Liouville function without the correction. J(R) is a connected circle, and the normalized elliptic logarithm of P is irrational.

## 1. Pure-real representation implies exact balance, not merely nonperiodicity

Suppose a fixed nonzero G in Q(J) satisfies Z_n=sgn G(nP) for all sufficiently large n where G is finite and nonzero. The exceptional orbit indices at zeros/poles are finite. On the real circle F=sgn G is a bounded Riemann integrable function, with finitely many discontinuities. For each r modulo 6, the points (6k+r)P are equidistributed in the same Haar measure mu. Consequently
  lim_(N->infty) (1/N) sum_(n<=N) epsilon_n F(nP)
  = (1/6) sum_(r mod 6) epsilon_r * integral F dmu = 0.
Hence both root-number signs have natural density 1/2. In fact equality outside a set of natural density zero is sufficient. This argument does not require G to change sign. The same result holds for any Riemann integrable binary real coding, not just rational functions. If Problem H fails, the proposed pure-real root-number control differs from the actual signs on a set of density exactly 1/2, for EVERY such G; this is a conditional obstruction, not an assertion H fails.

For the actual algebraic control itself, each sign occurs with bounded gaps: choose a residue r and an open arc on which epsilon_r F has that sign, and use minimality of rotation by 6P. Compactness gives finitely many backward translates of the arc covering the circle, hence a uniform return bound. An exact representation at every sufficiently large n transfers this bound; agreement only outside a density-zero set need not preserve bounded gaps.

## 2. Fixed finite local characters

More generally suppose
  W_n = epsilon_n sgn G(nP) product_(p in S) chi_p(H_p(nP)),
where S is a fixed finite set of rational primes, H_p nonzero rational functions on J over Q_p, and chi_p locally constant binary multiplicative characters of Q_p^* (e.g. quadratic or Hilbert characters). Define K as the closure of n*(P,...,P,1) in product_(p in S) J(Q_p) times Z/6. It is a compact profinite group, with dense cyclic generator. The joint closure with the real coordinate is J(R) x K: for each open subgroup U of K, the orbit in K/U is periodic, and on each residue modulo its order the real orbit is dense and equidistributed. Haar equidistribution on the product follows first for continuous functions constant on the finite K quotient, then for continuous functions by uniform approximation.

The p-adic marginal closure of nP is infinite (P remains nontorsion under the field embedding); its Haar measure has no atoms. Each H_p has finitely many zero/pole points, hence the corresponding exceptional subsets of K have measure zero. Each character composition is continuous away from these, and the finite local product, including epsilon, is Riemann integrable on K. Let A=integral_(J(R)) sgn G dmu and B=integral_K epsilon product chi_p dnu. Then the limiting mean of this model is A B, by Haar product equidistribution. In particular, if G takes both signs on open arcs, |A|<1, and both signs have density at least (1-|A|)/2>0, whatever the local average B. A representation exact outside a density-zero set would transfer these densities to the original root numbers. The pure-real case gives B=0. Finite local characters can cancel epsilon, so without additional hypotheses 1/2 balance does not automatically extend to this case.

A single regular positive occurrence of the MODEL also forces positive sign returns with bounded gaps: at that orbit point the finite local characters and epsilon are constant on some open neighborhood in K; shrink to a coset of an open subgroup, so they are constant on a congruence progression. Restrict to that progression and return to a real open arc. For the original W this conclusion requires agreement throughout the tail and a positive regular model occurrence (a single original occurrence before an unknown agreement threshold does not suffice).

## 3. A small rigorous restriction on purely z-dependent sign candidates

Using the signs recorded in canonical paper F.31 and F.38 (the paper labels its primality inputs probable unless separately certified), exact rational group addition gives increasing z order for n=2..9 and 12:
  n: 5,12,2,8,9,6,4,3,7
  Z: -,-,+,+,-,+,+,+,+.
The three transitions are in disjoint open intervals (z_12,z_2), (z_8,z_9), (z_9,z_6). A rational function A(z)/B(z) that is finite and nonzero at the sample and reproduces these signs must have at least three distinct real zeros or poles, so deg A + deg B >=3 after cancellation. For a polynomial the degree is >=3. This is a lower bound conditional on the archived sign values, not a restriction on general G(z,v) or finite local characters. As a sample-only illustration, (8z-1)(2z-1)(4z-3) reproduces all nine recorded Z values: exact inequalities z_12<1/8<z_2, z_8<1/2<z_9<3/4<z_6, with all other sample positions ordered as above. It is a finite interpolant, not a candidate identity supported by arithmetic.

## 4. Why finite fitting alone can never prove or refute unrestricted real algebraic coding

Even genuine root-number controls of fixed conductor 35 can interpolate any finite binary word on distinct z_n. Let R=Z localized away from 5 and 7 (rational numbers with denominators prime to 35), which is dense in R_real. For sample size L choose k>=1 with 24k>L-1 and put
  B(z)=((z^5-z)(z^7-z))^(2k)+1,
  d(z)=B(z)+35 a(z), a in R[z], deg a<=L-1.
Over the reals interpolate a polynomial of degree <=L-1 with target values (s_i-B(z_i))/35, where s_i are desired signs +/-1. Approximate its coefficients by elements of R sufficiently closely to keep all d(z_i) signs. For integral z at p=5,7, d=1 mod p by Fermat; for nonintegral z, d/z^(24k) is congruent to 1 mod p because the leading term is monic and all coefficients are p-integral. Thus d(z) is a nonzero local square for every rational z at both primes (in particular d has no rational zeros). The coprime twist identity for the fixed conductor-35 root-number +1 curve gives W(C_35^(d(z_n)))=sgn d(z_n) at every n. One can prescribe residual signs instead and multiply d by the previous period-six polynomial h to match W itself. If desired, append two additional distinct sample points with opposite signs before interpolation; every such control is then provably nonperiodic and has both signs recurring. Hence unrestricted finite data cannot rule out all such control families or establish an identity. This is not a fitted recurrence proposed as the original mechanism; it proves why a structural identity or a complexity bound is indispensable.

## Status

The new target is an arithmetic proof of a real sign representation, even modulo a density-zero exceptional set, or a representation by a genuinely sign-changing real function and finitely many fixed local characters. These would imply Problem H (and its existing conditional rank consequence), and the pure-real representation would imply exact 1/2 balance. No such representation has been proved; finite fitting supplies no evidence for it. A diagnostic for a fixed real model is its sign-change count after sorting by z, with certified signs and exact rational comparisons. A stronger obstruction would require proving infinitely many sign transitions in real order, or finding arbitrarily long contrary blocks for an exact model. Main and PR83 unchanged.
